### مقدمة {#introduction}

لقد صار لديك بعض الإلمام بالعلاقات (associations)، وخاصةً الأنواع الأساسية `has_one` و`has_many` و`belongs_to`. وحتى الآن ربما استخدمت هذه العلاقات في الغالب لجلب مجموعات من الكائنات مثل منشورات مستخدم (`user.posts`). وهناك كثير من الأمور المفيدة الأخرى التي تتيح لك Rails فعلها مع العلاقات. وسيسلط هذا القسم الموجز الضوء على بعض الدوال الأكثر فائدة المصاحبة للعلاقات.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- كيف تعرف Rails عادةً أي جدول وأي مفتاح أجنبي تستخدم عندما يكون لديك ارتباط (مثل `User.first.posts`).
- تحديد الخيار `:class_name` في ارتباط.
- تحديد الخيار `:foreign_key`.
- تحديد الخيار `:source`.
- العلاقات متعددة الأشكال (polymorphic associations) ومتى تستخدمها.
- طريقتان لاستخدام ارتباط لإنشاء كائن جديد بدلًا من مجرد استدعاء `YourObject.new`.
- متى ولماذا قد يكون استخدام ارتباط لإنشاء كائن جديد مفيدًا أو مفضلًا.
- كيفية تدمير الكائنات المرتبطة تلقائيًا عند حذف كائن.
- كيفية إعداد ارتباط ذاتي (self-association)، كما في مستخدمين يتابعون مستخدمين.

### أمور أساسية {#basic-stuff}

إن كنت ما زلت غير متمكن من العلاقات الأساسية، فارجع أولًا إلى [درس العلاقات الأساسية](https://www.theodinproject.com/lessons/ruby-on-rails-basic-associations) (بالإنجليزية). والمقصود بهذا القسم فقط استعراض بعض الأمور الأساسية التي ربما لم تتعرض لها بعد.

#### المفاتيح الأجنبية وأسماء الأصناف {#foreign-keys-and-class-names}

عندما تنشئ ارتباطًا، تفترض Rails افتراضين رئيسيين -- أولًا، أن صنف النموذج الذي يشير إليه ارتباطك مشتق مباشرةً من اسم الارتباط، وثانيًا، أن المفتاح الأجنبي في أي علاقة `belongs_to` سيُسمى `yourassociationname_id`. وفي أي وقت تحيد فيه عن هذه الافتراضات، ما عليك إلا إخبار Rails بأي صنف تبحث عنه وأي مفتاح أجنبي تستخدم.

حالة بسيطة جدًا هي مستخدم (User) يستطيع إنشاء عدة منشورات (Posts) لمدونة:

```ruby
  # app/models/user.rb
  class User < ActiveRecord::Base
    has_many :posts
  end
```

```ruby
  # app/models/post.rb
  class Post < ActiveRecord::Base
    belongs_to :user
  end
```

فيمكنك أن تطلب من المستخدم الأول كل منشوراتها بـ `User.first.posts` أو تطلب من المنشور الأول مستخدمه الكاتب بـ `Post.first.user`. وتعرف Rails أن تبحث عن مفتاح أجنبي اسمه `user_id` في جدول Posts. وإذا طلبت `Post.first.user`، فستبحث Rails في جدول Users عن المستخدم الذي معرّفه يقابل عمود `user_id` في جدول Posts. ويكون كل شيء على ما يرام في العالم عندما تقابل أسماء ارتباطاتك مباشرةً أسماء نماذجك وجداولك.

لكن ماذا لو أردت أن يكون هناك نوعان من المستخدمين ينتمي إليهما المنشور -- «الكاتب» (author) و«المحرر» (editor)؟ في هذه الحالة ستحتاج إلى مفتاحين أجنبيين منفصلين في جدول Posts، على الأرجح أحدهما `author_id` والآخر `editor_id`. فكيف تخبر Rails أن كلًّا من هذين المفتاحين الأجنبيين يشير فعلًا إلى User (لتعرف أن تبحث عنهما في جدول Users)؟ ما عليك إلا تحديد الصنف الذي ينبغي أن يشير إليه ارتباطك باستخدام الخيار `:class_name` الحسن التسمية:

```ruby
  # app/models/post.rb
  class Post < ActiveRecord::Base
    belongs_to :author, class_name: "User"
    belongs_to :editor, class_name: "User"
  end
```

في هذه الحالة ستبحث Rails تلقائيًا عن المفتاح الأجنبي المسمى باسم الارتباط، مثل `author_id` أو `editor_id`، في جدول Posts.

وإذا سمّيت الارتباط بشيء لا يطابق تمامًا ما سمّيت به المفتاح الأجنبي في جدولك، فعليك إخبار Rails بذلك أيضًا. وينبغي أن يكون هذا واضحًا إذا فكرت في هذه العلاقة من جانب User. سيكون للمستخدم بعض المنشورات التي هو كاتبها وأخرى هو محررها. وستحتاج إلى إعادة تسمية الارتباط في جانب User أيضًا لإبقاء الأمور في غاية الوضوح، كأن تفصل `authored_posts` عن `edited_posts`.

لكن الآن ليس لدى Rails أدنى فكرة أين تبحث وعمّ تبحث. فافتراضيًا، إذا طلبت `User.first.authored_posts` فستذهب للبحث في جدول `authored_posts` عن مفتاح أجنبي اسمه `user_id` (وكلاهما غير موجود). ولجعلها تشير إلى الجدول الصحيح، نحتاج مرة أخرى إلى تحديد `:class_name`، ولجعلها تستخدم المفتاح الأجنبي الصحيح، نحتاج إلى تحديد `:foreign_key` الصحيح. على سبيل المثال:

```ruby
  # app/models/user.rb
  class User < ActiveRecord::Base
    has_many :authored_posts, foreign_key: "author_id", class_name: "Post"
    has_many :edited_posts, foreign_key: "editor_id", class_name: "Post"
  end
```

والخلاصة الأساسية أن تفترض أن Rails تبحث عن المفتاح الأجنبي المسمى باسم الارتباط في الجدول المسمى باسم الارتباط أيضًا. وإن كان أي من هذه غير صحيح بسبب ارتباط أو مفتاح أجنبي مسمى تسمية إبداعية، فعليك التحديد. وهذا شائع جدًا لجعل ارتباطاتك أوضح قراءةً.

#### المصدر (Source) {#source}

والآن بعد أن اتضح أن عليك إخبار Rails عندما تسمي ارتباطاتك أو مفاتيحك الأجنبية تسمية إبداعية، ينبغي أن نشير إلى أن هناك خطوة إضافية واحدة لازمة إن كنت تستخدم ارتباط `has_many :through` مسمى تسمية إبداعية. تذكّر أن ارتباطات has-many-through هي تلك التي تنشئ فيها «جدولًا وسيطًا» (through table) ليعمل وسيطًا بين نموذجين بينهما علاقة متعدد-إلى-متعدد.

فمثلًا، ربما نغيّر المثال أعلاه بحيث يمكن أن يكون للمنشور في الواقع عدة كتّاب (لكن ما زال له محرر واحد فقط). وسنحتاج إلى إنشاء جدول جديد نسميه `post_authorings`. يضم `post_authorings` هذين النموذجين معًا ويحتوي على عمودين هما `authored_post_id` و`post_author_id`. ربما ترى إلى أين يتجه هذا -- فقد سمّينا مفاتيحنا الأجنبية بأسماء أكثر وصفًا وفائدة من مجرد `post_id` و`user_id` لكن ذلك سيتطلب منا إبلاغ Rails بالتغيير. وتبدو نماذجنا هكذا:

```ruby
  # app/models/post.rb
  class Post < ActiveRecord::Base
    has_many :post_authorings, foreign_key: :authored_post_id
    has_many :authors, through: :post_authorings, source: :post_author
    belongs_to :editor, class_name: "User"
  end
```

```ruby
  # app/models/user.rb
  class User < ActiveRecord::Base
    has_many :post_authorings, foreign_key: :post_author_id
    has_many :authored_posts, through: :post_authorings
    has_many :edited_posts, foreign_key: :editor_id, class_name: "Post"
  end
```

```ruby
  # app/models/post_authoring.rb
  class PostAuthoring < ActiveRecord::Base
    belongs_to :post_author, class_name: "User"
    belongs_to :authored_post, class_name: "Post"
  end
```

ويبدو نموذج بياناتنا هكذا:

| **users**  |            |
| ---------- | ---------- |
| name       | *string*   |
| created_at | *datetime* |
| updated_at | *datetime* |

| **posts**  |            |
| -----------| ---------- |
| content    | *text*     |
| editor_id  | *integer*  |
| created_at | *datetime* |
| updated_at | *datetime* |

| **post_authorings**  |            |
| -------------------- | ---------- |
| authored_post_id     | *integer*  |
| post_author_id       | *integer*  |
| created_at           | *datetime* |
| updated_at           | *datetime* |

والأمر الرئيسي الذي ينبغي ملاحظته هنا أنه مع ارتباطات has-many-through، تستخدم Rails *اسم الارتباط في الجدول الوسيط* لتحديد أي مفتاح أجنبي واسم جدول تصل إليه. فإذا سُمّي بأي اسم غير منتظم، فستستخدم الخيار `:source` لتحديد أي ارتباط يشير فعلًا إلى حيث نريد الذهاب. ويمكنك اعتبار `:source` مثل `:class_name` تمامًا لكن للارتباطات في «الجدول الوسيط».

وقد يكون من المفيد توضيح ما تفعله Rails. ففي المثال أعلاه، إذا طلبت `Post.first.authors`، فإن Rails «تفكر» نوعًا ما هكذا:

1. لقد طلبت للتو الارتباط «authors» في نموذج Post
1. للوصول إلى «authors» نحتاج أولًا إلى المرور عبر الارتباط `post_authorings` للوصول إلى هناك.
1. وبمجرد أن نصل إلى نموذج `PostAuthoring`، فللوصول إلى `author` سنحتاج إلى استخدام الارتباط `:belongs_to` وسيُسمى `post_author`. ونعرف ذلك لأننا استخدمنا الخيار `:source`. ولو لم نستخدم الخيار `:source` في ارتباط has-many-through الأصلي، لكنا بحثنا عن `belongs_to :author` بدلًا من ذلك.
1. والآن لدينا كل المعلومات التي نحتاج إليها لهيكلة عمليات الضم في SQL وجلب قائمة الكتّاب للمنشور.

يبدو الأمر غريبًا بعض الشيء لكنه المنطق نفسه كما في السابق -- إذا لم تستطع Rails أن تحدد من افتراضاتها أي ارتباطات أو أسماء أصناف أو مفاتيح أجنبية ينبغي أن تستخدم، فعليك تحديدها بنفسك باستخدام `:source` أو `:foreign_key` أو `:class_name`. ويتطلب الأمر بعض الممارسة لكنك ستتقنه. وعادةً تعرف أن هناك مشكلة إذا حصلت على رسائل خطأ من نوع `ActiveRecord::StatementInvalid: SQLite3::SQLException: no such column`.

وبعد أن تفهم الأمور، يظل من المفيد النظر في خرج خادم Rails لترى أي عمليات ضم تُجرى لبناء استعلام SQL. فهذه نافذة رائعة على ما تفعله ارتباطاتك خلف الكواليس (لأن الأمر في النهاية يدور حول إيجاد استعلام SQL الصحيح لتشغيله).

### العلاقات متعددة الأشكال (Polymorphic associations) {#polymorphic-associations}

سنغطي تعدد الأشكال (polymorphism) هنا، لكن إن كان رأسك يدور حقًا من المفاهيم الأخرى، فلا بأس بتصفحه سريعًا فقط. واعتبره «موضوعًا إضافيًا» بدلًا من موضوع أساسي مثل المفاتيح الأجنبية وأسماء الأصناف والمصدر.

قد تكون العلاقات متعددة الأشكال محيرة قليلًا في البداية وليست شائعة جدًا، لكنها مناسبة تمامًا لحالة استخدامها. فهي تستخدم كلمة كبيرة لوصف مفهوم مباشر إلى حد كبير -- ماذا لو كان لديك نموذج واحد يمكن أن ينتمي إلى مجموعة من أنواع النماذج المختلفة؟ مثلًا، لنفترض أنك تبني خدمة مثل Facebook يستطيع فيها المستخدمون التعليق على أي نوع من الأشياء المختلفة التي ينشرها مستخدمون آخرون (مثل النصوص والصور والمقاطع). كيف تجعل التعليق على كل هذه الأنواع المختلفة من الكائنات ممكنًا باستخدام نموذج Comment واحد فقط؟

في الوضع العادي البسيط، سيكون التعليق `belongs_to` إلى Post أو Picture أو Video (أو أيًّا كان ما تعلّق عليه). وسيكون لديك مفتاح أجنبي اسمه شيء مثل `post_id` في جدول Comments. والآن إن أردنا أن نتمكن من التعليق على أنواع متعددة من الأشياء، فنحتاج إلى إيجاد طريقة مختلفة للتعامل مع المفتاح الأجنبي لأن مفتاحًا أجنبيًا واحدًا قد يشير إلى منشور أو صورة أو مقطع وهكذا ولا نعرف أيها... فهو ملتبس. يمكنك ببساطة إنشاء عمود مختلف لكل منها، مثل `post_id` و`image_id` و`video_id`، لكن ذلك يفتقر إلى الأناقة بشدة ومثبّت في الشيفرة (تخيل لو كان هناك 100 نوع مختلف من المنشورات نريد أن نتمكن من التعليق عليها!). علينا الالتزام بعمود مفتاح أجنبي واحد.

ونحل ذلك بتخزين لا المفتاح الأجنبي **id** فحسب، بل أيضًا إشارة إلى **نوع** النموذج الذي يقابله. وبهذه الطريقة، كلما أردت استرجاع تعليق، فإن تحديد نوع الشيء الذي ينتمي إليه يزيل أي لبس فيما تطلبه. لاحظ أن Rails تفعل هذا نيابةً عنك في الخلفية ما دامت تعرف أنك تعمل مع ارتباط متعدد الأشكال.

وعلينا أن نسمي مفتاحنا الأجنبي باسم مختلف قليلًا عن الحالة العادية لأن النموذج الذي يشير إليه ملتبس ولا يمكنك ببساطة استخدام `post_id` أو `picture_id`. والعرف أن تأتي بمصطلح مجرد لنوع الإجراء الذي تقوم به وتستخدمه لتسمية الارتباط. ففي هذه الحالة نحن نعلّق على أشياء وبالتالي يمكننا تسمية المفتاح الأجنبي `"commentable"`. وسترى العرف `*able` مستخدمًا كثيرًا. فقد يبدو الترحيل (migration) لذلك النموذج هكذا:

```ruby
  class CreateComments < ActiveRecord::Migration
    def change
      create_table :comments do |t|
        t.string :title
        t.text :content
        t.integer :commentable_id
        t.string :commentable_type
        t.timestamps
      end
    end
  end
```

وسيُستخدم «Commentable» للإشارة إلى الارتباطات أيضًا. وستحتاج إلى إخبار نموذج Comment أنه متعدد الأشكال فعلًا لتعرف Rails أن تتحقق أيضًا من عمود `commentable_type` عند استخدامه. ويتم ذلك هكذا:

```ruby
  # app/models/comment.rb
  class Comment < ActiveRecord::Base
    belongs_to :commentable, polymorphic: true
  end
```

وفي الجانب الآخر من الارتباط، تعامل تعليقك كأي ارتباط آخر (يصادف أن اسمه غير معياري). وما عليك سوى تحديد الارتباط في كل نموذج `has_many` منه. والتعقيد الوحيد أنه، لأنه يستخدم الاسم «commentable»، عليك تحديده بوصفه اسمًا مستعارًا تمامًا كما تفعل إن كان لأي ارتباط آخر اسم غير معياري:

```ruby
  # app/models/post.rb
  class Post < ActiveRecord::Base
    has_many :comments, as: :commentable
  end

  # app/models/picture.rb
  class Picture < ActiveRecord::Base
    has_many :comments, as: :commentable
  end
```

وتتولى Rails بقية العمل نيابةً عنك. ففي أي وقت تطلب فيه من Picture كل تعليقاتها (`Picture.first.comments`)، ستُرجع Rails التعليقات التي تنتمي إلى تلك الصورة فقط دون أن تقلق بشأن أي شيء آخر.

### الضم الذاتي (Self joins) {#self-joins}

غالبًا ما تكون لديك علاقات بين النوع نفسه من النماذج، مثل مستخدمين يستطيعون متابعة مستخدمين آخرين. وفي هذه الحالة عليك تحديد كلا الارتباطين في نموذج User لكن بتسميتهما بشكل مختلف. وسيكون عليك أن تحدد في ارتباط `has_many` ما سيكون اسم `foreign_key`:

```ruby
  class Employee < ActiveRecord::Base
    has_many :subordinates, class_name: "Employee",
                            foreign_key: "manager_id"

    belongs_to :manager, class_name: "Employee"
  end
```

### دوال مفيدة {#handy-methods}

كما ذُكر في المقدمة، تمنحك الارتباطات حيلًا أنيقة قد لا تخطر ببالك.

#### إنشاء كائنات الارتباط {#creating-association-objects}

هناك اختصاران لإنشاء كائنات ارتباط جديدة. الأول استدعاء `#new` أو `#create` على الارتباط لملء المفتاح الأجنبي تلقائيًا. فمثلًا، إذا كان User `has_many` منشورات (Posts) وكان Post `belongs_to` إلى User:

```bash
  # Long version:
  > user = User.first
  > post = Post.create(title: "sample", user_id: user.id)

  # Shorter version:
  > user = User.first
  > user.posts.create(title: "sample")
```

وحيلة أنيقة أخرى هي إنشاء كائن جديد ثم استخدام عامل الجرف (shovel operator) لإضافته إلى الارتباط. وهذه إحدى الطرق التي **تتصرف بها الارتباطات أحيانًا كالمصفوفات**:

```bash
  > user = User.create(name: "foobar")
  > post = Post.new(title: "sample")
  > user.posts << post
```

سيحفظ هذا المنشور في قاعدة البيانات بالمفتاح الأجنبي لذلك المستخدم. وهو يعادل تقريبًا استدعاء:

```bash
  > post.user_id = user.id
  > post.save
```

وإن أردت فعلًا، يمكنك استبدال الارتباط كله بمجموعة جديدة بجعله مساويًا للمجموعة الجديدة:

```bash
  > user = User.first
  > post1 = Post.find(1)
  > post2 = Post.find(2)
  > user.posts = [post1, post2]  # posts added to that user's collection
```

#### تدمير التابعين (Destroying dependents) {#destroying-dependents}

إذا أنشأ مستخدمك مجموعة من المنشورات ثم قرر حذف حسابه، فكيف تحذف كل المنشورات المرتبطة؟ حدّد الخيار `dependent: :destroy` عند التصريح بالارتباط أول مرة:

```ruby
  # app/models/user.rb
  class User < ActiveRecord::Base
    has_many :posts, dependent: :destroy
  end
```

وهذا مجرد الأكثر شيوعًا من بين عدة خيارات لتحديدها في `:dependent`. وسيشغّل الدالة `destroy` على كل الكائنات التي تنتمي إلى ذلك المستخدم عندما يُدمَّر المستخدم.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اقرأ [دليل Rails عن الارتباطات](https://guides.rubyonrails.org/association_basics.html) (بالإنجليزية). ابدأ بتصفح الفصلين 1 و2 (اللذين ينبغي أن تكون قد أنجزتهما بالفعل).
1. اقرأ كل المحتوى في الفصول 3 و4 و7.

</div>

#### الخلاصة {#conclusion}

في هذا الدرس غطّينا بعض مواد العلاقات الأكثر تقدمًا. العلاقات موجودة في كل مكان في Rails ومفيدة للغاية بسبب كل الدوال الجديدة التي تتيح لك الوصول إليها. وما دمت تتوقف وتفكر فيما تفترضه Rails عند إعدادها، فينبغي أن تستطيع تعديلها كما تحب دون عناء كبير. لكن الممارسة تصنع الإتقان، فواصل بناء مشاريع فيها علاقات وسيترسخ الأمر في النهاية.

### مصادر إضافية {#additional-resources}

يحتوي هذا القسم على روابط مفيدة لمحتوى ذي صلة. وهو غير مطلوب، فاعتبره مكمّلًا.

- [Brush up Your Knowledge of Rails Associations](https://www.sitepoint.com/brush-up-your-knowledge-of-rails-associations/) (بالإنجليزية)
- [Rails' Polymorphic Associations](https://dev.to/adjoa/rails-polymorphic-associations-511n) (بالإنجليزية)
- [Understanding Polymorphic Associations in Rails](https://web.archive.org/web/20210507031450/https://launchschool.com/blog/understanding-polymorphic-associations-in-rails) (بالإنجليزية)
- [RailsCasts #154 Polymorphic Association](http://railscasts.com/episodes/154-polymorphic-association-revised) (بالإنجليزية)
- [Comments with Polymorphic Associations](https://gorails.com/episodes/comments-with-polymorphic-associations) (بالإنجليزية)
- [RailsCasts Pro #394 STI and Polymorphic Associations](http://railscasts.com/episodes/394-sti-and-polymorphic-associations) (بالإنجليزية)
