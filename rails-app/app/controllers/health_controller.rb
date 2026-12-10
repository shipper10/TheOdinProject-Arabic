# Arabic fork: lightweight liveness + database check for uptime monitors (e.g. UptimeRobot).
# A monitor hitting this every few minutes keeps the Render web service awake and sends a
# real (tiny) query to the database so a free Supabase project is not paused for inactivity.
class HealthController < ActionController::Base # rubocop:disable Rails/ApplicationController
  def show
    ActiveRecord::Base.connection.select_value('SELECT 1')
    Lesson.exists?
    render json: { status: 'ok' }
  rescue StandardError => e
    Rails.logger.error("Health check failed: #{e.class}")
    render json: { status: 'error' }, status: :service_unavailable
  end
end
