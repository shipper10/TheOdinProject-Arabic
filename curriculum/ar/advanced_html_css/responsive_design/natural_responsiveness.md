### مقدمة {#introduction}

الخطوة الأولى لصنع مواقع متجاوبة هي استخدام تقنيات مرنة *بطبيعتها*. وفي درس لاحق ستتعلّم كيف تعيد ترتيب العناصر في الصفحة كليًا بحسب حجم الشاشة، لكن في معظم الحالات يُفضَّل الاعتماد أولًا على أدوات مثل flexbox وgrid لجعل صفحاتك تعمل على نطاق واسع من الشاشات.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- ستتعلّم بضع نصائح للحفاظ على استجابة مواقعك الطبيعية.

### ليس كل شيء يحتاج إلى CSS {#not-everything-needs-css}

صفحة HTML الخالصة دون أي CSS تكون متجاوبة. زُر [صفحة HTML هذه بلا أي CSS](https://codyloyd.github.io/responsive-html/) (بالإنجليزية) وصغّر متصفحك إلى حجم هاتف. إنها تعمل على نحو مثالي! يمكنك قراءة ذلك الموقع على ساعة Apple Watch.

ليس واقعيًا أن يكون كل موقع تنشئه بسيطًا كنص عادي على صفحة، لكن من المهم أن تتذكر أن معظم العناصر التي تستخدمها في بناء مشروعك متجاوبة إلى أن **تغيّر** أنت ذلك بـCSS. فإذا تعاملتَ مع مشروعك بهذه العقلية وبذلتَ جهدك للحفاظ على تلك الاستجابة الطبيعية، فقد تجد أنه ليس هناك *الكثير* مما يلزمك فعله لجعل مواقعك متجاوبة كما ينبغي.

وبقية هذا الدرس قائمة نصائح يمكنك استخدامها للحفاظ على الاستجابة الطبيعية.

### وسم viewport الوصفي {#the-viewport-meta-tag}

حين بدأت الهواتف المحمولة تحصل على متصفحات ويب، لم تكن معظم المواقع *مهيأة* لدقات شاشات بهذا الصغر. وللالتفاف على ذلك، كانت معظم متصفحات الهواتف تحاكي شاشة أكبر وتعرض نسخة مصغّرة من الصفحة. أما اليوم فنادرًا ما نريد هذا السلوك، لذا علينا أن نحدد أننا نريد عرض مواقعنا بدقة الشاشة الفعلية دون تصغير.

ولهذا السبب ينبغي أن تضيف هذه القطعة داخل `<head>` في ملف HTML الخاص بك في كل مشروع تعمل عليه تقريبًا.

```html
<meta name="viewport" content="width=device-width, initial-scale=1">
```

فهي تضبط العرض الأولي لصفحة الويب على حجم الشاشة الفعلية التي تتصفحها عليها، وتخبرها ألّا تكبّر ولا تصغّر. بسيط!

وعلى الأرجح أنك تستخدم هذا الوسم أصلًا إن كنتَ تستخدم Emmet لتوليد قالب HTML الأساسي لك. (<kbd>!</kbd> + <kbd>ENTER</kbd>)

### تجنّب العرض والارتفاع الثابتين {#avoid-fixed-width-and-height}

العدو الأول للمرونة هو العرض الثابت على عنصر. فإذا وضعتَ `width: 600px` على أي شيء، فلن يستطيع أبدًا أن ينكمش دون ذلك العرض، مما يفسد فرصتك في جعله يتسع على معظم شاشات الهواتف. وبالمثل، فإن وضع ارتفاع ثابت على عنصر قد يسبب مشكلات إذا نفدت المساحة لمحتويات ذلك العنصر.

من الواضح أن السياق هو ما يحدد ما ينجح في حالة معينة، لكن الحل السهل في كثير من الحالات هو استبدال `width` أو `height` بـ`max-width` أو `min-height` (و`min-width` و`max-height` صالحتان أيضًا وقد تكونان مفيدتين بحسب السياق).

في المثال التالي، لاحظ كيف يتسبب العرض الثابت في فيضان الـdiv عن الشاشة! غيّره إلى `max-width` وشاهده ينكمش ليتسع في شاشة المعاينة! انقر على 'Fork on CodePen' ثم 'Save'، ثم انتقل إلى أيقونة 'Open Live View in a New Window' في الأسفل لتراه بحجم النافذة الكامل. جرّب تغيير حجم النافذة لترى كيف تعمل `max-width`. فحين تُعرَّف `max-width` لن يتجاوز العنصر ذلك العرض لكنه سينكمش إذا كانت الشاشة أصغر من أن تستوعبه.

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="GRMpreM" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/GRMpreM">
  max-width | CSS Responsiveness</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

يوضح المثال المعروض أدناه مشكلة الارتفاعات الثابتة. فعلى شاشة بحجم كامل سيتسع النص داخل الصندوق الوردي دون مشكلة، لكن هنا في هذا التضمين الضيق يفيض! والمطلوب هنا أن يكون ارتفاع الـdiv مساويًا `300px` في معظم الحالات، لكنه ينمو بدل أن يسبب فيضانًا حين يضيق المكان على النص. وفي هذه الحالة يحل المشكلة تغيير `height: 300px` إلى `min-height: 300px`.

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="qBjxVYg" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/qBjxVYg">
  height | CSS Responsiveness</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

#### تجنّب الارتفاعات تمامًا {#avoid-heights-altogether}

في *معظم* الحالات ينبغي أن تتجنب تحديد ارتفاع أصلًا. هناك بعض الاستثناءات لهذه القاعدة (ربما الترويسات والتذييلات) لكن ينبغي أن تفضّل استخدام الهامش (margin) والحشو (padding) لزيادة المساحة حول محتواك. فاستخدام الهامش والحشو سيُبقي عناصرك مرنة مهما فعل المحتوى بداخلها.

#### متى يكون العرض الثابت مناسبًا {#when-fixed-widths-are-appropriate}

هناك حالات يكون فيها العرض الثابت مناسبًا. من الصعب وضع قاعدة شاملة، لكن بوجه عام كلما صغرت عروضك زاد قبول جعلها ثابتة. فمثلًا، أيقونة `32px` في صفحتك لن تستفيد من استخدام `max-width` لأنك على الأرجح *لا* تريدها أن تنكمش. وبالمثل، فإن شريطًا جانبيًا عرضه `250px` يحتاج على الأرجح إلى أن يكون `250px` *دائمًا*. وكما في كل شيء، عليك أن تدرس خياراتك وتختار ما يبدو الأنسب.

### استخدم flex وgrid {#use-flex-and-grid}

إليك عبارة بديهية إلى حد يجعلها تبدو مزحة: لقد *أُنشئت* flexbox لإتاحة إنشاء تخطيطات مرنة. واستخدام flex وgrid لا يضمن بالضرورة استجابة مثالية، لكنهما أداتان مفيدتان جدًا. لقد تعلّمتَ أصلًا الخصائص ذات الصلة هنا، لكن أمورًا مثل `flex-wrap` و`minmax` و`auto-fill` في grid وما شابهها يمكن أن تصنع تخطيطات متجاوبة مثيرة للإعجاب دون جهد إضافي كبير.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اقرأ ["Using the viewport meta tag"](https://developer.mozilla.org/en-US/docs/Web/HTML/Viewport_meta_tag) على MDN (بالإنجليزية) لتحصل على قدر أكبر من الخلفية والتفاصيل عن وسم viewport الوصفي وطبيعة دقات الشاشات.
1. [Using Percentages in CSS](https://web.archive.org/web/20251116005914/https://codyloyd.com/2021/percentages/) (بالإنجليزية) مقالة تتناول مزلقًا شائعًا آخر. لا تركّز كثيرًا على أجزاء `@media`، فسنتناول استعلامات الوسائط (media queries) قريبًا جدًا.

</div>
