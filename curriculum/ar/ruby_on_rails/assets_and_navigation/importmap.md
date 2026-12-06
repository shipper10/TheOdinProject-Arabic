### مقدمة {#introduction}

قبل Rails 7، كانت هناك مشكلة قديمة في كيفية إدارة حزم JavaScript الخارجية في تطبيق Rails. فقد كان النهج الأصلي تغليف شيفرة JavaScript في جوهرة Ruby (Ruby Gem) ونشرها. ومع أن ذلك وفّر إدارة الإصدارات والاستقرار، فقد جعل تحديث المكتبات إلى أحدث إصداراتها بطيئًا، إذ كان عليك انتظار القائمين على الجوهرة ليحدّثوها ويختبروها ويصدروا نسخة جديدة منها.

وحاولت Rails 6 إصلاح هذا الحل بإنشاء جوهرة تغليف حول [webpack](https://webpack.js.org/) (بالإنجليزية). واستخدمت الجوهرة، التي سُميت Webpacker، مبدأ Rails الشهير «الاصطلاح قبل الإعداد» (convention over configuration) لتمنحك القدرة على استخدام أحدث مكتبات JS لكن بقيم افتراضية معقولة. غير أن ذلك لم يخلُ من المشكلات، وأبرزها أنك كنت بحاجة إلى فهم أعمق لـ Webpacker إن أردت الابتعاد عن تلك الاصطلاحات. وللأسف لم يحل المشكلات التي وُجد لحلها، وصار لا بد من نهج جديد.

ومع Rails 7 لدينا [importmap](https://github.com/rails/importmap-rails) (بالإنجليزية). وقد اختير هذا النهج لإدارة JavaScript في تطبيقاتك لسببين. أولًا، أصبحت ES6 مدعومة في كل المتصفحات المهمة: Chrome وEdge وSafari وFirefox. وثانيًا، أصبح HTTP/2 هو المعيار، أي أن بإمكانك امتلاك اتصال واحد يستجيب للعميل بعدة ملفات صغيرة. والآن يمكنك التخلص من أداة التجميع (bundler) الخاصة بـ JavaScript.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- ما هي خرائط الاستيراد (Import maps).
- كيف تعمل خرائط الاستيراد.
- كيف تُستخدم خرائط الاستيراد.
- ما هي الـ `pin`.

### خرائط الاستيراد {#import-maps}

تتيح لك خرائط الاستيراد استيراد وحدات JavaScript بأسماء منطقية تُربط بملفات ذات إصدارات/بصمات، مباشرةً من المتصفح. فيمكنك بناء تطبيقات JavaScript حديثة باستخدام مكتبات JavaScript المصنوعة لوحدات ES (ESM) دون الحاجة إلى [الترجمة المصدرية](https://en.wikipedia.org/wiki/Source-to-source_compiler) (بالإنجليزية) أو [التجميع](https://www.crft.studio/glossary/bundling) (بالإنجليزية). وهذا يحررك من الحاجة إلى Webpack أو Yarn أو npm أو أي جزء آخر من سلسلة أدوات JavaScript. فكل ما تحتاج إليه هو خط الأصول المضمَّن أصلًا في Rails.

وبهذا النهج ستُسلّم ملفات JavaScript صغيرة كثيرة بدلًا من ملف JavaScript كبير واحد. وبفضل HTTP/2 لم يعد لذلك كلفة جوهرية على الأداء أثناء النقل الأولي، بل يوفر في الواقع مزايا كبيرة على المدى البعيد بفضل ديناميكيات تخزين مؤقت أفضل. ففي السابق كان أي تغيير في أي ملف JavaScript ضمن حزمتك الكبيرة يُبطل الذاكرة المؤقتة للحزمة كلها، أما الآن فلا تُبطل إلا الذاكرة المؤقتة لذلك الملف وحده.

#### كيف تعمل خرائط الاستيراد؟ {#how-do-import-maps-work}

أول ما ينبغي معرفته أن خرائط الاستيراد ليست حلًا خاصًا بـ Rails. بل هي حل قائم رأى فريق Rails أنه أفضل طريقة لإدخال JavaScript إلى تطبيقات Rails كخيار افتراضي سليم. والفكرة الأساسية أن بإمكانك استيراد مكتبات JavaScript إلى تطبيقك بمجرد الإشارة إليها بالاسم بدلًا من الإشارة إلى الموقع الدقيق الذي توجد فيه المكتبة. وخرائط الاستيراد في جوهرها استبدال نصوص لـ «محدِّدات الوحدات المجردة» (bare module specifiers). وإن لم تكن على دراية بـ «محدِّدات الوحدات المجردة» فهي تبدو هكذا: `import React from "react"`. لكن كتابة الاستيرادات بهذه الطريقة وحدها ليست حاليًا طريقة صالحة لتحميل شيفرة JavaScript في الملف الحالي. فالطرق الصالحة حاليًا لذلك مُعرَّفة ضمن ما يسمى مواصفة محمّل ESM، ويمكنك، إن أردت فعلًا، أن تقرأ المزيد عنها من [توثيق Node](https://nodejs.org/api/esm.html) (بالإنجليزية)

ولكي تكون متوافقًا مع ESM، يجب أن تقدم أحد المحدِّدات التالية عند تحميل شيفرة JavaScript

- المسار المطلق:
    `import React from "/Users/Odin/projects/TOP/node_modules/react"`

- المسار النسبي:
    `import React from "./node_modules/react"`

- مسار HTTP:
    `import React from "https://ga.jspm.io/npm:react@18.2.0/index.js"`

وتوفر الجوهرة `importmap-rails` واجهة برمجية لربط «محدِّدات الوحدات المجردة» بإحدى الطرق الثلاث لتحميل حزم ESM JavaScript.

مثال

```ruby
# config/importmap.rb
pin "react", to: "https://ga.jspm.io/npm:react@18.2.0/index.js"
```

ويعني هذا أنه في كل مرة ترى `import React from "react"` في الشيفرة فسيكون الأمر فعليًا كأنك كتبت `import React from "https://ga.jspm.io/npm:react@18.2.0/index.js"`.

#### استخدام خرائط الاستيراد {#using-import-maps}

عند إنشاء تطبيق Rails 7 أو أحدث جديد، تُضاف `importmap-rails` تلقائيًا إلى ملف Gemfile. وتفعل `importmap-rails` بضعة أمور نيابةً عنك. أولًا، يُضاف السطر `<%= javascript_importmap_tags %>` إلى `views/layouts/application.html.erb` الذي يُعدّ إعداد JSON داخل وسم `<script type="importmap">`. ثم يُحمَّل [es-module-shim](https://github.com/guybedford/es-module-shims) (بالإنجليزية). وأخيرًا تُستورد نقطة دخول التطبيق عبر `<script type="module">import "application"</script>`. وداخل `app/javascript/application.js` تُعدّ التطبيق باستيراد أي وحدات عُرِّفت في خريطة الاستيراد. ومن الجيد استخدام أسماء منطقية تطابق أسماء الحزم المستخدمة في NPM، فإن أردت لاحقًا البدء في ترجمة شيفرتك مصدريًا أو تجميعها فلن تضطر إلى تغيير أي استيراد للوحدات.

وتبدأ الإعداد عبر ملف الإعداد الموجود في `config/importmap.rb`. ويُعاد تحميل هذا الملف تلقائيًا في بيئة التطوير عند تغيّر أي شيء. ومع ذلك، إن أزلت pins وأردت اختفاءها من خريطة الاستيراد المعروضة أو من قائمة التحميل المسبق فيجب عليك إعادة تشغيل الخادم.

### خرائط الاستيراد مع حزم NPM {#import-maps-with-npm-packages}

تنزّل `importmap-rails` تبعيات حزم npm لديك وتضمّنها في مشروعك (vendoring) عبر شبكات توصيل محتوى JavaScript (CDNs).

يمكنك استخدام الأمر `./bin/importmap` الذي يُضاف ضمن التثبيت لعمل `pin` أو `unpin` أو `update` لحزم npm في خريطة الاستيراد لديك. ويحلّ هذا الأمر تبعيات الحزمة ويضيف الـ pins إلى `config/importmap.rb`.

```bash
$ ./bin/importmap pin react react-dom
Pinning "react" to vendor/javascript/react.js via download from https://ga.jspm.io/npm:react@18.2.0/index.js
Pinning "react-dom" to vendor/javascript/react-dom.js via download from https://ga.jspm.io/npm:react-dom@18.2.0/index.js
Pinning "scheduler" to vendor/javascript/scheduler.js via download from https://ga.jspm.io/npm:scheduler@0.23.0/index.js
```

وسينتج عن هذا pins في `config/importmap.rb` هكذا:

```ruby
pin "react" # @18.2.0
pin "react-dom" # @18.2.0
pin "scheduler" # @0.23.0
```

تُنزَّل الحزم إلى `vendor/javascript`، ويمكنك إيداعها في نظام التحكم بالإصدارات لديك، وستكون متاحة عبر خط الأصول في تطبيقك.

والآن يمكنك استيرادها في شيفرة JavaScript لديك.

```javascript
import React from "react"
import ReactDOM from "react-dom"
```

وإذا أردت إزالة pin نزّلته:

```bash
$ ./bin/importmap unpin react
Unpinning and removing "react"
```

#### التحميل المسبق للوحدات المثبَّتة {#preloading-pinned-modules}

لتجنب أن يحمّل المتصفح ملفًا بعد آخر قبل أن يصل إلى أعمق استيراد متداخل، تستخدم `importmap-rails` افتراضيًا [modulepreload](https://developers.google.com/web/updates/2017/12/modulepreload) (بالإنجليزية). وإذا لم ترغب في التحميل المسبق لإحدى التبعيات، فأضف `preload: false` إلى الـ pin.

```ruby
# config/importmap.rb
pin "@github/hotkey", to: "@github--hotkey.js" # file lives in vendor/javascript/@github--hotkey.js
pin "md5", preload: false # file lives in vendor/javascript/md5.js
```

```erb
# app/views/layouts/application.html.erb
<%= javascript_importmap_tags %>

# will include the following link before the importmap is setup:
<link rel="modulepreload" href="/assets/javascript/@github--hotkey.js">
```

### اعتبارات خرائط الاستيراد {#importmap-considerations}

مع أن خرائط الاستيراد طريقة رائعة للبدء مع Rails، وتتيح لك الاستفادة سريعًا من مكتبات JavaScript دون القلق من التجميع والترجمة المصدرية، فهناك اعتبارات أوسع ينبغي أن تكون على دراية بها.

الاعتبار الأول هو إدارة التبعيات. ويحدث ذلك عندما تعتمد الحزمة التي تستخدمها على حزم أخرى لتعمل. فاستخدام خرائط الاستيراد يثبّت إصدار التبعيات كما تتطلبه الحزمة التي تستخدمها، لكن ماذا لو أضفت حزمة أخرى تعتمد على التبعية نفسها بإصدار مختلف؟ ستبدأ في تلقي أخطاء، وقد يكون تتبعها صعبًا. وفي هذه المرحلة لا تدير خرائط الاستيراد التبعيات، لذا فأفضل استخدام لها عندما يكون اعتمادك على الحزم الخارجية محدودًا.

وتتصل إدارة التبعيات أيضًا بالاعتبار التالي. كيف تدير إصدارات مكتباتك لتبقيها محدَّثة؟ إذا كنت تستخدم شيئًا مثل webpack الذي يتطلب ملف package.json صريحًا يربط المكتبات بالإصدارات ثم ملف قفل (lock file) لإدارة كل التبعيات، فيمكنك حينها الاعتماد على خدمات مثل [Dependabot](https://github.com/dependabot) (بالإنجليزية) من GitHub لإبقاء تلك الحزم محدَّثة نيابةً عنك بتقديم طلبات سحب (pull requests) على مستودع GitHub لديك لتحديث الحزم. ولا توجد حاليًا طريقة لفعل ذلك عند استخدام خرائط الاستيراد، لذا ستحتاج إلى إدارة تلك التحديثات بنفسك. وماذا لو صدر تحديث أمني حرج لمكتبة تعتمد عليها ولم تكن على علم به؟ قد تترك تطبيقك مكشوفًا لأي شخص يستطيع استغلال ذلك.

واعتبار رئيسي آخر أنك عند استخدام خرائط الاستيراد تملك تحكمًا أقل بكثير في تجميع الأصول، فإن احتجت إلى أي شيء أعقد من مجرد استيراد شيفرة الحزمة الخارجية إلى تطبيقك فلن تنفع خرائط الاستيراد. فهي لا تستطيع ترجمة أي شيفرة مصدريًا ولا تجميعها. وفي هذه الحالة ستحتاج إلى خيار آخر سنغطيه في درس لاحق.

وقد يجعلك كل ما سبق تتساءل لماذا قد تستخدم خرائط الاستيراد أصلًا. نقول إنها في الواقع تعكس «طريقة Rails» جيدًا جدًا. أي أن يكون لديك خيار افتراضي تستخدمه أطول مدة ممكنة، وعندما تتجاوز متطلباتك ذلك الخيار تكون لديك خيارات أخرى تلجأ إليها تضيف طبقة أخرى من التعقيد لكنها مبررة. أما مع Webpacker فكان التعقيد يُلقى عليك حتى لو لم تكن بحاجة إليه. لذا ابدأ بخرائط الاستيراد في كل تطبيقاتك ولا تفكر في تغيير ذلك إلا عند الحاجة.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. أول الأمور أولًا. [ألقِ نظرة سريعة على ملف README للجوهرة `importmap-rails` على GitHub](https://github.com/rails/importmap-rails) (بالإنجليزية). ففيه الكثير مما هنا وأكثر. من المصدر مباشرةً.
1. اقرأ [مقال David Heinemeier Hansson](https://world.hey.com/dhh/modern-web-apps-without-javascript-bundling-or-transpiling-a20f2755) (بالإنجليزية) عن تطبيقات الويب الحديثة دون تجميع JavaScript أو ترجمتها مصدريًا. وهو يشرح فيه لماذا أُضيفت `importmap` إلى Rails 7 وكيف.
1. تنتج Appsignal مقالًا جيدًا هو [Importmaps under the hood](https://blog.appsignal.com/2022/03/02/import-maps-under-the-hood-in-rails-7.html) (بالإنجليزية) يستحق القراءة للحصول على مزيد من المعلومات حول ما غطيناه أعلاه.

</div>

### مصادر إضافية {#additional-resources}

يحتوي هذا القسم على روابط مفيدة لمحتوى ذي صلة. وهو غير مطلوب، فاعتبره مكمّلًا.

- [تدوينة عن استخدام `importmap`](https://blog.kiprosh.com/rails-7-brings-import-maps-into-the-limelight/) (بالإنجليزية)
- [توثيق MDN عن `importmap`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script/type/importmap) (بالإنجليزية) ينبغي أن يغطي أي أسئلة أخرى لديك حول الموضوع.
