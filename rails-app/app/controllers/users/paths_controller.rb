module Users
  class PathsController < ApplicationController
    before_action :authenticate_user!
    rescue_from ActiveRecord::RecordNotFound, with: :record_not_found

    def create
      if current_user.update(path:)
        redirect_to path, notice: "لقد اخترت المسار: #{path.title}"
      else
        redirect_back(fallback_location: paths_url, alert: "تعذّر اختيار المسار: #{path.title}")
      end
    end

    private

    def path
      Path.find(params[:path_id])
    end

    def record_not_found
      redirect_to paths_url, alert: 'المسار غير موجود'
    end
  end
end
