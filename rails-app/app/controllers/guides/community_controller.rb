module Guides
  class CommunityController < ApplicationController
    Guide = Data.define(:title, :path)

    def show
      @guides = guides.map { |title, path| Guide.new(title:, path:) }
    end

    private

    def guides
      {
        'القواعد' => rules_guides_community_path,
        'التوقعات' => expectations_guides_community_path,
        'كيف تطرح الأسئلة التقنية' => how_to_ask_guides_community_path,
        'ساعد نفسك قبل أن تسأل الآخرين' => before_asking_guides_community_path,
        'كيف تساعد الآخرين في حل مشكلات البرمجة' => how_to_help_guides_community_path,
      }
    end
  end
end
