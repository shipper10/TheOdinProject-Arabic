### مقدمة {#introduction}

عندما يرسل المستخدم طلبًا إلى تطبيقك، فإن المتحكم هو الجزء في MVC الذي يستقبله ويرد بملف العرض `.html.erb`. وربما كنت أثناء عملك على تطبيقاتك حتى الآن تنشئ عروضًا لها ميزات وتخطيطات متشابهة. فماذا لو كانت هناك طريقة لتغيير الأجزاء المختلفة فقط من عروضنا دون الاضطرار إلى تحديث محتوى لا ننوي تغييره أصلًا؟ يمكننا حينها تقليل أوقات التحميل على المستخدم وكمية البيانات التي يجب على تطبيقنا إرسالها.

وهنا يأتي مفهوم **التطبيق ذي الصفحة الواحدة** (single-page application). سيتناول هذا القسم كيف يمكننا استخدام إطار عمل يُعرف باسم **Turbo** لتنفيذ سلوك التطبيقات ذات الصفحة الواحدة في تطبيق Rails الخاص بنا. يغطي هذا القسم أدوات كثيرة وقد لا تفهمها كلها تمامًا عند القراءة الأولى. لا بأس بذلك، فاعتبر هذا الدرس مرجعًا تعود إليه عندما تبدأ فعليًا في استخدام الأدوات المذكورة وتكوّن صورة أوضح عمّا يحدث بالضبط في عروضك.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- ما هو التطبيق ذو الصفحة الواحدة (SPA).
- ما هي Hotwire.
- Turbo ومكوناتها الأربعة.
- متى تستخدم إطار Turbo (Turbo Frame).
- كيف تستخدم تدفقات Turbo (Turbo Streams) لتحديث صفحاتك.
- فيمَ تُستخدم Hotwire Native.

### التطبيقات ذات الصفحة الواحدة (SPAs) {#single-page-applications-spas}

قبل الخوض في Turbo، من المهم فهم مفهوم التطبيق ذي الصفحة الواحدة، أو SPA. التطبيق ذو الصفحة الواحدة هو أسلوب تنفيذ لتطبيقات الويب يحمّل مستند ويب واحدًا فقط. فبدلًا من استبدال هذا المستند بمستند جديد كليًا مع كل طلب، يعيد الموقع كتابة الصفحة الحالية ديناميكيًا بمعلومات جديدة بحيث تُحمَّل الصفحة أسرع وتبدو أقرب إلى التطبيق الأصلي (native). ولا يحدث تحديث للصفحة أبدًا. فكّر في مواقع مثل Gmail أو Facebook حيث ترى بريدًا إلكترونيًا جديدًا أو منشورًا جديدًا على الخط الزمني دون الحاجة إلى تحديث الصفحة.

#### إنشاء تطبيق ذي صفحة واحدة في Rails {#creating-a-single-page-application-in-rails}

هناك أطر عمل JavaScript متنوعة تساعد المطورين على تنفيذ وظائف التطبيقات ذات الصفحة الواحدة. وربما سمعت ببعضها مثل AngularJS أو ReactJS. لكن لدى Rails حلها الخاص لإنشاء تجربة التطبيق ذي الصفحة الواحدة دون كتابة JavaScript. وهذا الحل مجموعة من المكتبات تندرج تحت مظلة Hotwire.

#### Hotwire {#hotwire}

في Rails 7، تتضمن كل التطبيقات الجديدة Hotwire افتراضيًا. وHotwire في الواقع مصطلح جامع لثلاثة أطر عمل مختلفة، هي:

1. Turbo
1. Stimulus
1. Hotwire Native

الدرس الذي تقرؤه الآن كله عن Turbo. وسنغطي Stimulus في درس آخر. ولا داعي للقلق بشأن Hotwire Native في نطاق هذا المقرر، يكفي أن تعرف الاسم لأنك ستراه مذكورًا من حين إلى آخر.

### Turbo {#turbo}

Turbo هي قلب مظلة Hotwire. هدف Turbo استخدام أربع تقنيات مختلفة لصنع تجربة تطبيق سريع ذي صفحة واحدة دون الحاجة إلى كتابة أي JavaScript.

وفيما يلي ملخص سريع للتقنيات الأربع في Turbo مجتمعة. ومع متابعتك لهذا الدرس سننظر في كل جزء بتعمق أكبر

1. **Turbo Drive**: غطّينا هذا في درس سابق.
1. **Turbo Frames**: تساعد الأطر (Turbo Frames)، مثل Turbo Drive، على التنقل السريع أيضًا، لكن لأجزاء محددة مسبقًا من الصفحة. فبدلًا من طلب صفحة كاملة، يمكنك تعريف منطقة من HTML بوصفها Turbo Frame واستبدال المحتوى داخل تلك المنطقة فقط.
1. **Turbo Streams**: تسلّم Turbo Stream تغييرات صفحة الويب لإدراج منطقة من الصفحة أو تحديثها أو إزالتها فورًا. ومثال على ذلك أن ينشئ المستخدم منشورًا جديدًا فيُدرج المنشور نفسه فورًا في أعلى قائمة المنشورات دون أي تحديث أو إعادة توجيه.
1. **Hotwire Native**: تقنية تتيح للمطورين تحقيق الانتقالات بأسلوب Turbo نفسه في تطبيق جوال على iOS أو Android.

### Turbo Frames {#turbo-frames}

#### إنشاء إطار {#creating-a-frame}

تخيّل ورقة وقد قصصت فيها ثقبًا مربعًا صغيرًا. يمكنك تغيير ما تراه عبر الثقب بتبديل ورقة أخرى خلفه، لكن بقية الورقة ستبقى دائمًا كما هي. هذه هي فكرة Turbo Frames. تتيح لنا Turbo Frames تحديد جزء من صفحتنا مسبقًا ليُستبدل أثناء الطلب. وأي روابط أو نماذج داخل إطارنا ستُرسل طلبًا خاصًا لا يغيّر إلا الإطار. ويمكن أن تحتوي الصفحة أيضًا على عدة Turbo Frames.

يُحدَّد الإطار بتغليف منطقة داخل عنصر `<turbo-frame>`. ولدى Rails دالة مساعدة خاصة لذلك هي `<%= turbo_frame_tag %>`.

قد يبدو Turbo Frame أساسي باستخدام دوال Rails المساعدة هكذا:

```erb
# with a block
<%= turbo_frame_tag "article" do %>
  Some content
<% end %>

# without a block (typically this is used as a placeholder element to be filled later)
<%= turbo_frame_tag "article" %>
```

وسيولّد ما يلي:

```html
# with a block
<turbo-frame id="article">
  Some content
</turbo-frame>

# without a block
<turbo-frame id="article"></turbo-frame>
```

لاحظ أن للإطارات معرّفًا (ID). والمعرّف هو ما يمكّن Turbo من تمييز الإطارات ومعرفة أيها هو أيها.
ومع الدالة المساعدة لـ Turbo Frame يمكنك استبدال المعرّف بمتغير. على سبيل المثال:

```erb
<% @articles.each do |article| %>
  <%= turbo_frame_tag article do %>
    <%= article.title %>
  <% end %>
<% end %>
```

سيولّد المثال أعلاه إطار turbo لكل مقالة. وسيكون لكل إطار معرّف فريد مثل `article_1` أو `article_2` وكل ما احتجنا إلى تضمينه هو متغير المقالة.

#### الاتصال بإطارات أخرى {#connecting-to-other-frames}

الآن بعد أن أصبح لدينا إطارنا الأول، يمكننا استبدال محتواه برابط يطلب محتوى إطار جديدًا. كل ما علينا فعله وضع رابط داخل Turbo Frame، بحيث يتضمن العرض المطلوب *أيضًا* إطار Turbo له **المعرّف نفسه**.

لنستبدل عرض `/show` بعرض `/edit` لمقالة:

```erb
# views/articles/show.html.erb

...
<%= turbo_frame_tag @article do %>
  Content for our article!
  <%= link_to "Edit Article", edit_article_path(@article) %>
<% end %>
...
```

```erb
# views/articles/edit.html.erb

...
<%= turbo_frame_tag @article do %>
  Form to edit the article
  <%= link_to "Return to Article", @article %>
<% end %>
...
```

هذا كل ما علينا فعله! سيدرك Turbo أن عنوان الوجهة لدينا، أي صفحة `/show` أو `/edit`، فيه Turbo Frame مطابق وسيستبدل منطقة الإطار بمحتوى إطار الصفحة الجديدة. وهناك أمر آخر جدير بالذكر وهو أن هذا يعمل مع النماذج أيضًا. ففي متحكمنا، إذا احتوت الدالة `update` على `redirect_to @article`، فسيُحدَّث Turbo Frame لدينا عند إرسال النموذج تمامًا كما لو نقرنا رابطًا.

الآن وقد صار لدينا إطارات متطابقة يمكنها استبدال محتواها، ماذا عن المحتوى الموجود خارج الإطار؟ كل ما هو خارج الإطار لا يتغير. فلو انتقلنا من `/show` إلى `/edit`، فسيبقى المحتوى خارج الإطار هو نفسه محتوى صفحة `/show`، ولن نتلقى كذلك أي محتوى من خارج إطار `/edit`. نحن لم ننتقل إلى صفحة جديدة، بل طلبنا HTML جديدًا من مسار آخر وأدرجناه في صفحتنا الحالية. كما أن `url` الحالي لا يتغير. سنبقى على المسار `/show`، ولو حدّثنا الصفحة لرأينا عرض `/show` نفسه. (لاحظ أن من الممكن تغيير هذا السلوك الافتراضي باستخدام `data-turbo-action` من Turbo Drive لتقديم سجل المتصفح وتحديث `url` الحالي.)

#### الخروج من Turbo Frame {#breaking-out-of-a-turbo-frame}

قد يكون لديك أحيانًا رابط داخل Turbo Frame تريده أن يعمل كتنقل عادي بين الصفحات. للقيام بذلك، أضف `data-turbo-frame="_top"` إلى العنصر. مثال بدالة Rails المساعدة للروابط:

```erb
<%= link_to "Return to Article", @article, data: { turbo_frame: "_top" } %>
```

#### استهداف Turbo Frame من الخارج {#targeting-a-turbo-frame-from-outside}

يمكننا أيضًا فعل العكس. يمكننا جعل رابط موجود خارج Turbo Frame يتصرف كأنه داخل الإطار ويحدّثه. هذه المرة نضبط السمة `turbo-frame` لتشير إلى معرّف الإطار المحدد. لنفترض أننا نريد تخصيص إطار turbo ليعرض إما قائمة منشورات أو قائمة صور:

```erb
<%= link_to "Show Posts", posts_path, data: { turbo_frame: "list-region" } %>
<%= link_to "Show Images", images_path, data: { turbo_frame: "list-region" } %>

<%= turbo_frame_tag "list-region" %>
```

سيؤدي النقر على أي من الرابطين أعلاه إلى إرسال طلب إلى المسار المقابل وإرجاع المحتوى داخل الإطار `"list-region"`.

#### السمة src والتحميل الكسول {#src-lazy-loading}

يمكن إعطاء الإطارات سمة `src`. وعند توفيرها، سيُملأ الإطار بعد التحميل الأولي للصفحة عبر إرسال طلب منفصل إلى المسار المرتبط. ويمكننا أيضًا تغليف محتوى نائب داخل إطار `src` هذا لصنع [عنصر نائب هيكلي (skeleton placeholder)](https://uxdesign.cc/what-you-should-know-about-skeleton-screens-a820c45a571a) (بالإنجليزية).

على سبيل المثال:

```erb
...
<%= turbo_frame_tag "Articles", src: articles_path do %>
  <div>
    I am a placeholder! After the request to articles_path is finished,
    I will be replaced with the content inside of that page's turbo frame
    with the id of "Articles".
  </div>
<% end %>
```

ويمكننا أيضًا جعل إطاراتنا **تُحمَّل كسولًا** (lazy loaded). فالإطار المحمَّل كسولًا لا يجلب محتواه إلا عندما يصبح مرئيًا في الصفحة. ونجعل الإطار كسولًا بإضافة `loading=lazy`. ويجب أن يكون للإطار الذي له `loading=lazy` سمة `src:` أيضًا ليجلب منها، وإلا فلن يفعل شيئًا. باستخدام مثالنا السابق:

```erb
...
<%= turbo_frame_tag "Articles", src: articles_path, loading: "lazy" do %>
  <div>
    I am a placeholder! I will be replaced when a user scrolls down to see me on the page!
  </div>
<% end %>
```

### Turbo Stream {#turbo-stream}

الآن نعرف كيف نهيّئ عروضنا لاستخدام Turbo Frames، لكن ماذا عن المحتوى الذي يغيّره مستخدمونا؟ لا يمكننا وضع Turbo Frame حول شيء لم يوجد بعد. وهنا تأتي Turbo Stream. ترسل Turbo Streams تغييرات الصفحة على شكل HTML مغلّف بعناصر `<turbo-stream>`. وتحدد Turbo Streams إجراءً لتنفيذه ومعرّف الهدف لعنصر DOM الذي سيُحدَّث بهذا الإجراء. فعلى سبيل المثال، ستستبدل Turbo Stream التي فيها `action="replace"` و`target="body"` عنصر HTML الذي `id="body"` بالعنصر الجديد المسلَّم عبر Turbo Stream. ويمكن إرسال هذه التدفقات استجابةً لطلب مباشر من المتصفح، أو ببثّها عبر اتصال websocket. وسيلتزم هذا الدرس بتنفيذ طلب المتصفح. ويمكن أن تتخذ Turbo Streams 7 إجراءات مختلفة:

- Append
- Prepend
- Before
- After
- Replace
- Update
- Remove

تُسلَّم Turbo Streams عبر متحكمنا. فكما يرسل مستخدموك طلبات `html` ويتلقون ملفات `view.html.erb`، يمكنهم أيضًا تلقي ملفات `view.turbo_stream.erb`. وهذه ليست ملفات عرض مستقلة كما تعرفها، فهي لا تحتوي إلا على بضعة أسطر وتمثل وسيلة لإرسال استجابة Stream إلى المستخدم بدلًا من صفحة جديدة.

#### أول Turbo Stream لنا {#our-first-turbo-stream}

لنفترض أننا صنعنا موقعًا يمكن للمستخدمين فيه إنشاء منشورات. بإضافة `turbo_frame` له سمة `src:` تشير إلى `new_post_path`، وتغليف عرض المنشور `new` لدينا في `turbo_frame_tag` بـ `id` مطابق، يمكننا تضمين نموذج الإجراء `new` في الصفحة نفسها مع قائمة `index`. وقد يبدو ذلك هكذا.

عرض `index` لدينا:

```erb
# views/posts/index.html.erb

<%= turbo_frame_tag "new_post", src: new_post_path %>
<div id="posts">
  <%= render @posts %>
</div>
```

صفحة `new` لدينا مع نموذجها:

```erb
# views/posts/new.html.erb

<%= turbo_frame_tag "new_post" do %>
  <%= form_with model: @post do |form| %>
    <%= form.label :body %>
    <%= form.text_area :body %>
    <%= form.submit %>
  <% end %>
<% end %>
```

الجزء الجزئي `_post` الذي سيُعرض به كل منشور:

```erb
# views/posts/_post.html.erb

<div>
  <%= post.body %>
</div>
```

متحكمنا:

```ruby
# controllers/posts_controller.rb

class PostsController < ApplicationController
  def index
    @posts = Post.all
  end

  def new
    @post = Post.new
  end

  def create
    @post = Post.new(post_params)
    if @post.save
      redirect_to posts_path
    else
      render :new
    end
  end

  private

  def post_params
    params.expect(post: [:body])
  end
end
```

سينتج عن هذا أن تُحمَّل صفحة `posts#index` فقط في البداية، و*بعدها* يُرسل طلب آخر إلى الإجراء `posts#new` في متحكمنا لإدراج النموذج! وهذا يُبقي شيفرتنا أيضًا متوافقة مع مبدأ DRY، لأننا لو اخترنا بدلًا من ذلك إضافة النموذج باستخدام جزء جزئي في صفحة index، فسيظل علينا تكرار إجراء المتحكم `posts#new` أثناء الإجراء `posts#index`.

لكن إذا أرسل المستخدم منشورًا الآن، يحدث شيء غريب! تختفي نافذة النموذج، لكن لا يظهر أي خطأ. فأين ذهب المنشور؟ عندما نحدّث الصفحة نرى أن المنشور قد أُرسل فعلًا. ما يحدث هنا أن Rails لا تعلم أنك تريد Turbo Stream، فلا تستطيع إضافة منشورك تلقائيًا بعد. وبدلًا من ذلك تحاول إعادة توجيهك إلى الصفحة التي أنت فيها أصلًا. و**Turbo Drive** تعترض ذلك وتحمّل نسخة مخبأة من الصفحة لا يوجد فيها محتوى النموذج، فيختفي النموذج.

كل هذا يبدو مخيفًا جدًا وكأن هناك خطأ ما، لكنه سليم. كل ما علينا فعله هو إعداد Turbo Stream وستبدأ القطع كلها بالعمل معًا من جديد.

#### Turbo Stream في المتحكم {#turbo-stream-in-the-controller}

نبدأ بإخبار متحكمنا بأننا نريد قبول صيغة Turbo Stream. ويتم ذلك بالطريقة نفسها التي نقبل بها صيغة مثل JSON. وقد يصبح الإجراء create لدينا الآن:

```ruby
# controllers/posts_controller.rb
...
  def create
    @post = Post.new(post_params)

    respond_to do |format|
      if @post.save
        format.turbo_stream
      else
        format.html { render :new, status: :unprocessable_entity }
      end
    end
  end
```

ما الذي يجري هنا؟ الكتلة `respond_to do |format|` هي وسيلتنا لإخبار المتحكم بأن يفعل أكثر من طلبات صيغة `html`. فإذا حُفظ منشورنا، نريد أن تكون الصيغة التي نرد بها هي صيغة `create.turbo_stream.erb`. وإن لم يُحفظ، نريد الرد بعرض الملف `new.html.erb`. لاحظ أن الفرق بين الصيغ هو امتداد الملف الذي يلي الاسم ويسبق `.erb`.

نضمّن رمز الخطأ `422 Unprocessable Entity` مع ردنا عند عدم حفظ المنشور ليعرف Turbo Drive كيف يتعامل معه فلا تختفي نافذة النموذج بعد الآن.

الآن كل ما علينا فعله هو إنشاء ملف `create.turbo_stream.erb` ليكون ردنا.

#### قالب Turbo Stream {#turbo-stream-template}

تنشئ ملف Turbo Stream داخل مجلد `views` بالطريقة نفسها التي تنشئ بها أي عرض آخر. وفي هذا المثال سيكون موقعه `views/posts/create.turbo_stream.erb`. وسيبدو ملف العرض لدينا هكذا:

```erb
<%= turbo_stream.append "posts", @post %>
```

هذا السطر هو كل ما نحتاج إليه! ما يفعله إنشاء حزمة Turbo Stream بالإجراء `append`. والهدف من الإجراء هو `"posts"`. وهذا هو `<div>` ذو `id="posts"` الذي يحتوي كل منشوراتنا. ستحدد Turbo Stream موقع `<div>` وتضيف `@post` الجديد كليًا إلى أسفله. وسيستخدم `@post` المنشأ حديثًا حتى الجزء الجزئي `_post.html.erb` ليكون بالتخطيط المناسب مثل بقية منشوراتنا. ويعود الفضل في ذلك إلى اصطلاح التسمية في Rails. وإذا خرجت عن اصطلاح Rails، يمكنك تحديد جزء جزئي لاستخدامه داخل قالب `turbo_stream` الخاص بك.

الآن وقد أضفنا الاستجابة `format.turbo_stream` إلى متحكمنا والملف `create.turbo_stream.erb`، يمكننا الآن إنشاء منشور ومشاهدته يُضاف إلى القائمة.

#### نصائح إضافية عن Turbo Stream {#additional-turbo-stream-tips}

لا يتسع الوقت لمزيد من التعمق في كيفية عمل Turbo Stream في هذا الدرس، لكن إليك بعض المواضيع لتبدأ بحثك الشخصي
إن أردت التعلم أكثر:

1. يمكنك ربط عدة إجراءات `turbo_stream` في ملف `turbo_stream.erb` واحد، كأن تريد الإضافة إلى منطقة وتحديث منطقة أخرى
    في الوقت نفسه.

1. لا *يلزمك* إنشاء ملف تخطيط منفصل لصيغ Stream. فعلى سبيل المثال، يمكننا بدلًا من ذلك تغيير السطر في متحكمنا إلى:

    ```ruby
    format.turbo_stream { render turbo_stream: turbo_stream.append('posts', @post) }
    ```

    لكن لا ينبغي أن تفعل ذلك لأي شيء معقد أو مترابط.

1. ربما لاحظت أنك عندما ترسل Post جديدًا، لا يُفرَّغ مربع النص. تحتاج إلى إعادة ضبط عنصر الإرسال ليصبح فارغًا مرة أخرى. وتوفر Hotwire علاجًا لهذه المشكلة بتضمينها Stimulus، وهو إطار JavaScript خفيف. لا تقلق بشأن Stimulus في هذا المثال، فالدرس التالي سيغطي كيفية كتابة متحكمات Stimulus واستخدامها.

### Hotwire Native {#hotwire-native}

آخر أجزاء Turbo شيء لا تحتاج إلى معرفة الكثير عنه في هذا المقرر سوى أنه موجود. تفيد Hotwire Native في تغليف تطبيقك داخل غلاف ملائم للجوال. وإذا كنت مهتمًا بتطوير تطبيقات الجوال وبكيفية استخدام Turbo معها، فقد تستمتع بالاطلاع على العروض التجريبية لهواتف [iOS](https://github.com/hotwired/turbo-ios/blob/main/Demo/README.md) (بالإنجليزية) و[Android](https://github.com/hotwired/turbo-android/blob/main/demo/README.md) (بالإنجليزية).

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اقرأ الأقسام 1 و2 و3 من مقالة Bloomreach بعنوان [What Are Single Page Applications and Why Do People Like Them So Much?](https://www.bloomreach.com/en/blog/what-is-a-single-page-application) (بالإنجليزية)
1. شاهد [فيديو عرض Hotwire التوضيحي](https://www.youtube.com/watch?v=eKY-QES1XQQ) (بالإنجليزية)
    - لم نغطِّ إلا المحتوى حتى الدقيقة 5:40، لكن يمكنك مواصلة المشاهدة بعد ذلك للتعرف أكثر على جوانب أخرى من Hotwire سنغطيها في الدروس القادمة.
    - حُرّر الفيديو ليكون عرضًا سريعًا جدًا. فلا تحاول إيقافه مؤقتًا واستخدامه كدرس تعليمي. فقط استرخِ واستخدم هذا العرض لتشاهد كيف تجتمع Turbo Drive وFrames وStreams بصريًا.
1. تصفّح الأقسام 1-5 من [دليل Turbo (Turbo Handbook)](https://turbo.hotwired.dev/handbook/introduction) (بالإنجليزية)
    - كُتب هذا الدليل ليكون مستقلًا عن الواجهة الخلفية، أي أن الشيفرة التي سترى فيه HTML خالص وليست وسوم Rails، لكنه ما زال مصدرًا مفيدًا للرجوع إليه لمعرفة كيفية عمل Turbo.
1. ألقِ نظرة سريعة على [صفحة معلومات RubyDoc](https://www.rubydoc.info/gems/turbo-rails/) (بالإنجليزية) للجوهرة Turbo-Rails
    - يغطي هذا المصدر الصياغات والوسوم الخاصة بـ Rails التي يمكنك استخدامها مع Turbo. لا تحتاج إلى قراءة شيء الآن، يكفي أن تعرف بوجوده لتعود إليه عندما تحتاج إلى معرفة كيفية استخدام جزء معين من Turbo في تطبيقاتك.

</div>

### مصادر إضافية {#additional-resources}

يحتوي هذا القسم على روابط مفيدة لمحتوى ذي صلة. وهو غير مطلوب، فاعتبره مكمّلًا.

- [معلومات مرجعية عن Turbo](https://turbo.hotwired.dev/reference/drive) (بالإنجليزية)
- اطلع على هذا الدرس التعليمي عن [Turbo Frames وTurbo Stream](https://www.hotrails.dev/turbo-rails/turbo-frames-and-turbo-streams) (بالإنجليزية) لبناء محرر اقتباسات. وللبدء فورًا، أدخل في سطر الأوامر `rails new quote-editor;cd quote-editor;rails g scaffold quote name:string` ثم `rails db:migrate`.
- [منتديات Hotwire الرسمية](https://discuss.hotwired.dev/) (بالإنجليزية)
- تذكّر أنه يمكنك استخدام أدوات المطور في متصفحك [لمراقبة نشاط الشبكة](https://developer.chrome.com/docs/devtools/network/) (بالإنجليزية) ورؤية ما يحدث مع طلبات Turbo واستجاباتها. وإذا لم يعمل شيء، فتحقق مما إذا كان متصفحك قد استقبل رسالة خطأ من Rails. وابحث عن الخط الأحمر.
