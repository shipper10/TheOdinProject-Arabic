### مقدمة {#introduction}

الموجِّه (router) هو بوّاب تطبيقك. فعندما يصل طلب HTTP من متصفح المستخدم، يحتاج إلى معرفة أي إجراء متحكم (دالة) ينبغي تشغيله. هل ينبغي أن نعرض صفحة «مستخدم جديد»؟ أم نعدّل مستخدمًا موجودًا بأي بيانات أُرسلت معه؟

الموجِّه في جوهره مجرد خدمة مطابقة. فهو ينظر إلى فعل HTTP (GET وPOST وPUT وDELETE) وعنوان URL المطلوب ويطابقهما مع إجراء المتحكم المناسب لتشغيله. وظيفة بسيطة لكنها أساسية. وإذا لم يجد مسارًا يطابق الطلب، فسيُطلق تطبيقك خطأً.

ومن الأمور المفيدة الأخرى التي تحدث عند دخول طلب إلى تطبيقك أن Rails تلتقط كل المعاملات التي جاءت معه وتتيحها لك في تجزئة خاصة تسمى `params` يمكنك استخدامها لاحقًا في متحكمك. وهذا مفيد في أشياء مثل إرسال النماذج حتى تستطيع لاحقًا استخدام بيانات ذلك النموذج لإنشاء كائنات أو تعديلها.

إذا فتحت ملف المسارات في تطبيق Rails لديك (الموجود في `config/routes.rb`)، فسترى رابطًا إلى قسم التوجيه في أدلة Rails. ويؤدي هذا المورد عملًا جيدًا في شرح كيفية عمله، فلن تكون أبدًا في خطر كبير بأن تضل طريقك.

كثير من الدورات التدريبية والدروس التعليمية تمر مرور الكرام على المسارات، وتبدو سهلة جدًا بعد فوات الأوان، لكن عند تعلم Rails من السهل أن تتعلق بما يجري بالضبط. ولحسن الحظ، فإن كتابة `$ rails routes` في سطر الأوامر ستعطيك خرجًا بكل المسارات المتاحة لتطبيقك. وفي هذا القسم سنتناول ما يجري فعلًا في هذا الملف.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- إعداد المسار الجذر (root route).
- إعداد مسارات RESTful لمورد.
- إعداد مسارات مخصصة لمورد.
- إجراءات المتحكم الـ 7 في RESTful.
- كيفية الحصول على قائمة بكل المسارات الممكنة لتطبيق Rails الحالي.
- دوال المساعدة لإنشاء رابط تنقل على صفحة الويب.

### الجذر {#root}

أهم مسار في ملفك هو عنوان URL الجذر... أين ينبغي أن يُودَع المستخدمون عندما يصلون إلى `http://supercutekittenphotos.com`؟ فقط أخبر Rails بأي متحكم وإجراء يُربط بهما ذلك المسار، وهكذا يكون:

```ruby
  root to: "kittens#index"  #kittens controller, index action (method)
```

تذكّر، عندما نقول «إجراء» (action) فإننا نقصد فعلًا «الدالة داخل المتحكم التي تحمل هذا الاسم»، مثلًا الإجراء `index` هو فقط الدالة `index` المعرَّفة في KittensController*

### مسارات RESTful {#restful-routes}

إذا تذكرت نقاشنا السابق عن REST، فهناك في الأساس سبعة أنواع رئيسية من الإجراءات التي يمكنك (وينبغي لك) فعلها على «مورد»، أي كائن مثل منشور تدوينة أو مستخدم... شيء له نموذج قاعدة بيانات خاص به. ومن ذلك النقاش، هي:

1. GET كل المنشورات (أي **«index»** للمنشورات)
1. GET منشور واحد محدد فقط (أي **«show»** لذلك المنشور)
1. GET الصفحة التي تتيح لك إنشاء منشور جديد (أي عرض صفحة المنشور **«new»**)
1. POST البيانات التي ملأتها للتو لمنشور جديد إلى الخادم ليتمكن من إنشاء ذلك المنشور (أي **«create»** المنشور)
1. GET الصفحة التي تتيح لك تحرير منشور موجود (أي عرض صفحة المنشور **«edit»**)
1. PUT البيانات التي ملأتها للتو لتحرير المنشور إلى الخادم ليتمكن فعلًا من إجراء التحديث (أي **«update»** المنشور)
1. DELETE منشور محدد واحد بإرسال طلب حذف إلى الخادم (أي **«destroy»** المنشور)

الكلمات المميّزة تقابل إجراءات المتحكم القياسية في Rails!

يمثل كل واحد من هذه مسار «RESTful»، ولذلك من المنطقي أن تحتاج إلى طريقة لكتابتها في ملف الموجِّه لديك بحيث تُوجَّه الطلبات التي تمثلها فعلًا إلى الإجراء المناسب في متحكمك (في هذه الحالة متحكم «Posts»). وإحدى طرق كتابتها هي الطريقة الطويلة:

```ruby
  get "/posts", to: "posts#index"
  get "/posts/new", to: "posts#new"
  get "/posts/:id", to: "posts#show"
  post "/posts", to: "posts#create"  # usually a submitted form
  get "/posts/:id/edit", to: "posts#edit"
  put "/posts/:id", to: "posts#update" # usually a submitted form
  delete "/posts/:id", to: "posts#destroy"
```

كل مسار من هذه المسارات هو في جوهره دالة Ruby تطابق عنوان URL معينًا وفعل HTTP معينًا مع إجراء المتحكم الصحيح. وهناك أمران ينبغي ملاحظتهما:

1. أول أمر أساسي أن عدة مسارات من هذه تُرسَل إلى عنوان URL **نفسه**... فهي تستخدم فقط أفعال HTTP مختلفة، لذا تستطيع Rails إرسالها إلى إجراء متحكم مختلف. وهذا يربك كثيرًا من المبتدئين.
1. والأمر الآخر أن حقل «id» تسبقه نقطتان رأسيتان... وهذا يخبر Rails فقط «ابحث عن أي شيء هنا واحفظه بوصفه المعرّف (ID) في تجزئة params». وهو يتيح لك إرسال طلب GET للمنشور الأول والمنشور الخامس إلى المسار نفسه، فقط بمعرّف مختلف:

```ruby
  /posts/1  # going to the #show action of the PostsController
  /posts/5  # also going to the #show action of PostsController
```

ستتمكن من الوصول إلى ذلك المعرّف مباشرة من المتحكم بالاستفادة من تجزئة params التي خُزِّن فيها.

### الطريقة التي تكتب بها Rails مسارات RESTful {#the-rails-way-to-write-restful-routes}

تعرف Rails أنك تريد استخدام تلك الإجراءات السبعة طوال الوقت... فابتكروا دالة مساعدة مفيدة تتيح لك أن تفعل في سطر واحد ما كتبناه للتو في سبعة أسطر في ملف مواردنا:

```ruby
  # in config/routes.rb
  ...
  resources :posts
  ...
```

هذا كل شيء. إنها دالة Ruby تُخرج في جوهرها تلك المسارات السبعة التي تحدثنا عنها سابقًا. لا سحر فيها. ترى هذا كثيرًا جدًا، والآن تعرف ما يفعله.

### مسارات Rails ودوال مساعدة المسارات {#rails-routes-and-route-helpers}

مع ذلك السطر أعلاه في ملف مساراتنا، كيف تبدو مساراتنا؟ إذا كتبت `$ rails routes` في سطر الأوامر، فسيُخرج كل المسارات التي يعرفها تطبيقك، وتبدو هكذا:

```bash
  edit_post  GET  /posts/:id/edit(.:format)  posts#edit
```

<div class="lesson-note lesson-note--tip" markdown="1">

#### عرض مسارات Rails {#viewing-rails-routes}

قد يكون خرج الأمر `rails routes` منسقًا بشكل غير صحيح إذا كانت طرفيتك مكبَّرة أو كانت شاشتك ليست عريضة بما يكفي لعرض معلومات المسار. وإذا كان الأمر كذلك، فيمكنك محاولة تصغير الطرفية باستخدام اختصار لوحة المفاتيح <kbd>Ctrl</kbd> + <kbd>-</kbd>. ويمكنك أيضًا استخدام الأمر التالي لعرض قائمة أطول وموسّعة لكل مسار:

```bash
rails routes --expanded
```

وبدلًا من ذلك، إذا كان خادمك يعمل، فيمكنك عرض مساراتك في المتصفح بالانتقال إلى `localhost:3000/rails/info/routes`. ومن مزايا هذا أنك تحصل على شريط بحث للبحث في مسارات مشروعك.

</div>

يمكنك رؤية فعل HTTP الوارد وعنوان URL في الأعمدة الوسطى، ثم إجراء المتحكم الذي يُربطان به على اليمين، وكلها ينبغي أن تكون مألوفة تمامًا لأنك كتبتها للتو في ملف المسارات. والجزء `(.:format)` يعني فقط أنه لا بأس بتحديد امتداد ملف مثل `.doc` في نهاية المسار لكنه غير مطلوب... وسيُحفظ على أي حال في تجزئة `params` لاستخدامه لاحقًا. لكن ماذا في العمود الأقصى؟ ذلك هو «اسم» المسار.

هناك حالات كثيرة تريد فيها أن تتمكن من استرجاع عنوان URL لمسار معين، مثل عندما تريد إظهار روابط تنقل على صفحة الويب الخاصة بك (**لا** تكتب عناوين URL مباشرة في الشيفرة، لأنك ستكون في ورطة عندما تقرر تغيير العناوين وتضطر إلى الدخول وتغييرها بنفسك يدويًا). تعطيك Rails دالة مساعدة تتيح لك إنشاء روابط تسمى `link_to`، لكنك ستحتاج إلى تزويدها بالنص الذي تريد عرضه وعنوان URL الذي تربطه به.

```ruby
  link_to "Edit this post", edit_post_path(3) # don't hardcode 3!
```

نسبق الأحداث قليلًا، لكن في هذه الحالة، يُفترض أن يكون الوسيط الثاني مسارًا أو عنوان URL، لذا نستخدم دالة مساعدة المسار لتوليده. فالدالة `edit_post_path(3)` ستولّد المسار `/posts/3/edit`.

تولّد Rails تلقائيًا دوال مساعدة لك تقابل أسماء جميع مساراتك. وتنتهي هذه الدوال بـ `_path` و`_url`. فـ `path`، كما في `edit_post_path(3)`، ستولّد جزء المسار فقط من عنوان URL، وهو كافٍ لمعظم التطبيقات. أما `url` فستولّد عنوان URL الكامل.

وأي مسارات تتطلب منك تحديد معرّف أو معاملات أخرى ستحتاج منك إلى تزويد دوال المساعدة بها أيضًا (كما فعلنا أعلاه لـ edit). ويمكنك أيضًا إضافة سلسلة استعلام (query string) بإضافة معامل إضافي:

```ruby
  post_path(3, :referral_link => "/some/path/or/something")
```

الآن سيكون المعامل `:referral_link` متاحًا في تجزئة `params` في متحكمك إضافة إلى المجموعة العادية من المعاملات.

### المسارات تذهب إلى إجراءات المتحكم! {#routes-go-to-controller-actions}

لترسيخ أن المسارات تقابل إجراءات المتحكم مباشرة، قد يبدو متحكم نموذجي يفي بالمسارات أعلاه التي يولّدها `resources :posts` هكذا:

```ruby
  # in app/controllers/posts_controller.rb
  class PostsController < ApplicationController

    def index
      # code to grab all posts so they can be
      # displayed in the Index view (index.html.erb)
    end

    def show
      # code to grab the proper Post so it can be
      # displayed in the Show view (show.html.erb)
    end

    def new
      # code to create an empty post and send the user
      # to the New view for it (new.html.erb), which will have a
      # form for creating the post
    end

    def create
      # code to create a new post based on the parameters that
      # were submitted with the form (and are now available in the
      # params hash)
    end

    def edit
      # code to find the post we want and send the
      # user to the Edit view for it (edit.html.erb), which has a
      # form for editing the post
    end

    def update
      # code to figure out which post we're trying to update, then
      # actually update the attributes of that post. Once that's
      # done, redirect us to somewhere like the Show page for that
      # post
    end

    def destroy
      # code to find the post we're referring to and
      # destroy it.  Once that's done, redirect us to somewhere fun.
    end
  end
```

تذكّر أنه يمكنك تشغيل `$ rails routes` في مجلد المشروع لترى جميع المسارات مع متحكماتها وإجراءاتها المقابلة.

### لا نريد المسارات السبعة كلها! {#we-dont-want-all-seven-routes}

أحيانًا لا تريد كل مسارات RESTful السبعة التي توفرها `resources`. سهل، إما أن تحدد فقط ما تريده باستخدام `only` أو فقط ما **لا** تريده باستخدام `except`:

```ruby
  resources :posts, only: [:index, :show]
  resources :users, except: [:index]
```

### المسارات غير RESTful {#non-restful-routes}

بالطبع، لا يتعين عليك أن تفعل كل شيء بطريقة RESTful. وربما ينبغي لك ذلك، لكن هناك أوقاتًا تريد فيها ابتكار مسارك الخاص وربطه بإجراء المتحكم الخاص بك. فقط اتبع الأمثلة التي أعطيناها في الأعلى لمسارات RESTful:

```ruby
  get '/somepath', to: 'somecontroller#someaction'
```

... وبالطبع، ينبغي أن تكون تعليقات `config/routes.rb` مفيدة لك هنا أيضًا.

### المهمة {#assignment}

ينبغي أن تكون لديك فكرة جيدة عمّا يجري في ملف المسارات الآن، لكن لديك على الأرجح أيضًا أسئلة كثيرة. وأدلة Rails تأتي للإنقاذ!

<div class="lesson-content__panel" markdown="1">

1. اقرأ [فصل التوجيه (Routing) في أدلة Rails](http://guides.rubyonrails.org/routing.html) (بالإنجليزية)، الأقسام 1-2.5 و3.1-3.4 و4.6 و6.1
1. شاهد هذا [الشرح الرائع لكيفية عمل REST وHTTP](https://www.youtube.com/watch?v=Q-BpqyOT3a8) (بالإنجليزية). ويمكنك متابعة الدرس باستخدام `curl https://api.github.com`.

   <div class="lesson-note lesson-note--tip" markdown="1">

   #### لا تستخدم إضافة Postman لـ Chrome {#dont-use-the-postman-chrome-extension}

   إضافة Postman لمتصفح Chrome الظاهرة في الفيديو قد أُهملت. استخدم [تطبيق Postman](https://www.postman.com/downloads/) الأصلي أو استخدم نسخة الويب.

   </div>

</div>

### مصادر إضافية {#additional-resources}

يحتوي هذا القسم على روابط مفيدة لمحتوى ذي صلة. وهو غير مطلوب، فاعتبره مكمّلًا.

- [مقالة Medium عن توجيه Rails](https://medium.com/podiihq/understanding-rails-routes-and-restful-design-a192d64cbbb5) (بالإنجليزية). وهي تغطي كثيرًا من الأشياء نفسها التي تغطيها أدلة Rails لكن بنبرة مختلفة قليلًا قد يجدها بعض الناس أسهل هضمًا.
