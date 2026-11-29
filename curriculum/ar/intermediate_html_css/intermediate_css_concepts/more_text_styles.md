### مقدمة {#introduction}

لقد أجريتَ بالفعل بعض عمليات معالجة النصوص في دروس الأساسيات (Foundations). وسيغطي هذا الدرس بعض خصائص CSS المفيدة الأخرى التي يمكن استخدامها عند التعامل مع النصوص.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- ستتعلّم كيفية استخدام خطوط مخصصة في مشاريع الويب الخاصة بك.
- ستتعلّم بعض خصائص CSS الأخرى المتعلقة بالنصوص.

### الخطوط {#fonts}

تناولنا في درس الأساسيات تغيير `font-family` لعنصر ما، لكن هناك بعض الفروق الدقيقة والتفاصيل التي أغفلناها وقتها.

#### حزمة خطوط النظام {#the-system-font-stack}

 إذا استخدمتَ الخاصية `font-family` للتغيير إلى خط مثل `Impact` أو `Times New Roman`، ولم يكن هذان الخطان مثبّتين على حاسوب المستخدم، فسيُعرض خط احتياطي (fallback). وإن لم تكن قد حددتَ خطًا احتياطيًا، فسيُستخدم خط HTML الافتراضي، وهو غالبًا قبيح بعض الشيء. ولهذا السبب من الشائع رؤية حزم خطوط (stacks) طويلة نوعًا ما مدرجة في المشاريع.

إحدى الحزم الشائعة هي [حزمة خطوط النظام](https://css-tricks.com/snippets/css/system-font-stack/) (بالإنجليزية) من CSS Tricks.

```css
body {
  font-family: system-ui, "Segoe UI", Roboto, Helvetica, Arial, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol";
}
```

الغرض من سلسلة عائلات الخطوط التي تبدو مبالغًا فيها هذه هو محاولة استخدام الخط الافتراضي لواجهة مستخدم النظام. فسيمرّ على كل من تلك الخطوط حتى يجد خطًا مثبّتًا على النظام، ثم يستخدمه. وغالبًا ما يعطي استخدام حزمة كهذه نتائج مرضية، خصوصًا إذا كنتَ تريد نمط خط «محايدًا» إلى حد ما.

#### خطوط الويب {#web-fonts}

إذا أردتَ استخدام خط لن يكون متاحًا على جهاز المستخدم، فسيتعين عليك استيراد الخط من مصدر على الإنترنت، إما من مكتبة خطوط وإما من أحد الأصول (assets) على موقعك. وكلتا الطريقتين تستورد الخط وتجعله متاحًا في الخاصية `font-family` في CSS.

ضع في اعتبارك أن من المهم إضافة خط احتياطي. فإذا كنتَ ترتبط بواجهة برمجية خارجية، فلا ضمان لديك بأن عنوان URL لن يتغير، أو بأن الواجهة الخارجية لن تتوقف عن العمل في وقت ما. فوجود خط احتياطي معقول يعني أنه إذا حدث خطأ ما، فلن يبدو موقعك على الأقل معطلًا تمامًا.

وهناك مشكلات أداء في استخدام الملفات المستوردة، ستقرأ عنها أكثر في المهمة. ولذلك، من الأفضل استخدام حزمة خطوط بدلًا من الخطوط المستوردة إذا كان تصميمك يسمح بذلك. لكن هناك أوقاتًا ستريد فيها استخدام خط مستورد.

#### مكتبات الخطوط على الإنترنت {#online-font-libraries}

من الطرائق الشائعة والسهلة للحصول على خطوط *غير* مثبّتة على جهاز المستخدم استخدام مكتبة خطوط على الإنترنت.

ولاستخدام خط من إحدى هذه المكتبات، اذهب إلى الموقع، واختر خطًا، ثم انسخ مقتطفًا من الموقع لاستيراد ذلك الخط من خادمهم إلى موقعك. وسيُعطى لك إما وسم `<link>` لوضعه في HTML هكذا....

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Roboto&display=swap" rel="stylesheet">
```

... وإما وسم `@import` يمكن وضعه في أعلى ملف CSS.

```css
@import url('https://fonts.googleapis.com/css2?family=Roboto&display=swap');
```

من مكتبات الخطوط الشائعة على الإنترنت (على سبيل المثال لا الحصر) [Font Library](https://fontlibrary.org/) و[Font Bunny](https://fonts.bunny.net/) و[Google Fonts](https://fonts.google.com/).

لكن من الاعتبارات المهمة عند استخدام مكتبة خطوط سياسات الخصوصية الخاصة بالمكتبة وأي لوائح قد يلزمك الامتثال لها. فمثلًا، [استخدام واجهة Google Fonts البرمجية ينتهك اللائحة الأوروبية GDPR](https://thehackernews.com/2022/01/german-court-rules-websites-embedding.html) (بالإنجليزية). وإذا كنتَ قلقًا بشأن الامتثال لمثل هذه اللوائح، فيمكنك تنزيل الخط من المكتبة واستضافته بنفسك.

#### الخطوط المستضافة ذاتيًا {#self-hosted-fonts}

يمكنك أيضًا استخدام خط نزّلتَه من الويب. ففي ملف CSS الخاص بك، تستورد خطًا مخصصًا وتعرّفه باستخدام القاعدة `@font-face`، ثم تستخدمه كما تستخدم أي عائلة خطوط أخرى. وهناك أنواع متعددة من صيغ ملفات الخطوط ويمكنك قراءة المزيد عنها بتعمّق في [صفحة fileinfo.com عن صيغ ملفات الخطوط](https://fileinfo.com/filetypes/font) (بالإنجليزية). لكن توخَّ الحذر عند اختيار صيغة ملف الخط، لأن بعضها غير مدعوم من المتصفحات جميعها. ويمكن العثور على قائمة بالمتصفحات وصيغ الخطوط التي تدعمها في [صفحة W3 Schools عن خطوط الويب في CSS](https://www.w3schools.com/css/css3_fonts.asp) (بالإنجليزية).

```css
@font-face {
  font-family: my-cool-font;
  src: url(../fonts/the-font-file.woff);
}

h1 {
  font-family: my-cool-font, sans-serif;
}
```

قد تكون هذه الطريقة *أكثر* موثوقية من الاعتماد على واجهة برمجية لخطوط من جهة خارجية، لكن من الحكمة دائمًا تضمين خط احتياطي.

### أنماط النصوص {#text-styles}

تعلّمتَ أساسيات التعامل مع الخطوط في دروس الأساسيات، لكن هناك أكثر من ذلك بقليل يمكنك فعله بـ CSS في ما يتعلق بالتعامل مع أنماط النصوص. وهذه القواعد كلها بسيطة نسبيًا وواضحة بذاتها. ويمكنك الرجوع إلى التوثيق لأي أسئلة قد تكون لديك.

#### font-style {#font-style}

تُستخدم عادةً لجعل الخط مائلًا. لقد تعلّمتَ عن وسم HTML `<em>` الذي يستخدم خطًا مائلًا، لكن `<em>` *يدل أيضًا* على أن النص الذي يحيط به مهم أو ينبغي التشديد عليه بطريقة ما. وقاعدة عامة جيدة لاتباعها: إذا كنتَ تريد فقط أن يكون النص مائلًا (أو غامقًا أو مسطّرًا أو مظلَّلًا، إلخ)، فاستخدم خاصية CSS. أما إذا كان ينبغي أن يكون للنص نوع من التشديد الدلالي، فاستخدم عنصر HTML الصحيح.

فمثلًا، إذا أردتَ أن يكون نص جميع عناوينك مائلًا فينبغي أن تستخدم `font-style` لتحقيق ذلك. أما إذا أردتَ أن يظهر نص ما *في منتصف جملة* مائلًا للتشديد عليه، فمن المناسب استخدام عنصر `em`. وتؤكد [وثيقة MDN عن عنصر التشديد (Emphasis Element)](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/em) (بالإنجليزية) على ما ذكرناه أعلاه.

ينبغي أن نستخدم `font-style: italic;` إذا كان الميل مطلوبًا لأغراض التنسيق.

```css
h1 {
  font-style: italic;
}
```

وينبغي أن نستخدم عنصر `em` إذا كان الميل مطلوبًا للتشديد.

```html
<p>I <em>never</em> said he stole your money</p>
<p>I never said <em>he</em> stole your money</p>
<p>I never said he stole <em>your</em> money</p>
```

#### letter-spacing {#letter-spacing}

تباعد الأحرف يفعل ما تتوقعه.... فهو يغيّر المسافة بين الأحرف في الكلمة. ويمكن أن يكون ذلك مفيدًا لضبط الخطوط المخصصة التي ترى أن فيها مسافة زائدة أو ناقصة. وقد يكون مرضيًا من الناحية الجمالية في بعض الحالات، كالعناوين.

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="MWomjGr" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/MWomjGr">
  Letter Spacing | CSS Text Styles</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

من البديهي أن تستخدم هذا باعتدال وعناية. لا تجعل موقعك صعب القراءة!

#### line-height {#line-height}

يضبط ارتفاع السطر المسافة بين الأسطر في النص الملتف. وإضافة قليل من ارتفاع السطر يمكن أن تزيد قابلية القراءة.

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="vYZmXzY" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/vYZmXzY">
  Line Height | CSS Text Styles</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

#### text-transform {#text-transform}

تغيّر خاصية تحويل النص حالة الأحرف في النص المعطى. ويمكنك استخدامها، على سبيل المثال، لإجبار وسوم العناوين على أن تكون كلها بأحرف كبيرة، أو لجعل أول حرف من كل كلمة كبيرًا.

ويمكن الاطلاع على الاستخدام في المثال الواضح على [توثيق MDN للويب](https://developer.mozilla.org/en-US/docs/Web/CSS/text-transform) (بالإنجليزية) هذا.

#### text-shadow {#text-shadow}

كما قد تتوقع، تضيف `text-shadow` ظلًّا حول النص في العنصر المحدَّد. وأفضل استخدام لها باعتدال، لكن يمكن استخدامها بتأثير كبير في العناوين أو النصوص العرضية الأخرى.

وتوضح الأمثلة في [صفحة مرجع MDN للخاصية text-shadow](https://developer.mozilla.org/en-US/docs/Web/CSS/text-shadow) (بالإنجليزية) كيفية استخدامها.

#### ellipsis {#ellipsis}

هذه ليست خاصية واحدة، لكنها حيلة مفيدة تحتفظ بها في أدواتك. فمع الخاصية `text-overflow` يمكنك اقتطاع النص الفائض بعلامة حذف (ellipsis). لكن إحداث فيض يتطلب استخدام خصائص أخرى قليلة، لأن السلوك الافتراضي لخروج النص من حاويته لا يُعدّ تقنيًا `overflow` (هذا محيّر، نعرف ذلك. نعتذر).

الشيفرة الكاملة هي:

```css
.overflowing {
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
```

يمكنك الاطلاع على مزيد من التفاصيل ومثال في [مقالة CSS Tricks عن فيض النص بعلامة الحذف](https://css-tricks.com/snippets/css/truncate-string-with-ellipsis/) (بالإنجليزية). (كن مستعدًا للبحث عن تلك المقالة في كل مرة تريد استخدام هذا.)

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اقرأ [مقالة MDN عن خطوط الويب](https://developer.mozilla.org/en-US/docs/Learn/CSS/Styling_text/Web_fonts) (بالإنجليزية) وأنجز التمارين.
1. اقرأ [مقالة web.dev عن أفضل ممارسات الخطوط](https://web.dev/articles/font-best-practices) (بالإنجليزية) لتفهم بعض اعتبارات الأداء للخطوط المستوردة وكيفية تخفيف مشكلاتها.
1. اقرأ [مقالة web.dev عن الطباعة (typography)](https://web.dev/learn/design/typography) (بالإنجليزية) لتفهم بعض الاعتبارات المهمة للمطورين في ما يخص الطباعة.

</div>
