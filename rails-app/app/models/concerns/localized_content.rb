# Arabic fork: show translated titles/descriptions of paths, courses, sections and lessons.
#
# The database keeps the English values (seeds stay idempotent and friendly_id slugs stay
# ASCII). Readers are wrapped so that views automatically get the Arabic text from
# config/locales/content.<locale>.yml, keyed by the record's identifier_uuid.
# Use `raw_title` / `self[:title]` where the English value is needed (slugs, lookups).
module LocalizedContent
  extend ActiveSupport::Concern

  class_methods do
    def localized_attributes(*attributes)
      localizer = Module.new do
        attributes.each do |attribute|
          define_method(attribute) do
            original = super()
            return original if original.blank? || identifier_uuid.blank?

            I18n.t("content.#{self.class.model_name.singular}.#{identifier_uuid}.#{attribute}",
                   default: original)
          end
        end
      end

      prepend localizer
    end
  end

  def raw_title
    self[:title]
  end

  def raw_short_title
    self[:short_title]
  end
end
