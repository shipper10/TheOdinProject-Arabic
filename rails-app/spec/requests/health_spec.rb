require 'rails_helper'

RSpec.describe 'Health' do
  it 'returns ok when the database answers' do
    get '/health'

    expect(response).to have_http_status(:ok)
    expect(response.parsed_body).to eq('status' => 'ok')
  end

  it 'returns 503 when the database query fails' do
    allow(ActiveRecord::Base.connection).to receive(:select_value).and_raise(ActiveRecord::ConnectionNotEstablished)

    get '/health'

    expect(response).to have_http_status(:service_unavailable)
  end
end
