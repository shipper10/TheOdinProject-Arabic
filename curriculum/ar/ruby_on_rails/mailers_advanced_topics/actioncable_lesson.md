### مقدمة {#introduction}

هذا درس تطبيقي بسيط تتبعه خطوة بخطوة ليريك كيف يمكن استخدام Action Cable لتحسين تطبيق ومنحه ميزات آنية (real time).  ولن نشرح كل شيء بالتفصيل، فكثير من تعليمات الإعداد ينبغي أن يكون مألوفًا لك، لكننا سنأخذ وقتًا حول المحتوى الخاص بـ Action Cable لنشرح الأمور بقدر أكبر.

التطبيق الذي سنبنيه سيكون على مرحلتين.  المرحلة الأولى تطبيق لإرسال رسائل لا يراها إلا من سجّلوا الدخول حاليًا.  ثم سنبني عليه في المرحلة الثانية لحفظ الرسائل بحيث يراها أيضًا أي شخص يسجل الدخول في المستقبل.

### الإعداد {#setup}

أولًا لننشئ التطبيق

```bash
rails new messenger -T
```

أضف devise إلى ملف Gemfile

```bash
bundle add devise
```

يضيف الأمر `bundle add` الجوهرة إلى ملف Gemfile ويشغّل bundle install معًا.  والجيد فيه أنه يضبط أيضًا إصدار الجوهرة على أحدث صيغة.  أما السيئ فهو أنه يضيف الجواهر إلى أسفل ملف Gemfile افتراضيًا.  لذا استخدمه بحذر.  [للأمر `bundle add` بعض الخيارات التي يمكنك استخدامها](https://bundler.io/man/bundle-add.1.html) (بالإنجليزية).

شغّل مثبّت devise

```bash
rails generate devise:install
```

افتح `config/environments/development.rb` وأضف السطر التالي

```ruby
config.action_mailer.default_url_options = { host: 'localhost', port: 3000 }
```

ولّد نموذج المستخدم لدينا ثم أجرِ الترحيل

```bash
rails generate devise user && rails db:migrate
```

لنبدأ، سننشئ مستخدمين اثنين فقط في `db/seeds.rb`

```ruby
User.create(email: 'humblebragger@humblebrag.com', password: 'humblebaby')
User.create(email: 'fitnessgrampacer@test.com', password: 'pacertest')
```

يمكنك ضبط بيانات المستخدم على ما تشاء.  ثم شغّل ملف البذور

```bash
rails db:seed
```

لننشئ تطبيقًا بسيطًا من صفحة واحدة، يصل المستخدمون إلى صفحتنا الرئيسية، ثم يُعاد توجيههم لتسجيل الدخول، ثم يُوجَّهون مجددًا إلى الصفحة الرئيسية.  أولًا لننشئ متحكمًا.  سنسميه `hangouts` لأن مستخدمينا سيتسكعون (hangout) هناك دون فعل أي شيء إطلاقًا.

```bash
rails generate controller hangouts index
```

اضبط الجذر على صفحة index لدينا في `routes.rb`

```ruby
root 'hangouts#index'
```

ولنحمِ تطبيقنا أيضًا من المشاهدة غير المصرّح بها بإضافة ما يلي إلى `app/controllers/application_controller.rb`

```ruby
before_action :authenticate_user!
```

وأخيرًا في الإعداد الأولي، لنضف قليلًا من التنسيق بجوهرة Bulma وشريط تنقل (navbar) بوظيفة تسجيل الدخول والخروج فقط.  وسنثبّت أيضًا dartsass-rails ليعمل Bulma بصورة صحيحة.  (ملاحظة: إذا ظهر لك هذا الخطأ - `LoadError: cannot load such file -- sassc` فشغّل `rails tmp:clear` وحاول إعادة تشغيل الخادم)

```bash
bundle add bulma-rails
./bin/bundle add dartsass-rails
./bin/rails dartsass:install
```

بعد ذلك، ولتوفير بعض الوقت، انتقل إلى مجلد `app/assets/stylesheets/` وغيّر `application.css` إلى `application.scss`.  تستخدم bulma-rails صيغة scss، ومع أن هناك طرقًا أخرى للتعامل مع ذلك فهذه أسهلها.

الآن افتح ملف `application.scss` وأضف في أسفله مباشرة

```css
@use "bulma";
```

وأخيرًا، لإضافة وظيفة شريط التنقل يمكننا إضافته مباشرة في ملف التخطيط الرئيسي.  افتح `app/views/layouts/application.html.erb` وأضف الشيفرة التالية مباشرة أسفل وسم `<body>` الافتتاحي وفوق السطر `<%= yield %>`.

```html
<nav class="navbar" role="navigation" aria-label="main navigation">
  <div class="navbar-end">
    <div class="navbar-item">
      <div class="buttons">
        <% if current_user %>
          <%= link_to "Logout", destroy_user_session_path, data: { turbo_method: :delete }, class: 'button is-link' %>
        <% else %>
          <%= link_to "Login", new_user_session_path, class: 'button is-link' %>
        <% end %>
      </div>
    </div>
  </div>
</nav>
```

وهذا في معظمه مجرد استخدام تنسيقات Bulma ليبدو جميلًا.

الآن إذا شغّلت خادمًا وفتحت localhost في متصفح، فينبغي أن تحتاج إلى تسجيل الدخول للوصول إلى الصفحة الرئيسية وأن تتمكن من تسجيل الخروج بالزر في شريط التنقل.  وزر تسجيل الدخول زائد فعلًا، لأنك بمجرد تسجيل الخروج تُنقل إلى شاشة تسجيل الدخول لأن التطبيق محمي، لكن هكذا هي الأمور.

### Action Cable {#action-cable}

لنتعامل الآن مع إعداد اتصال الخادم.  وكما تناولنا في درس Action Cable، يدير الاتصال (connection) جميع القنوات (channels) التي يشترك فيها العميل ويتعامل مع المصادقة والتفويض.

لا تُولَّد ملفات Action Cable افتراضيًا عند إنشاء تطبيق جديد.  علينا أولًا توليد قناة، مما سينشئ أيضًا مجلد Action Cable والملفات اللازمة.  لننشئ قناة للرسائل.  في الطرفية يمكننا كتابة

```bash
rails generate channel message
```

يمكنك أن ترى من المخرجات أنه أنشأ لنا بعض الملفات

```bash
      create  app/channels/application_cable/channel.rb
      create  app/channels/application_cable/connection.rb
      create  app/channels/message_channel.rb
      create  app/javascript/channels/index.js
      create  app/javascript/channels/consumer.js
      create  app/javascript/channels/message_channel.js
```

وقد أنشأ هذا ملفات Action Cable الأساسية (`connection.rb` و`channel.rb`)، إضافة إلى ملفي `message_channel.rb` و`message_channel.js` اللذين سنستخدمهما بعد قليل.

الآن افتح `app/channels/application_cable/connection.rb` لنتمكن من تفويض اتصال عند تسجيل المستخدم الدخول.  والشيفرة مطابقة تقريبًا لـ [الاتصال](https://guides.rubyonrails.org/action_cable_overview.html#server-side-components-connections) الموجود في أدلة Rails عن Action Cable (بالإنجليزية)، والفرق الوحيد أننا نستطيع استخدام تفاصيل المستخدم المضبوطة على متغير بيئة Warden (فـ Devise مبني فوق [Warden](https://github.com/wardencommunity/warden/wiki)) (بالإنجليزية).

```ruby
module ApplicationCable
  class Connection < ActionCable::Connection::Base
    identified_by :current_user

    def connect
      self.current_user = find_verified_user
    end

    private

    def find_verified_user
      if verified_user = env['warden'].user
        verified_user
      else
        reject_unauthorized_connection
      end
    end
  end
end
```

يُستخدم هذا لإقامة اتصال بين العميل والخادم، لكنه لن يفعل شيئًا حتى تُعدّ القناة.  فالقناة هي التي ترسل طلبًا إلى خادم websocket ثم يبدأ تفويض الاتصال.

في `app/channels/message_channel.rb` لنُقِم بثّنا (stream).  تذكّر أن البثوث هي الطريقة التي ينشر بها Rails الإذاعات (broadcasts) إلى المشتركين.  لن نعمل على نموذج لذا لن نحتاج إلى `stream_for`.  وبدلًا من ذلك يمكننا استخدام `stream_from` للبث إلى غرفة رسائلنا فقط.

```ruby
class MessageChannel < ApplicationCable::Channel
  def subscribed
    stream_from 'message'
  end

  def unsubscribed
    # Any cleanup needed when channel is unsubscribed
  end
end
```

الآن بعد إعداد البث ينبغي أن ترى في سجلات الخادم عند التحديث أنك متصل بالقناة مع `MessageChannel is streaming from message`.  جميل.

والأمر التالي الذي نحتاجه هو منطقة عرض لرسائلنا ونموذج (form) لنشرها في صفحتنا index.  افتح `app/views/hangouts/index.html.erb` وأضف الشيفرة التالية

```html
<div>
  <div id="message-display">
  </div>
  <div id="message-form">
    <form action="" id="message-form">
      <div class="field has-addons">
        <div class="control">
          <input class="input" id="message-input" type="text">
        </div>
        <div class="control">
          <input type="submit" value="Send Message" class="button is-primary">
        </div>
      </div>
    </form>
  </div>
</div>
```

لقد كتبنا div بمعرّف `message-display` حيث يمكننا عرض الرسائل عند إنشائها، ثم لدينا نموذج.  ليس للنموذج action لأننا لا نرسله إلى أي مكان.  سنحتاج إلى الحصول على مرجع للنموذج في JavaScript، وعند إرساله يمكننا نشر رسالة إلى خادم websocket.  ونستخدم نموذج HTML أساسيًا لأنه ليس لدينا كائن أو عنوان URL نعمل معه، فلا تفيدنا مساعِدات نماذج Rails كثيرًا.  ويمكننا تغيير ذلك لاحقًا عندما ننشئ كائن Message نعمل معه.  وكل أسماء الأصناف هي تنسيقات Bulma، فلا تشغل بالك كثيرًا بالبنية.

لن أبالغ في الحرص على أن تبدو الصفحة رائعة.  لكن لجعل منطقة عرض الرسائل بحجم مقبول، افتح `app/assets/stylesheets/hangouts.scss` وأضف الشيفرة التالية.

```css
#message-display {
  height: 80vh;
  overflow: auto
}

#message-input {
  width: 60vw;
}
```

استورد هذا في `app/assets/stylesheets/application.scss` بإضافة
ما يلي في أسفل ذلك الملف:

```scss
@import "./hangouts.scss"
```

ينبغي أن يلتقط [خط الأصول (Asset Pipeline)](https://guides.rubyonrails.org/asset_pipeline.html)
هذه التغييرات (بالإنجليزية)، وإن لم يفعل:

1. شغّل `./bin/dev` لإعادة ترجمة أصول أوراق الأنماط
1. إذا لم تُلتقط التغييرات، فشغّل `rails assets:precompile`.

الآن عند إرسال النموذج، علينا اعتراضه ومعالجته.  افتح `app/javascript/channels/message_channel.js` ولنلقِ نظرة على الشيفرة كما هي الآن.

```javascript

import consumer from "./consumer"

const messageChannel = consumer.subscriptions.create("MessageChannel", {
  connected() {
  },

  disconnected() {
  },

  received(data) {
  }
});
```

سيحتوي ملفك على بعض التعليقات غير المهمة، لكن عليك التحقق من أن الثابت `messageChannel` معرَّف.  وما نحتاجه هنا أولًا هو ضبط مستمع حدث على إرسال النموذج لنتمكن من أخذ القيمة المدخلة.  وبمجرد حصولنا على القيمة، نريد إرسالها إلى الخادم ليُذاع إلى جميع مشتركي القناة.  وهذا ما نسميه [إعادة الإذاعة (rebroadcasting)](https://guides.rubyonrails.org/action_cable_overview.html#rebroadcasting-a-message) (بالإنجليزية).  ويمكننا استخدام `MessageChannel.send` لإرسال القيمة المدخلة في صندوق الإدخال إلى خادم websocket لدينا.

أضف الشيفرة التالية في أسفل ملف `message_channel.js` مباشرة

```javascript
document.addEventListener("turbo:load", () => {
  let form = document.querySelector('#message-form')
  if(form) {
    form.addEventListener('submit', (e) => {
      e.preventDefault()
      let messageInput = document.querySelector('#message-input').value
      if(messageInput == '') return;
      const message = {
        body: messageInput
      }
      messageChannel.send({message: message})
    })
  }
})
```

أولًا، بما أن أصول JS تُحمَّل في رأس HTML لدينا، فكثيرًا ما تُقيَّم ملفات JavaScript قبل أن يُرسَم DOM، لذا نريد أولًا التأكد من أن DOM قد أُنشئ.  ونفعل ذلك باستخدام مستمع الحدث `turbo:load`.  ثم نريد التحقق مما إذا كنا في صفحة فيها النموذج.  قد يبدو ذلك بديهيًا لأن لدينا صفحة واحدة فقط، لكن لا يمكنك أن تكون حذرًا أكثر من اللازم...

بعد ذلك، إذا كنا في صفحة فيها النموذج فإننا نضيف إليه مستمع حدث على خاصية الإرسال (submit).  وعند إرسال النموذج نمنع أولًا حدوث الإرسال الافتراضي.  وهذا يمنع إعادة رسم الصفحة.  ثم نأخذ القيمة من حقل الإدخال ونتحقق من أنها ليست سلسلة فارغة.  فإن كانت فارغة نعود ولا نفعل شيئًا.  وإن لم تكن، ننشئ كائن JS بمفتاح اسمه `body` يحمل قيمة messageInput.  وإذا كنت تتساءل لماذا فعلنا ذلك في كائنه الخاص بدلًا من إرسال `message: messageInput` فقط في دالة send، فالسبب أنك غالبًا سترسل أكثر من معامل واحد، وعندما ننشئ نموذج Message فسيشبه هذا طريقة إعادته من متحكم.

والجزء الأخير من شيفرتنا هو الجزء المهم.  نستدعي `send` على `messageChannel` ونمرر إليها كائنًا بمفتاح `message` وقيمته كائن الرسالة الذي أنشأناه سابقًا.  ويمكنك أن ترى أننا ننشئ `messageChannel` في هذا السطر `const messageChannel = consumer.subscriptions.create("MessageChannel", {`.  فهو يحمل مرجعًا إلى القناة المنشأة للرسالة.  وعندما نستدعي `send` عليه، يعرف Rails أن يوجّهها إلى message_channel في جانب الخادم.  وإذا حفظت هذا الملف وحدّثت متصفحك مع تشغيل خادم rails فينبغي أن تتمكن من إرسال رسالة دون تحديث الصفحة.  تحقق من سجلات الخادم وينبغي أن ترى شيئًا مثل

```bash
Unable to process MessageChannel#receive({"message"=>{"body"=>"hello"}})
```

وهذا لأن معالجة الرسالة المرسلة إلى الخادم في جانب الخادم مفقودة.  ويعرض قسم أدلة Rails المرتبط أعلاه عن إعادة الإذاعة دالة `receive` في جانب الخادم لمعالجة الرسائل الواردة من العميل.

افتح `app/channels/message_channel.rb` وأسفل الدالة `unsubscribed` لنضف دالة receive

```ruby
def receive(data)
  ActionCable.server.broadcast('message', data)
end
```

يتولى Rails توجيه أي رسالة واردة من عميل إلى دالة `receive` في الصنف الذي يمثل القناة التي أُرسلت عبرها الرسالة.  وفي دالتنا `receive` نذيع الرسالة فورًا إلى جميع مشتركي البث `message`.  قد يبدو إرسالها فورًا إلى المرسل غريبًا، لكن هكذا نضمن أن الرسالة المنشأة على عميل تصل إلى جميع العملاء الآخرين المشتركين في القناة دون أن يحدّثوا متصفحاتهم.  وهذه إحدى الفوائد الرئيسية لـ WebSockets.

وعندما تُذاع البيانات إلى مشترك فإنها تعود مباشرة إلى جانب العميل إلى الكائن الذي يتعامل مع الاتصال بقناة websocket.  وفي هذه الحالة هو `messageChannel` الذي يحمل مرجع الاتصال.  والبيانات المستلمة هنا تذهب، وهذا طريف، إلى الدالة `received` في كائن messageChannel في `message_channel.js`.  وداخل `received` نحتاج إلى استخدام البيانات المستلمة لإنشاء قالب للرسالة لنتمكن من عرضها، ثم نريد إلحاقها بعنصر div الذي معرّفه `#message-display`.  ولإنشاء قالب يمكننا استخدام قوالب السلاسل النصية (template literals) في JavaScript.  أسفل الدالة `received` أضف دالة جديدة اسمها `template` تستقبل البيانات وتعيد سلسلة HTML.  يستخدم القالب بعض تنسيقات Bulma فلا تشغل بالك بالبنية الفعلية.  فقد تكون أي HTML.

```javascript
const messageChannel = consumer.subscriptions.create("MessageChannel", {
  connected() {
  },

  disconnected() {
  },

  received(data) {
  },

  template(data) {
    return `<article class="message">
              <div class="message-header">
                <p>${data.user.email}</p>
              </div>
              <div class="message-body">
                <p>${data.message.body}</p>
              </div>
            </article>`
  }
});
```

لا تنسَ إضافة فاصلة بعد الدالة received.

ولعرض الرسالة في واجهتنا، نجد أولًا عنصر div الذي معرّفه `message-display` الذي أنشأناه في عرض index الخاص بـ hangouts.  ثم يمكننا إنشاء القالب وإدراجه في المستند.  وسيحدث هذا في دالتنا `received()` التي تعالج الرسائل الواردة من خادم websocket.

```javascript
received(data) {
  const messageDisplay = document.querySelector('#message-display')
  messageDisplay.insertAdjacentHTML('beforeend', this.template(data))
}
```

إذا جربت هذا الآن فستحصل على خطأ.  وذلك لأن البيانات المستلمة لا تعرف شيئًا عن المستخدم، فحيث كتبنا `${data.user.email}` في قالبنا لن يكون لديها مرجع إلى المستخدم.

ولإصلاح ذلك علينا العودة إلى دالتنا `receive` في `message_channel.rb`.  تذكّر أنها تبدو حاليًا هكذا

```ruby
def receive(data)
  ActionCable.server.broadcast('message', data)
end
```

ولإصلاح ذلك نحتاج فقط إلى ضبط المستخدم على data.  تذكّر أن data كانت json حُوّلت إلى كائن hash في شيفرة Ruby لدينا.  ولدينا وصول إلى المستخدم الذي أرسل الرسالة من `current_user`.

```ruby
def receive(data)
  data['user'] = current_user
  ActionCable.server.broadcast('message', data)
end
```

ثم ستُحوَّل data مجددًا إلى JSON عند إرسالها إلى العميل لتُعالَج في ملف js.  ليس سيئًا.

الآن إذا سجلت الدخول وحاولت نشر رسالة فينبغي أن تظهر لك معروضة بصورة جميلة.  افتح نافذة متصفح خاصة وسجل الدخول بالمستخدم الآخر.  وانشر بعض الرسائل هناك بالمستخدم الآخر أيضًا.  والرائع في تطبيقنا حاليًا أنه يعمل كمكان اجتماع سري.  فلن يرى الرسائل أثناء نشرها إلا المستخدمون المسجلون دخولهم حاليًا.  ومن ينضم لاحقًا لن يعرف أبدًا ما قيل سابقًا.

ومهما كان ذلك رائعًا، سنتناول الآن تحويل التطبيق إلى شيء يحفظ الرسائل.  اربط الحزام!

أول الأمور أولًا.  سنحتاج إلى نموذج للرسالة.  نعرف من قالبنا أنه يحتاج إلى `body` من النوع `string` ونحتاج أيضًا إلى الإشارة إلى `user` الذي أنشأها.  هذا كل شيء الآن.

في الطرفية اكتب

```bash
rails generate model message body:string user:references
```

ثم

```bash
rails db:migrate
```

بعد ذلك نحتاج إلى متحكم لرسائلنا.  نحتاج فقط إلى إجراء create لأننا لا نفعل بها شيئًا آخر

```bash
rails generate controller messages
```

ثم في `routes.rb` أنشئ المورد

```ruby
resources :messages, only: [:create]
```

وفي نموذج المستخدم لدينا أضف الطرف الآخر من الارتباط

```ruby
has_many :messages
```

يمكننا الآن إنشاء نموذج باستخدام مساعِدات Rails.  أولًا في متحكم hangouts لدينا وفي الدالة index يمكننا إنشاء كائن رسالة جديد ليستخدمه النموذج

```ruby
def index
  @message = Message.new
end
```

ثم في عرض hangouts index يمكننا تغيير النموذج ليستخدم `form_with`.  لا تحتاج إلى تغيير أي شيء آخر، فقط استبدل النموذج الموجود داخل div ذي المعرّف `message-form` بالنموذج التالي:

```html
<%= form_with model: @message, local: false do |f| %>
  <div class="field has-addons">
    <div class="control">
      <%= f.text_field :body, id: 'message-input', class: 'input' %>
    </div>
    <div class="control">
      <%= f.submit 'Send Message', class: 'button is-primary' %>
    </div>
  </div>
<% end %>
```

إذا حاولت إرسال رسالة الآن فسيظل ذلك يعمل.  وذلك لأن ملف `message_channel.js` لدينا ما زال فيه الشيفرة التي تعترض حدث الإرسال وتمنع السلوك الافتراضي.  عليك الآن حذف ذلك الجزء من الشيفرة.  افتح ملف `message_channel.js` واحذف

```javascript
document.addEventListener("turbo:load", () => {
  let form = document.querySelector('#message-form')
  if(form) {
    form.addEventListener('submit', (e) => {
      e.preventDefault()
      let messageInput = document.querySelector('#message-input').value
      if(messageInput == '') return;
      const message = {
        body: messageInput
      }
      messageChannel.send({message: message})
    })
  }
})
```

إرسال النموذج الآن يعمل فعلًا في سجلات الخادم، لكن من الواضح أنه لا يحدث شيء.  وقبل أن نعالج ذلك علينا أولًا معالجة عرض أي رسالة حالية عند تحميل الصفحة.

عد إلى متحكم hangouts وفي الدالة index أضف السطر التالي

```ruby
@messages = Message.all
```

ثم في عرض index لدينا لنكرر على الرسائل ونعرضها باستخدام HTML نفسه الذي استخدمناه في قالبنا.  في ملف hangouts index لدينا في div ذي المعرّف `message-display` أضف الشيفرة التالية.

```html
<% @messages.each do |message| %>
  <article class="message">
    <div class="message-header">
      <%= message.user.email %>
    </div>
    <div class="message-body">
      <%= message.body %>
    </div>
  </article>
<% end %>
```

تحية لك إن لاحظت مشكلة N+1 التي أدخلناها للتو.  باستدعاء `message.user` لكل رسالة.  لنصلح ذلك في الدالة index في متحكم hangouts

```ruby
@messages = Message.includes(:user)
```

أفضل بكثير

والآن لنتعامل مع دالة create في متحكم الرسائل

```ruby
def create
  @message = current_user.messages.build(message_params)
  @message.save
  ActionCable.server.broadcast('message', @message.as_json(include: :user))
end

private

def message_params
  params.expect(message: [:body])
end
```

ينبغي أن يكون هذا كله مألوفًا باستثناء `@message.as_json(include: :user)`.  فلإرسال البيانات إلى العميل عبر خادم websocket يجب أن تكون بصيغة شبيهة بـ json.  ولو قدمنا `@message` فقط لاستدعى Rails الدالة `as_json` على الكائن بنفسه.  لكن بما أننا نريد تضمين ارتباط المستخدم علينا استدعاؤها بأنفسنا.

بقي لدينا تغيير صغير أخير.  فلو وضعت console.log على `data` في دالة received لرأيت الآن أن `body` خاصية مباشرة في `data`، لذا في دالة template في `message_channel.js` نحتاج فقط إلى تغيير `${data.message.body}` إلى `${data.body}`.

هذا كل شيء.  جرّب إرسال الرسائل بين المستخدمين لديك وينبغي أن ترى رسائل آنية فورية.  وبما أنها محفوظة الآن فلن يفوّت أحد أي مزاح سبق وصوله.

### الخلاصة {#conclusion}

المقصود هنا أن نريك كيف يجعل Action Cable التعامل مع WebSockets سهلًا إلى حد كبير.  تحتاج إلى معرفة أساسية على الأقل بـ JavaScript لمعالجة الأمور في العميل عند إرسال رسالة، لكن عدا ذلك يمكنك أن ترى كم يمكن أن يكون هذا قويًا.  وإذا كان لديك موقف تحتاج فيه إلى تحديث جميع العملاء المتصلين دون انتظار تحديثهم، ففكر في WebSockets.

وهذا لا يكشف إلا سطح ما يستطيع Action Cable فعله، لكن إذا وجدت نفسك في موقف تظن فيه أنها قد تكون مفيدة فينبغي أن تتمكن من إيجاد ما تحتاجه ببضع عمليات بحث.
