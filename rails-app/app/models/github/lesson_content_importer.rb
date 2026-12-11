class Github::LessonContentImporter
  def initialize(lesson)
    @lesson = lesson
    @content = lesson.content || lesson.build_content
  end

  def self.for(lesson)
    new(lesson).import
  end

  def self.import_all
    total = Lesson.count

    Rails.logger.info 'Importing lesson content...'

    Lesson.all.each_with_index do |lesson, i|
      Rails.logger.info "Importing #{i + 1}/#{total}: #{lesson.title}"
      self.for(lesson)
    end

    Rails.logger.info 'Lesson content import complete.'
  end

  def import
    if filesystem_source? && filesystem_path.nil?
      Rails.logger.error "Missing Arabic file for '#{lesson.title}': #{lesson.github_path}"
      return false
    end

    content.update!(body: content_converted_to_html) if content_needs_updated?
  rescue Octokit::Unauthorized => e
    abort "Is your GitHub API token correct? Unauthorized: #{e.message}"
  rescue Octokit::Error => e
    Rails.logger.error "Failed to import '#{lesson.title}' message: #{e.message}"
    false
  end

  private

  attr_reader :lesson, :content

  def content_needs_updated?
    content.body != content_converted_to_html
  end

  def content_converted_to_html
    @content_converted_to_html ||= MarkdownConverter.new(decoded_content).as_html
  end

  def decoded_content
    return rewrite_curriculum_links(File.read(filesystem_path, encoding: 'UTF-8')) if filesystem_source?

    Base64.decode64(github_response[:content]).force_encoding('UTF-8')
  end

  def github_response
    Octokit.contents('theodinproject/curriculum', path: lesson.github_path)
  end

  # Arabic fork: when CURRICULUM_SOURCE=filesystem the lesson markdown is read
  # from CURRICULUM_PATH (default: curriculum/ar of this repository) instead of GitHub.
  def filesystem_source?
    ENV['CURRICULUM_SOURCE'] == 'filesystem'
  end

  # Links to other curriculum files on the original GitHub repo (installation guides, etc.)
  # are pointed at the Arabic translation of the same file when one exists.
  UPSTREAM_BLOB = %r{https://github\.com/TheOdinProject/curriculum/blob/main/([^)\s"'#<>]+\.md)}

  def rewrite_curriculum_links(markdown)
    base = ENV.fetch('CURRICULUM_AR_BASE_URL') do
      'https://github.com/shipper10/TheOdinProject-Arabic/blob/translation/curriculum-ar/curriculum/ar'
    end
    root = ENV.fetch('CURRICULUM_PATH') { Rails.root.join('curriculum').to_s }

    markdown.gsub(UPSTREAM_BLOB) do |url|
      File.file?(File.join(root, Regexp.last_match(1))) ? "#{base}/#{Regexp.last_match(1)}" : url
    end
  end

  def filesystem_path
    roots = [ENV.fetch('CURRICULUM_PATH') { Rails.root.join('curriculum').to_s },
             # English snapshot fallback for the few lessons that are deliberately untranslated
             ENV.fetch('CURRICULUM_FALLBACK_PATH') { Rails.root.join('curriculum_en').to_s }]
    candidates = [lesson.github_path,
                  lesson.github_path.sub('/foundations/the_back_end/', '/shared/the_back_end/')]
    roots.product(candidates).map { |r, c| File.join(r, c) }.find { |f| File.file?(f) }
  end
end
