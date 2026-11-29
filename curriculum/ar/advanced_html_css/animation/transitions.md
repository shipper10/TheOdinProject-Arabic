### مقدمة {#introduction}

حان الوقت للغوص في عالم انتقالات CSS المثير ومنح عناصر HTML لديك بعض التحولات الأنيقة!

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- ما هو انتقال CSS ومتى يُستخدم.
- معرفة أي خصائص CSS قابلة للتحريك (animatable) وأيها غير قابلة.
- كيفية التأكد من أن انتقالاتك سلسة وعالية الأداء.

### الانتقالات (Transitions) {#transitions}

تتيح لك انتقالات CSS تحريك تغيّر من الحالة الأولية لعنصر إلى حالة نهائية. تخيّل عنصر زر عاديًا بخلفية بيضاء. حين يكون الفأرة بعيدة عن الزر، يبقى الزر ساكنًا في مكانه. ممل. ثم حين تمرّر مؤشر الفأرة فوق الزر، ينتقل لون الخلفية بسلاسة من الأبيض إلى الرمادي إلى الأسود على مدى فترة زمنية. هذا هو انتقال CSS. ألقِ نظرة على Codepen أدناه لترى واحدًا منها قيد العمل.

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="eYGmYRm" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/eYGmYRm">
  CSS Transition (longhand)</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

عندما يكون مؤشر الفأرة بعيدًا عن الزر، يكون الزر في الحالة الأولية. وعندما تمرّر المؤشر فوقه، فإنك تُدخل الحالة النهائية - حالة التمرير (hover) - مما يجعل لون الخلفية ينتقل بسلاسة من الأبيض إلى الأسود.

وقد تحقق ذلك باستخدام الخاصية `transition`، وهي في الواقع صيغة مختصرة للخصائص `transition-property` و`transition-duration` و`transition-timing-function` و`transition-delay`.

```css
button {
  /* ... other CSS properties ... */
  transition-property: background-color;
  transition-duration: 1s;
  transition-timing-function: ease-out;
  transition-delay: 0.25s;
}
```

- `transition-property` - تحدد هذه الخاصية أي خاصية CSS ستنتقل. وهي في هذه الحالة `background-color`.
- `transition-duration` - تحدد هذه الخاصية المدة التي سيجري الانتقال على مداها. وفي هذه الحالة سيحدث تغيّر اللون تدريجيًا على مدى ثانية واحدة.
- `transition-timing-function` - تتيح لنا هذه الخاصية تغيير سرعة الانتقال على امتداد مدته. وهنا ستكون القيمة `ease-out`، أي أن تغيّر اللون سيكون أسرع في البداية منه في نهاية الانتقال.
- `transition-delay` - تحدد هذه الخاصية التأخير الذي سيبدأ عنده الانتقال. وفي هذه الحالة يبدأ تغيّر اللون بعد ربع ثانية من استقرار المؤشر على الزر.

وتبدو الخاصية المختصرة هكذا:

```css
button {
  /* ... other CSS properties ... */
  background-color: white;
  transition: background-color 1s ease-out 0.25s;
}

button:hover {
  background-color: black;
}
```

سيحدث الانتقال أعلاه حين يمرّر المستخدم فأرته فوق الزر كما يشير الصنف الزائف `:hover`. وإضافةً إلى `:hover`، أو أي من الأصناف الزائفة الأخرى، يمكنك أيضًا تشغيل الانتقالات بإضافة الفئات أو إزالتها باستخدام JavaScript. فمثلًا، يمكن أن يؤدي النقر على زر إلى إلحاق الفئة "open" بقائمة منسدلة، مما يشغّل انتقال الفتح.

### الأداء {#performance}

عمومًا، لن يكون إبقاء انتقالات CSS عالية الأداء مشكلة. لكن هناك أمرين ينبغي أن تضعهما في اعتبارك.

الأول هو «سياق التراص» (stacking context). ويشير «سياق التراص» إلى تراص عناصر HTML أو وضعها في طبقات داخل حاوية أب على المحور z (بُعد العمق). وموضع العنصر داخل سياق تراص هو نسبي فقط إلى العناصر الأخرى داخل سياق التراص نفسه. وتتحكم الخاصية `z-index` في مدى ابتعاد العنصر إلى الخلف أو اقترابه إلى الأمام في صفحة الويب عند تداخل العناصر. وإضافةً إلى ضبط `z-index` لعنصر ما، يمكن لعدة خصائص CSS أيضًا أن تتسبب في إنشاء سياقات تراص جديدة، مثل `transform` و`opacity` و`filter` وغيرها. وسيناريو ذو صلة بنا هو إجراء انتقال على خاصية `transform` كما يلي:

```css
div {
  width: 100px;
  height: 100px;
  transition: transform 2s 1s;
}

div:hover {
  transform: rotate(180deg);
}
```

لقد أنشأ هذا سياق تراص. ولو أنشأنا مجموعة أخرى من سياقات التراص بوسائل أخرى متنوعة، فعند رسم تحويلنا الأولي سنعيد رسم عنصر `div` لدينا و**كل عنصر مرصوص فوقه في سياق التراص** أيضًا. وإذا تُرك هذا دون ضبط، فقد يجعل انتقالك الذي كان سلسًا كالزبدة بطيئًا وخشنًا.

والأمر الثاني الذي ينبغي أن تضعه في اعتبارك هو أن عليك قصر حركاتك على التأثير في `opacity` و`transform` فقط إن أردتَ أفضل أداء مطلق للحركات في صفحة الويب. نعم، لم ينفّذ مثالنا الأول أعلاه سوى تغيير `background-color`، لكن حتى هذا كان عملية مكلفة بحد ذاتها.

المهم أن يكون لديك فهم راسخ لهذه المفاهيم وأن تستطيع تطبيقها عند الحاجة، لأنه إذا احتجتَ إلى تحويل زر إلى قوس قزح حين يُمرَّر المؤشر فوقه، فالأفضل أن تكون قادرًا على إجراء انتقال لقوس القزح ذاك!

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اقرأ مقالة MDN عن [استخدام انتقالات CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Transitions/Using_CSS_transitions) (بالإنجليزية)، بما في ذلك الروابط الواردة في قسم [تعريف الانتقالات (Defining transitions)](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Transitions/Using_CSS_transitions#defining_transitions) من المقالة. احرص على كتابة الشيفرة مع أي أمثلة لتألف الصيغة.
1. اقرأ هذه المقالة عن [سياق التراص](https://www.joshwcomeau.com/css/stacking-contexts/) (بالإنجليزية).
1. جرّب إضافة المتصفح [CSS Stacking Context inspector](https://chromewebstore.google.com/detail/apjeljpachdcjkgnamgppgfkmddadcki?utm_source=item-share-cb) (بالإنجليزية) لاستكشاف سياقات التراص في صفحة ما وعرض تسلسلها الهرمي واستكشاف مشكلات التخطيط أو إعادة الرسم وإصلاحها.
1. تعرّف على [محفّزات CSS (CSS Triggers)](https://web.archive.org/web/20220727225220/https://csstriggers.com/) (بالإنجليزية) لتفهم كيف يمكن لخصائص CSS القابلة للتحريك أن تؤثر في العرض والأداء. قارن بين خصائص مثل `background-color` و`transform` لترى كيف تؤثر تغييرات CSS المختلفة في خط أنابيب عرض المتصفح.
1. اقرأ هذا [الدليل التفاعلي للانتقالات](https://www.joshwcomeau.com/animation/css-transitions/) (بالإنجليزية).
1. تعلّم كيف [تكتشف مشكلات إعادة الرسم وتنقّحها](https://dzhavat.github.io/2021/02/18/debugging-layout-repaint-issues-triggered-by-css-transition.html) (بالإنجليزية).

</div>
