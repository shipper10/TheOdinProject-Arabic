module Sections
  class LessonComponent < ApplicationComponent
    def initialize(lesson:, current_user:, classes: '')
      @lesson = lesson
      @current_user = current_user
      @classes = classes
    end

    private

    attr_reader :lesson, :current_user, :classes

    def icon
      if lesson.is_project?
        'wrench-screwdriver'
      else
        'book'
      end
    end

    def icon_title
      return 'مشروع' if lesson.is_project?

      'درس'
    end
  end
end
