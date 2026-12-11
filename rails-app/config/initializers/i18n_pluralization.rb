# frozen_string_literal: true

require 'i18n/backend/pluralization'

# Arabic has six plural categories (CLDR). The default I18n rule only knows one/other.
I18n::Backend::Simple.include(I18n::Backend::Pluralization)

ARABIC_PLURAL_RULE = lambda do |n|
  n = n.to_i
  mod100 = n % 100
  if n.zero? then :zero
  elsif n == 1 then :one
  elsif n == 2 then :two
  elsif (3..10).cover?(mod100) then :few
  elsif (11..99).cover?(mod100) then :many
  else :other
  end
end

# to_prepare re-runs after translations are reloaded in development.
Rails.application.config.to_prepare do
  I18n.backend.store_translations(
    :ar,
    i18n: { plural: { keys: %i[zero one two few many other], rule: ARABIC_PLURAL_RULE } }
  )
end
