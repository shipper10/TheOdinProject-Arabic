### مقدمة {#introduction}

ربما لاحظتَ أن بعض قيم الخصائص التي عملتَ بها في CSS لها صيغة مختلفة قليلًا. فحين تكون القيمة كلمة تليها زوج من الأقواس () تحتوي بينها معلومات - كما في background-color: `rgb(0, 0, 0)` - فأنت تستخدم دوال CSS (CSS functions).

في هذا الدرس سنتناول أساسيات ما هي الدالة وبعض الطرائق الشائعة لاستخدامها في CSS.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- التعرّف على الأجزاء الأساسية لدالة CSS.
- التعرّف على الدوال `calc()` و`min()` و`max()` و`clamp()` وكيفية استخدام كلٍّ منها.

### ما هي الدالة وكيف تُستخدم في CSS؟ {#what-is-a-function-and-how-are-they-used-in-css}

على غرار لغات البرمجة، الدوال في CSS هي أجزاء شيفرة قابلة لإعادة الاستخدام تؤدي مهام محددة. وتُمرَّر إلى الدوال «وسائط» (arguments) بين قوسين، وتستخدم الدالة كلًّا منها بطريقة محددة. ومن الأمثلة الشائعة:

```css
color: rgb(0, 42, 255);
background: linear-gradient(90deg, blue, red);
```

هنا، قيمة `color` هي الدالة `rgb()`، التي تقبل وسائط على هيئة أرقام. وهي تعالج هذه الأرقام لتحسب لون rgb المقابل للقيم الثلاث المعطاة. وبالمثل، فإن للخاصية `background` قيمة هي `linear-gradient(90deg, blue, red)`. وتنشئ `linear-gradient` صورة تدرّج باستخدام المعاملات المعطاة لها. وهي تحتاج إلى وسيطين لونيين على الأقل: لونان للانتقال بينهما. وإضافةً إلى ذلك، يمكنك ضبط زاوية اتجاه خط التدرّج (كما فعلنا في المثال)، وإضافة مزيد من قيم الألوان، وغير ذلك.

وعلى خلاف لغات البرمجة التي ستستخدمها في TOP، لا تسمح لنا CSS بإنشاء دوالنا الخاصة. وبدلًا من ذلك تأتي اللغة مع قائمة من الدوال الجاهزة التي ستساعدك على حل أكثر مشكلات التنسيق شيوعًا.

وإلى جانب تحديد الألوان، هناك عدة دوال CSS مفيدة عند تصميم تخطيط الموقع وأحجامه. وتصبح هذه مهمة عند التفكير في التصميم المتجاوب (responsive design).

لنستعرض بعض هذه الدوال: `calc()` و`min()` و`max()` و`clamp()`.

### calc() {#calc}

من أقوى حالات استخدام calc:

- المزج بين الوحدات
- القدرة على التضمين المتداخل `calc( calc () - calc () )`

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="OJxNxya" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/OJxNxya">
  calc() | CSS Functions</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

ألقِ نظرة على كيفية استخدام `calc()` هنا:

```css
:root {
--header: 3rem;
--footer: 40px;
--main: calc(100vh - calc(var(--header) + var(--footer)));
}
```

- `--header` و`--footer` و`--main` كلها أمثلة على متغيرات CSS. وستتعلّم عنها في الدرس التالي.
  
نضبط main لتساوي ناتج: `100vh - (3rem + 40px)`.
وبعبارة أخرى:  `main = 100vh - (header + footer)`.
تتولى `calc()` الحسابات عنا رغم أننا نمزج بين وحدات vh وrem وpx.
وبالجمع مع متغيرات CSS، يمكن لـ `calc()` أن توفّر علينا عناء تكرار قواعد CSS.

ينبغي أن تكون قادرًا على فهم كيفية استخدام `calc()` في تضمين CodePen أعلاه. ونشجعك على اللعب بوحدات وأحجام مختلفة للعناصر لترى النتائج التي تحصل عليها قبل المتابعة.

<div class="lesson-note lesson-note--tip" markdown=1>

#### مثال على calc() {#calc-example}

ما سبق مجرد مثال على كيف يمكن لـ `calc()` أن تؤثر في تخطيط، لكن ضع في اعتبارك أن `calc()` على الأرجح ليست أفضل طريقة لذلك. وسنتحدث أكثر عن التخطيطات في دروس قادمة.

</div>

### min() {#min}

تقوم `min()` بعمل ممتاز في مساعدتنا على إنشاء مواقع متجاوبة. ألقِ نظرة على هذا المثال:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="RwLaLay" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/RwLaLay">
  min() | CSS Functions</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

```css
#iconHolder {
  width: min(150px, 100%);
  height: min(150px, 100%);
  box-sizing: border-box;
  border: 6px solid blue;
}
```

تعمل الدالة `min()` تمامًا مثل الدالتين `Math.min()` في JavaScript و`Array#min` في Ruby. فهي تأخذ قائمة قيم مفصولة بفواصل وتُرجع أصغرها.

وهذا يتحقق مما إذا كانت `100%` من عرض العنصر الأب أصغر من `150px`. فإذا كانت `100%` أضيق من `150px`، سيشغل العنصر العرض الكامل للحاوية (`100%`). وإلا سيكون عرضه `150px`.

يمكنك إجراء عمليات حسابية أساسية داخل `min()`. فمثلًا، `width: min(80ch, 100vw - 2rem);` (ولا تحتاج حتى إلى `calc()` في هذه الحالة).

### max() {#max}

تعمل `max()` بالطريقة نفسها التي تعمل بها `min()`، لكن بالعكس، وهي شبيهة بالدالتين `Math.max()` في JavaScript و`Array#max` في Ruby. فهي تختار أكبر قيمة ممكنة من داخل القوسين.

```css
width: max(100px, 4em, 50%);
```

يقارن ما سبق القيم الثلاث جميعها ويضبط عرض العنصر على أكبرها. فإذا كانت `50%` من الحاوية الأم أكبر من `100px` و`4em`، فسيكون العرض `50%`. وإذا كانت `4em` أكبر من الباقي، فستُستخدم `4em`.

تكون الدالة max أكثر فائدة حين تكون نافذة العرض صغيرة جدًا، أو حين يزيد المستخدم حجم المحتوى باستخدام ميزة التكبير في المتصفح.
وقد لا تجد كثيرًا من الاستخدامات لـ max في البداية، لكنها أداة جيدة ينبغي معرفتها في المشاريع التي تكون فيها إمكانية الوصول مهمة.

### clamp() {#clamp}

`clamp()` طريقة رائعة لجعل العناصر مرنة ومتجاوبة.
وتأخذ `clamp()` ثلاث قيم:

```css
h1 {
  font-size: clamp(1.5rem, 5vw, 3rem);
}
```

1. القيمة الدنيا `1.5rem`
1. القيمة المفضلة `5vw`
1. القيمة القصوى `3rem`

تستخدم دالة CSS `clamp()` هذه القيم لضبط القيمة الدنيا والقيمة المفضلة والقيمة القصوى. وفي المثال أعلاه، يعني ذلك أن أدنى حجم خط مقبول سيكون `1.5rem` وأقصاه `3rem`.

ويُضبط حجم الخط `5vw` بينهما. وتتيح القيمة `5vw` لحجم الخط أن يتحجّم بحسب عرض إطار العرض (viewport)، لكن الحجم مقيَّد بالقيمتين الدنيا والقصوى اللتين ضبطناهما. وجوهريًا، ستحاول ضبط حجم الخط على ما تساويه `5vw` لكنها لن تسمح له بالنزول عن `1.5rem` أو الارتفاع عن `3rem`.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. ألقِ نظرة على [القائمة الكاملة لدوال CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Functions) (بالإنجليزية) وكيفية استخدامها لتكوّن فكرة عما هو ممكن.
1. ألقِ نظرة أكثر تعمقًا على [الدوال `min` و`max` و`clamp` في CSS](https://web.dev/min-max-clamp/) (بالإنجليزية) أثناء عملها.

</div>
