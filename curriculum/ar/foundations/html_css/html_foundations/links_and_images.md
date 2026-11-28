### مقدمة {#introduction}

الروابط من أهم ميزات HTML. فهي تتيح لنا الربط بصفحات HTML أخرى على الويب. وفي الواقع، هذا هو سبب تسميته بالويب (الشبكة).

سنتعلّم في هذا الدرس كيفية إنشاء الروابط وإضافة لمسة بصرية إلى مواقعنا بتضمين الصور.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- كيفية إنشاء روابط إلى صفحات في مواقع أخرى على الإنترنت.
- كيفية إنشاء روابط إلى صفحات أخرى في مواقعك الخاصة.
- الفرق بين الروابط المطلقة والنسبية.
- كيفية عرض صورة على صفحة ويب باستخدام HTML.

### التحضير {#preparation}

لنتدرب على استخدام الروابط والصور خلال هذا الدرس، نحتاج إلى مشروع HTML نعمل عليه.

1. أنشئ مجلدًا جديدًا باسم `odin-links-and-images`.
1. داخل ذلك المجلد، أنشئ ملفًا جديدًا باسم `index.html`.
1. افتح الملف في VS Code واملأه بالقالب الأساسي المعتاد لـ HTML.
1. وأخيرًا، أضف عنصر h1 التالي إلى body:

```html
<h1>Homepage</h1>
```

### عناصر الربط (anchor) {#anchor-elements}

لإنشاء رابط في HTML نستخدم عنصر الربط (anchor). ويُعرَّف عنصر الربط بإحاطة النص أو عنصر HTML آخر نريده أن يكون رابطًا بوسم `<a>`.

أضف ما يلي إلى body في صفحة `index.html` التي أنشأناها وافتحها في المتصفح:

```html
<a>About The Odin Project</a>
```

ربما لاحظتَ أن النقر على هذا الرابط لا يفعل شيئًا. وذلك لأن وسم الربط وحده لا يعرف إلى أين نريد الربط. علينا أن نخبره بالوجهة التي يذهب إليها. ونفعل ذلك باستخدام سمة HTML.

تمنح سمة HTML معلومات إضافية لعنصر HTML وتوضع دائمًا في الوسم الافتتاحي للعنصر. وتتكوّن السمة عادةً من جزأين: اسم وقيمة؛ لكن ليست كل السمات بحاجة إلى قيمة. وفي حالتنا، نحتاج إلى إضافة السمة `href` (مرجع النص التشعبي hypertext reference) إلى وسم الربط الافتتاحي. وقيمة السمة href هي الوجهة التي نريد أن يذهب إليها رابطنا.

أضف السمة `href` التالية إلى عنصر الربط الذي أنشأناه سابقًا وجرّب النقر عليه مرة أخرى، ولا تنسَ تحديث المتصفح لتُطبَّق التغييرات الجديدة.

```html
<a href="https://www.theodinproject.com/about">About The Odin Project</a>
```

افتراضيًا، سيبدو أي نص محاط بوسم ربط بلا سمة `href` كنص عادي. وإذا كانت السمة `href` موجودة، فسيمنح المتصفح النص لونًا أزرق ويضع تحته خطًا للدلالة على أنه رابط.

والجدير بالذكر أنه يمكنك استخدام وسوم الربط للربط بأي نوع من الموارد على الإنترنت، لا بمستندات HTML الأخرى فحسب. يمكنك الربط بفيديوهات وملفات pdf وصور وما إلى ذلك، لكنك في الغالب ستربط بمستندات HTML أخرى.

### فتح الروابط في علامة تبويب جديدة {#opening-links-in-a-new-tab}

الطريقة الموضحة أعلاه تفتح الروابط في علامة التبويب نفسها التي فيها صفحة الويب المحتوية عليها. وهذا هو السلوك الافتراضي لمعظم المتصفحات ويمكن تغييره بسهولة نسبيًا. كل ما نحتاج إليه سمة أخرى: السمة `target`.

بينما تحدد `href` رابط الوجهة، تحدد `target` أين سيُفتح المورد المرتبط. وإذا لم تكن موجودة، فستأخذ افتراضيًا القيمة `_self` التي تفتح الرابط في علامة التبويب الحالية. ولفتح الرابط في علامة تبويب أو نافذة جديدة (بحسب إعدادات المتصفح) يمكنك ضبطها على `_blank` هكذا:

```html
<a href="https://www.theodinproject.com/about" target="_blank" rel="noreferrer">About The Odin Project</a>
```

ربما لاحظتَ أننا أدخلنا السمة `rel` أعلاه خلسة. تُستخدم هذه السمة لوصف العلاقة بين الصفحة الحالية والمستند المرتبط، ويمكن أن تأخذ عدة قيم. وأكثر القيم صلة بما نناقشه الآن هي:

- `noopener`: تمنع علامة التبويب الجديدة من الوصول إلى الصفحة الأصلية، وهو ما كان سيفتح الباب أمام هجمات التصيّد مثل [tabnabbing](https://owasp.org/www-community/attacks/Reverse_Tabnabbing) (بالإنجليزية). وتضبط المتصفحات الحديثة هذا تلقائيًا لأي روابط فيها `target="_blank"`، لكنك ستظل ترى هذا يُضبط يدويًا كثيرًا لأسباب تتعلق بتوافق المتصفحات القديمة.
- `noreferrer`: مثل `noopener` لكنها تمنع أيضًا تمرير بعض تفاصيل الصفحة الأصلية إلى الصفحة الجديدة؛ [فمعلومات المُحيل (referrer) ليس دائمًا من المرغوب مشاركتها](https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/Referer_header:_privacy_and_security_concerns#the_referrer_problem) (بالإنجليزية).

### الروابط المطلقة والنسبية {#absolute-and-relative-links}

عمومًا، هناك نوعان من الروابط سننشئهما:

- روابط إلى صفحات في مواقع أخرى على الإنترنت.
- روابط إلى صفحات موجودة في مواقعنا الخاصة.

#### الروابط المطلقة {#absolute-links}

تسمى الروابط إلى صفحات في مواقع أخرى على الإنترنت روابط مطلقة (absolute links). ويتكوّن الرابط المطلق النموذجي من الأجزاء التالية: `scheme://domain/path`. ويحتوي الرابط المطلق دائمًا على [المخطط والنطاق](https://developer.mozilla.org/en-US/docs/Learn/Common_questions/Web_mechanics/What_is_a_URL#basics_anatomy_of_a_url) (بالإنجليزية) الخاصين بالوجهة.

لقد رأينا بالفعل رابطًا مطلقًا عمليًا. فالرابط الذي أنشأناه سابقًا إلى صفحة About في The Odin Project كان رابطًا مطلقًا لأنه يحتوي على المخطط والنطاق.

`https://www.theodinproject.com/about`

#### الروابط النسبية {#relative-links}

تسمى الروابط إلى صفحات أخرى داخل موقعنا الخاص روابط نسبية (relative links). ولا تتضمن الروابط النسبية اسم النطاق، فبما أنها صفحة أخرى في الموقع نفسه، فإنها تفترض أن اسم النطاق سيكون هو نفسه نطاق الصفحة التي أنشأنا الرابط فيها.

تتضمن الروابط النسبية مسار الملف إلى الصفحة الأخرى فقط، *نسبةً* إلى الصفحة التي تنشئ الرابط فيها. وهذا مجرد نوعًا ما، فلنرَ هذا عمليًا باستخدام مثال.

داخل المجلد `odin-links-and-images`، أنشئ ملف HTML آخر باسم `about.html` والصق فيه الشيفرة التالية:

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8">
    <title>Odin Links and Images</title>
  </head>

  <body>
    <h1>About Page</h1>
  </body>
</html>
```

وبالعودة إلى صفحة index، أضف عنصر الربط التالي لإنشاء رابط إلى صفحة about:

```html
<body>
  <h1>Homepage</h1>
  <a href="https://www.theodinproject.com/about">About The Odin Project</a>

  <a href="./about.html">About</a>
</body>
```

افتح ملف index في المتصفح وانقر على رابط about للتأكد من أن كل شيء موصول بصورة صحيحة. ينبغي أن يؤدي النقر على الرابط إلى الانتقال إلى صفحة about التي أنشأناها للتو.

يعمل هذا لأن صفحتي index وabout في المجلد نفسه. وتعني `./` في البداية «المجلد الحالي»، فيُترجم المسار بصورة أساسية إلى «في المجلد الحالي، اذهب إلى `about.html`».

لكننا عادةً نريد تنظيم مجلدات مواقعنا بصورة أفضل قليلًا. فعادةً سيكون لدينا `index.html` فقط في المجلد الجذر وكل ملفات HTML الأخرى في مجلد خاص بها.

أنشئ مجلدًا باسم `pages` داخل المجلد `odin-links-and-images` وانقل الملف `about.html` إلى هذا المجلد الجديد.

حدّث صفحة index في المتصفح ثم انقر على رابط about. سيكون معطّلًا الآن. وذلك لأن موقع ملف صفحة about قد تغيّر؛ فالآن حين يبحث الرابط «في المجلد الحالي عن `about.html`» لا يجد شيئًا.

ولإصلاح ذلك، علينا فقط تحديث قيمة `href` لرابط about لتتضمن المجلد `pages` لأنه الآن الموقع الجديد للملف `about.html` *نسبةً* إلى الملف `index.html`.

```html
<body>
  <h1>Homepage</h1>
  <a href="./pages/about.html">About</a>
</body>
```

حدّث صفحة index في المتصفح وجرّب النقر على رابط about مرة أخرى، وينبغي أن يعود إلى العمل.

<div class="lesson-note" markdown="1">

#### الروابط النسبية مع ./ وبدونها {#relative-links-with-and-without}

في المسارات النسبية التي تبدأ من المجلد الحالي، لا تحتاج في بعض الحالات فعلًا إلى تضمين `./` في البداية. وروابط HTML أحد الأمثلة على ذلك. فالرابطان التاليان يعملان بالطريقة نفسها، لأن `./` المفقودة في الثاني تُضاف ضمنيًا:

```html
<a href="./pages/about.html">About</a>
<a href="pages/about.html">About</a>
```

وهناك أشياء أخرى تتيح لك أيضًا حذف `./` عند استخدام مسار نسبي يبدأ من المجلد الحالي. لكن ليس كل شيء يعمل بهذه الطريقة. ففي بعض الأمور، مثل وحدات JavaScript (modules) التي ستصادفها لاحقًا في المنهج، إذا أردتَ استخدام مسار نسبي يبدأ من المجلد الحالي، فإنك *يجب* أن تضمّن `./` في البداية (ولذلك فإن شيئًا مثل `a/b` و`./a/b` *لن* يُعامَلا بالطريقة نفسها).

وهكذا، فمع أنك تستطيع تقنيًا حذف `./` الأولى في HTML دون مشكلة، وستجد حتمًا من يفعل ذلك أحيانًا في الواقع العملي، فقد ترغب شخصيًا في أن تبدأ دائمًا بـ `./` إذا كنت تبدأ من المجلد الحالي. وبذلك لن تقع في الفخ عند التعامل مع شيء يتطلبها فعلًا.

</div>

#### استعارة توضيحية {#a-metaphor}

الروابط المطلقة والنسبية مفهوم يصعب بناء نموذج ذهني جيد له، وقد تساعدك استعارة:

تخيّل اسم نطاقك (`town.com`) مدينة، والمجلد الذي يوجد فيه موقعك (`/museum`) متحفًا، وكل صفحة في موقعك غرفة في المتحف (`/museum/movie_room.html` و`/museum/shops/coffee_shop.html`). فالروابط النسبية مثل `./shops/coffee_shop.html` هي إرشادات للانتقال من الغرفة الحالية (غرفة الأفلام في المتحف `/museum/movie_room.html`) إلى غرفة أخرى (متجر المتحف). أما الروابط المطلقة فهي، في المقابل، إرشادات كاملة تتضمن البروتوكول (`https`) واسم النطاق (`town.com`) والمسار من ذلك النطاق (`/museum/shops/coffee_shop.html`): `https://town.com/museum/shops/coffee_shop.html`.

### الصور {#images}

ستكون المواقع مملة إلى حد كبير لو كانت لا تستطيع عرض النص فقط. ولحسن الحظ، توفّر HTML مجموعة واسعة من العناصر لعرض جميع أنواع الوسائط المختلفة. وأوسعها استخدامًا عنصر الصورة.

لعرض صورة في HTML نستخدم العنصر `<img>`. وعلى خلاف العناصر الأخرى التي صادفناها، فإن عنصر `<img>` عنصر فارغ (void). وكما رأينا سابقًا في المقرر، لا تحتاج العناصر الفارغة إلى وسم ختامي لأنها فارغة بطبيعتها ولا تحتوي على أي محتوى.

وبدل إحاطة المحتوى بوسم افتتاحي وختامي، فإنه يضمّن صورة في الصفحة باستخدام السمة `src` التي تخبر المتصفح أين يوجد ملف الصورة. وتعمل السمة `src` بصورة مشابهة جدًا للسمة `href` في وسوم الربط. ويمكنها تضمين صورة باستخدام المسارات المطلقة والنسبية على حد سواء.

فمثلًا، باستخدام مسار مطلق يمكننا عرض صورة موجودة على موقع The Odin Project:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="html,result" data-slug-hash="gORbExZ" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/gORbExZ">
  absolute-path-image</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

ولعرض صور على موقعك مستضافة على خادم الويب الخاص بك، يمكنك استخدام مسار نسبي.

#### Linux وmacOS وChromeOS {#linux-macos-chromeos}

1. أنشئ مجلدًا جديدًا باسم `images` داخل مشروع `odin-links-and-images`.
1. بعد ذلك، [نزّل صورة التدريب الخاصة بنا](https://unsplash.com/photos/Mv9hjnEUHR4/download?force=true&w=640) وانقلها إلى مجلد images الذي أنشأناه للتو.
1. أعد تسمية الصورة إلى `dog.jpg`.

#### WSL2 {#wsl2}

عندما تنزّل ملفًا من الإنترنت، يوجد في Windows ميزة أمان تنشئ ملفًا مخفيًا `Zone.Identifier` له الاسم نفسه لملفك المنزَّل ويبدو هكذا `mypicture.jpg:Zone.Identifier`. هذا الملف غير ضار، لكننا نود تجنّب نسخه وتكديس مجلداتنا به.

1. أنشئ مجلدًا جديدًا باسم `images` داخل مشروع `odin-links-and-images`.

1. بعد ذلك، [نزّل صورة الكلب](https://unsplash.com/photos/Mv9hjnEUHR4/download?force=true&w=640).

1. انقر بزر الفأرة الأيمن على التنزيل الجديد في أسفل نافذة Chrome واختر "Show in folder".

   1. وبدلًا من ذلك، إن لم تر شيئًا في أسفل نافذة Chrome، فافتح قائمة النقاط الثلاث "Customize and control Google Chrome" واختر عنصر "Downloads". سيعرض هذا جميع تنزيلاتك، ولكل منها زر "Show in folder" خاص به.

1. أعد تسمية الصورة إلى `dog.jpg`.

1. اسحب الملف من مجلد التنزيلات إلى مستكشف ملفات VSCode داخل مجلد `images` الجديد.

   1. وبدلًا من ذلك، باستخدام طرفية Ubuntu، انتقل إلى المجلد الذي تريد نسخ الصورة إليه (`cd ~/odin-links-and-images` مثلًا)

   1. اكتب `cp <space>`

   1. اسحب الصورة `dog.jpg` من نافذة Windows Explorer وأفلتها على نافذة الطرفية، وينبغي أن تظهر هكذا `"/mnt/c/users/username/Downloads/dog.jpg"`

   1. اكتب `<space> .` لتخبر cp أنك تريد نسخ الملف إلى مجلد العمل الحالي. وسيبدو الأمر الكامل شيئًا كهذا:

   ```bash
   cp "/mnt/c/users/username/Downloads/dog.jpg" .
   ```

   1. اضغط <kbd>Enter</kbd> لإتمام الأمر، واستخدم `ls` للتأكد من أن الملف أصبح موجودًا الآن.

إن سحب الملفات من Windows إلى مستكشف ملفات VSCode يمنع نسخ ملفات `Zone.Identifier`. ومن الآن فصاعدًا، في أي وقت تحتاج فيه إلى نسخ صور أو ملفات منزَّلة أخرى إلى WSL2، يمكنك فعل ذلك بهذه الطريقة. وإذا نسخت هذه الملفات `Zone.Identifier` إلى WSL2 عن طريق الخطأ في أي وقت، فيمكنك حذفها بأمان دون أي مشكلة.

#### إضافة صورة إلى ملف HTML {#adding-an-image-to-an-html-file}

وأخيرًا أضف الصورة إلى الملف `index.html`:

```html
<body>
  <h1>Homepage</h1>
  <a href="https://www.theodinproject.com/about">About The Odin Project</a>

  <a href="./pages/about.html">About</a>

  <img src="./images/dog.jpg">
</body>
```

احفظ الملف `index.html` وافتحه في المتصفح لترى Charles في كامل مجده.

<div class="lesson-note lesson-note--warning" markdown="1">

#### ينبغي أن تكون الصور التي تستخدمها مجانية للغرض الذي تنوي استخدامها فيه {#images-you-use-should-be-free-for-your-intended-purpose}

كثير من الصور المجانية على الإنترنت خاضعة لنوع ما من التراخيص. وبحسب الترخيص، قد يُطلب منك نسب الصورة إلى منشئها أو مزوّدها بطريقة ما.

وعادةً، مع مواقع الصور، ستتمكن من الاطلاع على صفحة الدعم/الأسئلة الشائعة (أو ما يشبهها) والعثور على تفاصيل عمّا إذا كنت بحاجة إلى ذكر المصدر للصور التي تستخدمها أم لا. ويمكنك أيضًا دائمًا البحث على الإنترنت عن طرق ذكر المصدر لترخيص محدد عند الحاجة.

وإذا لم تكن متأكدًا مما إذا كان يمكن استخدام صورة مجانية وجدتها أم لا، فلا ضرر من البحث عن شيء آخر يمكنك استخدامه.

</div>

### المجلدات الأم {#parent-directories}

ماذا لو أردنا استخدام صورة الكلب في صفحة about؟ سيكون علينا أولًا أن نصعد مستوى واحدًا خارج مجلد pages إلى مجلده الأم حتى نتمكن من الوصول إلى مجلد images.

وللانتقال إلى المجلد الأم نحتاج إلى استخدام نقطتين في مسار الملف النسبي هكذا: `../`. لنرَ هذا عمليًا، ضمن body في ملف `about.html`، أضف الصورة التالية أسفل العنوان الذي أضفناه سابقًا:

```html
<img src="../images/dog.jpg">
```

لنفصّل هذا:

1. أولًا، سنذهب إلى المجلد الأم للمجلد `pages` وهو `odin-links-and-images`.
1. ثم، من المجلد الأم، يمكننا الدخول إلى المجلد `images`.
1. وأخيرًا، يمكننا الوصول إلى الملف `dog.jpg`.

وباستخدام الاستعارة التي استخدمناها سابقًا، فإن استخدام `../` في مسار ملف يشبه الخروج من الغرفة التي أنت فيها حاليًا إلى الممر الرئيس لتتمكن من الذهاب إلى غرفة أخرى.

### السمة alt {#alt-attribute}

إضافة إلى السمة `src`، ينبغي أن يكون لكل عنصر صورة أيضًا السمة `alt` (النص البديل).

تُستخدم السمة `alt` لوصف الصورة. وستُستخدم بدلًا من الصورة إذا تعذّر تحميلها. كما تُستخدم مع قارئات الشاشة لوصف ما هي الصورة للمستخدمين ذوي الإعاقة البصرية.

هكذا يبدو مثال شعار The Odin Project الذي استخدمناه سابقًا بعد تضمين السمة `alt`:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="html,result" data-slug-hash="ExXjoEp" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/ExXjoEp">
  image-alt-attribute</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

وكتدريب بسيط، أضف السمة `alt` إلى صورة الكلب التي أضفناها إلى مشروع `odin-links-and-images`.

### سمات حجم الصورة {#image-size-attributes}

رغم أن تحديد سمتي الارتفاع والعرض
في وسوم الصور ليس إلزاميًا بدقة، فإنه يساعد المتصفح على تخطيط الصفحة دون أن تقفز الصفحة أو تومض.

ومن العادات الجيدة أن تحدد هاتين السمتين دائمًا على كل صورة، حتى لو كانت الصورة بالحجم الصحيح أو كنت تستخدم CSS لتعديلها. وذلك لمنع قفز المحتوى أثناء تحميل الصور. استخدم الأبعاد الفعلية للصورة عند تحديد الحجم.

إليك مثال شعار Odin Project لدينا بعد تضمين سمتي الارتفاع والعرض:

<p class="codepen" data-height="300" data-default-tab="html,result" data-slug-hash="PogmYGp" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/PogmYGp">
  Image Height and Width Attributes</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

تفضّل وحدّث مشروع `odin-links-and-images` بسمتي العرض والارتفاع على صورة الكلب.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. شاهد فيديوهات Kevin Powell (بالإنجليزية):
   - [HTML Links](https://www.youtube.com/watch?v=tsEQgGjSmkM).
   - [HTML Images](https://www.youtube.com/watch?v=0xoztJCHpbQ).
   - [File Structure](https://www.youtube.com/watch?v=ta3Oxx7Yqbo).
1. اقرأ مقال Interneting is Hard عن [الروابط والصور](https://internetingishard.netlify.app/html-and-css/links-and-images) (بالإنجليزية) واكتب الشيفرة بنفسك أثناء القراءة حتى قسم "Text Alternatives" بما فيه. يقترح هذا المقال أن من الأفضل ضبط أبعاد الصورة بواسطة CSS. وما زلنا نوصي بضبط سمتي العرض والارتفاع على جميع الصور كما ذُكر سابقًا في هذا الدرس.

</div>
