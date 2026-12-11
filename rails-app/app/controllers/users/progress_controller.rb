module Users
  class ProgressController < ApplicationController
    before_action :authenticate_user!

    def destroy
      result = Users::ResetProgress.call(current_user)
      if result.success?
        redirect_to edit_users_profile_path, notice: 'تمت إعادة تعيين تقدّمك بنجاح.'
      else
        redirect_to edit_users_profile_path, notice: 'تعذّرت إعادة تعيين تقدّمك.'
      end
    end
  end
end
