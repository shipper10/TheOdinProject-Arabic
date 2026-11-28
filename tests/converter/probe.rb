# Runs the REAL upstream MarkdownConverter (app lib/kramdown/*) on Markdown files and prints
# the heading ids and <section data-title> values it produces.
# Usage (cwd = checkout of TheOdinProject/theodinproject; RB_LIBS = colon-separated -I paths):
#   ruby -I... probe.rb file.md [file2.md ...]
require 'json'
require 'active_support'
require 'active_support/core_ext/string/inflections'
require 'active_support/core_ext/string/starts_ends_with'
require 'active_support/core_ext/object/blank'
require 'kramdown'
require 'kramdown-parser-gfm'
require './app/services/markdown_converter'

out = {}
ARGV.each do |path|
  html = MarkdownConverter.new(File.read(path, encoding: 'UTF-8')).as_html
  out[path] = {
    'headings' => html.scan(/<h([34]) id="([^"]*)"/).map { |lvl, id| [lvl.to_i, id] },
    'sections' => html.scan(/<section data-title=["']([^"']*)["']/).flatten
  }
end
puts JSON.generate(out)
