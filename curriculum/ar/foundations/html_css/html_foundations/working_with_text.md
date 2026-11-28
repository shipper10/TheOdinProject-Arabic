### مقدمة {#introduction}

معظم المحتوى على الويب نصي، ولذلك ستجد نفسك بحاجة إلى التعامل مع عناصر النص في HTML كثيرًا.

سنتعرّف في هذا الدرس على العناصر النصية التي من المرجّح أن تستخدمها أكثر من غيرها.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- كيفية إنشاء الفقرات.
- كيفية إنشاء العناوين.
- كيفية إنشاء نص غامق.
- كيفية إنشاء نص مائل.
- العلاقات بين العناصر المتداخلة.
- كيفية إنشاء تعليقات HTML.

### الفقرات {#paragraphs}

ماذا تتوقع أن يُخرج النص التالي في صفحة HTML؟

```html
<body>
  Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor
  incididunt ut labore et dolore magna aliqua.

  Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris
  nisi ut aliquip ex ea commodo consequat.
</body>
```

يبدو كأنه فقرتان من النص، ولذلك قد تتوقع أن يظهر بهذه الصورة. لكن الأمر ليس كذلك، كما ترى في الناتج أدناه:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="html,result" data-slug-hash="xxrKqeV" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/xxrKqeV">
  no-paragraphs-example</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

عندما يصادف المتصفح أسطرًا جديدة كهذه في HTML الخاصة بك، فإنه يضغطها في مسافة واحدة. ونتيجة هذا الضغط أن يتجمع كل النص في سطر واحد طويل.

وإذا أردنا إنشاء فقرات في HTML، فعلينا استخدام عنصر الفقرة، الذي يضيف سطرًا جديدًا بعد كل فقرة من فقراتنا. ويُعرَّف عنصر الفقرة بإحاطة المحتوى النصي بوسم `<p>`.

وتغيير مثالنا السابق ليستخدم عناصر الفقرة يحل المشكلة:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="html,result" data-slug-hash="mdwbmdp" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/mdwbmdp">
  pargraph-example</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

### العناوين {#headings}

تختلف العناوين عن عناصر النص الأخرى في HTML: فهي تُعرَض أكبر حجمًا وأكثر غمقًا من بقية النص للدلالة على أنها عناوين.

هناك 6 مستويات مختلفة من العناوين تبدأ من `<h1>` إلى `<h6>`. ويمثل الرقم داخل وسم العنوان مستوى ذلك العنوان. أكبر العناوين وأهمها هو h1، بينما h6 هو أصغر العناوين في أدنى مستوى.

وتُعرَّف العناوين بصورة مشابهة جدًا للفقرات. فمثلًا، لإنشاء عنوان h1، نحيط نص العنوان بوسم `<h1>`.

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="html,result" data-slug-hash="LYLPLbg" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/LYLPLbg">
  HTML-headings-example</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

استخدام المستوى الصحيح من العناوين مهم لأن المستويات توفّر تسلسلًا هرميًا للمحتوى. وينبغي دائمًا استخدام عنوان h1 لعنوان الصفحة ككل، واستخدام العناوين ذات المستويات الأدنى لعناوين المحتوى في أقسام الصفحة الأصغر.

### العنصر strong {#strong-element}

يجعل العنصر `<strong>` النص غامقًا. كما أنه يضع علامة دلالية على النص بأنه مهم؛ وهذا يؤثر في أدوات مثل قارئات الشاشة التي يعتمد عليها المستخدمون ذوو الإعاقات البصرية لاستخدام موقعك. فقد تتغير نبرة الصوت في بعض قارئات الشاشة لإيصال أهمية النص داخل عنصر strong. ولتعريف عنصر strong، نحيط المحتوى النصي بوسم `<strong>`.

يمكنك استخدام strong وحده:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="html,result" data-slug-hash="qBjWXrB" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/qBjWXrB">
  HTML-single-strong-example</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

لكنك على الأرجح ستجد نفسك تستخدم عنصر strong أكثر بكثير مع عناصر نصية أخرى، هكذا:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="html,result" data-slug-hash="wvewqJr" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/wvewqJr">
  HTML-strong-with-paragraph-exmample</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

أحيانًا ستريد جعل النص غامقًا دون منحه معنى الأهمية. وستتعلّم كيف تفعل ذلك في دروس CSS لاحقًا في المنهج.

### العنصر em {#em-element}

يجعل العنصر `<em>` النص مائلًا. كما أنه يضع تأكيدًا دلاليًا على النص، وهذا أيضًا قد يؤثر في أمور مثل قارئات الشاشة. ولتعريف عنصر مؤكَّد عليه، أحط المحتوى النصي بوسم `<em>`.

لاستخدام `<em>` وحده:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="html,result" data-slug-hash="wvewqpp" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/wvewqpp">
  HTML-single-em-example</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

ومرة أخرى، كما هو الحال مع عنصر strong، ستجد نفسك تستخدم عنصر `<em>` في الغالب مع عناصر نصية أخرى:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="html,result" data-slug-hash="VwWZzyj" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/VwWZzyj">
  HTML-em-with-paragraph-example</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

### التداخل والمسافات البادئة {#nesting-and-indentation}

ربما لاحظتَ أننا في جميع أمثلة هذا الدرس نُزيح (indent) أي عناصر داخل عناصر أخرى. وهذا يُعرف بتداخل العناصر (nesting).

وعندما نُدخل عناصر داخل عناصر أخرى، فإننا ننشئ علاقة أب وابن بينها. فالعناصر المتداخلة هي الأبناء، والعنصر الذي تتداخل داخله هو الأب.

في المثال التالي، عنصر body هو الأب والفقرة هي الابن:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="html,result" data-slug-hash="oNwjEvO" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/oNwjEvO">
  HTML-nesting-parent-child</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

وكما في العلاقات الإنسانية، يمكن لعناصر HTML الأبوية أن يكون لها أبناء كثيرون.  وتُعدّ العناصر الواقعة عند مستوى التداخل نفسه إخوة (siblings).

فمثلًا، الفقرتان في الشيفرة التالية أخوان، لأن كلتيهما ابنة لعنصر body وهما عند مستوى التداخل نفسه:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="html,result" data-slug-hash="ZEybrYx" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/ZEybrYx">
  HTML-nesting-siblings</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

نستخدم المسافات البادئة لجعل مستوى التداخل واضحًا ومقروءًا لنا وللمطوّرين الآخرين الذين سيعملون مع HTML الخاصة بنا مستقبلًا. وفي أمثلتنا، أزحنا أي عناصر أبناء بمقدار مسافتين لكل مستوى تداخل.

ستصبح علاقات الأب والابن والأخ بين العناصر أهم بكثير لاحقًا حين نبدأ بتنسيق HTML الخاصة بنا باستخدام CSS وإضافة السلوك باستخدام JavaScript. أما الآن، فمن المهم فقط معرفة الفرق في كيفية ارتباط العناصر ببعضها والمصطلحات المستخدمة لوصف علاقاتها.

### تعليقات HTML {#html-comments}

تعليقات HTML غير مرئية للمتصفح؛ فهي تتيح لنا *التعليق* على شيفرتنا ليقرأها المطوّرون الآخرون أو نحن في المستقبل ويحصلوا على بعض السياق عن شيء قد لا يكون واضحًا في الشيفرة.

ولكتابة تعليق HTML، نحيط التعليق بالوسمين `<!--` و`-->` فقط. فمثلًا:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="html,result" data-slug-hash="abwoyBg" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/abwoyBg">
  HTML-comments-example</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

<div class="lesson-note" markdown="1">

#### اختصار لوحة المفاتيح في VSCode {#vscode-keyboard-shortcut}

إذا وجدتَ كتابة صيغة التعليقات متعبة، فسيساعدك الاختصار التالي على إنشاء تعليق جديد بسرعة، أو تحويل أي سطر إلى تعليق، أو إلغاء التعليق عن أي سطر:

- مستخدمو Mac: <kbd>Cmd</kbd> + <kbd>/</kbd>
- مستخدمو Windows وLinux: <kbd>Ctrl</kbd> + <kbd>/</kbd>

من المهم أن تعرف أن هذه الاختصارات مخصصة لتخطيط لوحة المفاتيح الإنجليزية، وقد لا تعمل بالضرورة مع التخطيطات الأخرى غير الإنجليزية. ونحن واثقون من أنك ستتمكن من إيجاد ما يعادل هذه الاختصارات في تخطيط لوحة المفاتيح لديك.

</div>

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. شاهد [فيديو HTML Paragraph and Headings](https://www.youtube.com/watch?v=yqcd-XkxZNM&t=35s) لـ Kevin Powell (بالإنجليزية).
1. شاهد [فيديو HTML Bold and Italic Text](https://www.youtube.com/watch?v=gW6cBZLUk6M&t=5s) لـ Kevin Powell (بالإنجليزية).
1. لتتدرب على التعامل مع النصوص في HTML، أنشئ صفحة مقال مدونة بسيطة تستخدم عناوين مختلفة وتستخدم فقرات، وتحتوي بعض النصوص في الفقرات بخط غامق ومائل. يمكنك استخدام [Lorem Ipsum](https://en.wikipedia.org/wiki/Lorem_ipsum) (بالإنجليزية) لتوليد نص تجريبي بدل النص الحقيقي أثناء بناء مواقعك. يتضمن VS Code اختصارًا لتوليد lorem ipsum لك. ولتشغيل الاختصار، اكتب `lorem` في السطر الذي تريد النص التجريبي فيه، ثم اضغط مفتاح <kbd>Enter</kbd>، وها قد ولّدتَ نصًا تجريبيًا بسهولة تامة.

</div>
