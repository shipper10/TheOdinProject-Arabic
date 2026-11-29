### مقدمة {#introduction}

الخاصية `transform` أداة قوية لتغيير مظهر العناصر دون التأثير في تدفق المستند الطبيعي.

ربما رأيتَها قيد العمل في كثير من مواقعك المفضلة! فالتحويلات (transforms) شائعة الاستخدام جدًا للتأثيرات المتحركة. ورغم أننا واثقون من أنك ستحب إنشاء حركات أنيقة خاصة بك، فعلينا أولًا أن نفهم كيف تعمل التحويلات.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- كيفية استخدام التحويلات ثنائية الأبعاد (2D).
- كيفية استخدام التحويلات ثلاثية الأبعاد (3D).
- كيفية ربط عدة تحويلات في سلسلة.
- فوائد استخدام الخاصية `transform`.

### أساسيات التحويلات {#basics-of-transforms}

تأخذ الخاصية `transform` دالة أو أكثر من [دوال التحويل في CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/transform-function) (بالإنجليزية) بوصفها قيمًا لها، وتأخذ تلك الدوال قيمها الخاصة، وهي عادةً زاوية أو رقم.

يمكن تطبيق الخاصية `transform` على جميع العناصر تقريبًا، والاستثناءات هي `<col>` و`<colgroup>` والعناصر المضمَّنة (inline) غير المستبدَلة (non-replaced). ويشير «غير المستبدَل» إلى العناصر التي يكون محتواها موجودًا داخل مستند HTML (`<span>` و`<b>` و`<em>` مثلًا)، بخلاف العنصر «المستبدَل» الذي يكون محتواه خارج المستند ويُستبدَل العنصر نفسه بالمحتوى الخارجي (`<video>` و`<iframe>` و`<img>` مثلًا). لا يلزمك حفظ كل عنصر غير مستبدَل، بل احتفظ بهذه المعرفة في ذهنك إذا حاولتَ تطبيق الخاصية `transform` على عنصر ولم تعرف سبب عدم عملها.

### التحويلات ثنائية الأبعاد {#two-dimensional-transforms}

في هذا القسم سنستعرض التحويلات ثنائية الأبعاد بدوال التحويل التالية: `rotate` و`scale` و`skew` و`translate`.

#### التدوير (Rotate) {#rotate}

هذه هي قيمة دالة التحويل لتدوير عنصر على مستوى ثنائي الأبعاد:

```css
.element {
  transform: rotate();
}
```

فيما يلي CodePen يوضح كيف تؤثر القيمة في العنصر المستهدف.

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="GRMgKeE" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

<span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/GRMgKeE">
2D Rotate | CSS Transform</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

#### التحجيم (Scale) {#scale}

هذه هي قيم دوال التحويل لتحجيم عنصر على مستوى ثنائي الأبعاد:

```css
.element {
  transform: scaleX();
  transform: scaleY();
  transform: scale();
}
```

فيما يلي CodePen يوضح كيف تؤثر كل قيمة في العنصر المستهدف.

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="XWeJrGL" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

<span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/XWeJrGL">
2D Scale | CSS Transform</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

#### الإمالة (Skew) {#skew}

هذه هي قيم دوال التحويل لإمالة عنصر على مستوى ثنائي الأبعاد:

```css
.element {
  transform: skewX();
  transform: skewY();
  transform: skew();
}
```

فيما يلي CodePen يوضح كيف تؤثر كل قيمة في العنصر المستهدف.

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="mdBybgm" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

<span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/mdBybgm">
2D Skew | CSS Transform</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

#### الإزاحة (Translate) {#translate}

هذه هي قيم دوال التحويل لإزاحة عنصر على مستوى ثنائي الأبعاد:

```css
.element {
  transform: translateX();
  transform: translateY();
  transform: translate();
}
```

فيما يلي CodePen يوضح كيف تؤثر كل قيمة في العنصر المستهدف.

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="PoJwYrO" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

<span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/PoJwYrO">
2D Translate | CSS Transform</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

### ربط عدة تحويلات في سلسلة {#chaining-multiple-transforms}

الآن وقد فهمتَ التحويلات ثنائية الأبعاد، سنتعلّم كيف نربطها في سلسلة. يتم ربط عدة تحويلات بإضافة مزيد من دوال التحويل مع مسافة بين كل واحدة والأخرى. ألقِ نظرة على الشيفرة أدناه:

```html
<div class="red-box"></div>
<div class="blue-box"></div>
```

```css
.red-box,
.blue-box {
  position: absolute;
  width: 100px;
  height: 100px;
}

.red-box {
  background: red;
  transform: rotate(45deg) translate(200%);
}

.blue-box {
  background: blue;
  transform: translate(200%) rotate(45deg);
}
```

هناك صندوقان في الموضع نفسه. ربطنا قيم الدالتين `rotate` و`translate` في سلسلة في كلا الصندوقين، لكن بترتيبين مختلفين. خمّن ما يحدث لكل صندوق، ثم انقر على رابط "Result" في CodePen أدناه لترى إن كنتَ مصيبًا.

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css" data-slug-hash="XWeJWWr" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

<span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/XWeJWWr">
Chaining | CSS Transform</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

إذا خمّنتَ بصورة صحيحة، فتهانينا! يُزاح الصندوق الأزرق على المحور X بنسبة 200%، فينتقل مباشرةً إلى اليمين، ثم يدور في مكانه بزاوية 45 درجة. أما الصندوق الأحمر فيدور أولًا بزاوية 45 درجة، ثم يُزاح على المحور X الذي صار مدوَّرًا الآن بنسبة 200%، فينتقل إلى أسفل اليمين.

ورغم أنه يمكنك عمومًا ربط عدة تحويلات بأي ترتيب للحصول على نتائج متنوعة، فهناك استثناء واحد: `perspective`. وهذا ينقلنا بسلاسة إلى القسم التالي الذي تدخل فيه `perspective`.

### التحويلات ثلاثية الأبعاد {#three-dimensional-transforms}

دوال التحويل `rotate` و`scale` و`translate` لا تقتصر على المستويات ثنائية الأبعاد فحسب. بل تعمل مع المستويات ثلاثية الأبعاد أيضًا! لكن لإدراك تأثير ثلاثي الأبعاد في بعض قيم هذه الدوال، يلزم استخدام `perspective`.

ومن هنا فصاعدًا تصبح الأمثلة أكثر تعقيدًا. لا تتردد في اللعب بهذه الخصائص، لكن احرص ألا تنشغل بها كثيرًا عن الدرس.

#### المنظور (Perspective) {#perspective}

هذه هي قيمة دالة التحويل لتحديد المسافة بين المستخدم والمستوى z = 0:

```css
.element {
  transform: perspective();
}
```

جوهريًا، بضبط قيمة `perspective` نخبر الكائن بأن يُعرض كما لو كنا نشاهده من مسافة محددة على المحور z.

وعلى خلاف قيم دوال التحويل الأخرى، يجب التصريح بـ `perspective` أولًا (في أقصى اليسار) عند وجود عدة قيم لدوال التحويل. وفي الأمثلة القادمة على `rotate` و`scale` و`translate` سنتمكن من رؤية كيف تؤثر في العنصر المستهدف.

#### تدوير محور محدد {#rotate-specific-axis}

هذه هي قيم دوال التحويل الإضافية لتدوير عنصر في فضاء ثلاثي الأبعاد:

```css
.element {
  transform: rotateX();
  transform: rotateY();
  transform: rotateZ();
  transform: rotate3d();
}
```

فيما يلي CodePen يوضح كيف تؤثر القيم الثلاث الأولى في العنصر المستهدف.

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="PoJwozR" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

<span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/PoJwozR">
3D Rotate | CSS Transform</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

#### تحجيم محور محدد {#scale-specific-axis}

هذه هي قيم دوال التحويل الإضافية لتحجيم عنصر في فضاء ثلاثي الأبعاد:

```css
.element {
  transform: scaleZ();
  transform: scale3d();
}
```

اطّلع على مكعب MDN ثلاثي الأبعاد قيد العمل مع [`scaleZ`](https://developer.mozilla.org/en-US/docs/Web/CSS/transform-function/scaleZ()) و[`scale3d`](https://developer.mozilla.org/en-US/docs/Web/CSS/transform-function/scale3d()) (بالإنجليزية).

#### إزاحة محور محدد {#translate-specific-axis}

هذه هي قيم دوال التحويل الإضافية لإزاحة عنصر في فضاء ثلاثي الأبعاد:

```css
.element {
  transform: translateZ();
  transform: translate3d();
}
```

لا تفعل `translateZ` الكثير دون `perspective`. وبدلًا من ذلك، تعمل `perspective` و`translateZ` معًا لخلق وهم المسافة ثلاثية الأبعاد عن الكائن المعروض، كما يوضح المثال أدناه.

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="MWEYWpN" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

<span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/MWEYWpN">
TranslateZ | CSS Transform</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

#### المصفوفة (Matrix) {#matrix}

رغم أن matrix ليست دالة تحويل ثلاثية الأبعاد بالمعنى الدقيق، فإنها تُذكر أخيرًا في هذا الدرس لقلة استخدامها. وهذه هي قيم دالة التحويل الخاصة بها.

```css
.element {
  transform: matrix();
  transform: matrix3d();
}
```

المصفوفة طريقة لدمج جميع دوال التحويل في دالة واحدة. وهي نادرة الاستخدام بسبب ضعف قابليتها للقراءة، وتكاد لا تُكتب يدويًا أبدًا. وما لم يكن لديك تحويل معقد جدًا لتطبيقه، فينبغي أن تستخدم قيم دوال التحويل الأخرى بدلًا منها.

يكفيك أن تعرف *أن* هذه الدوال موجودة وكيف تعمل بصورة عامة. لكن ليس من المهم أن تشعر بالارتياح في البناء بها.

### فوائد التحويلات {#benefits-of-transforms}

لتفهم لماذا الخاصية `transform` رائعة، عليك أن تكون على دراية بمحفّزات CSS (CSS triggers). ويمكنك التعرّف عليها في قسم [خط أنابيب البكسل (The Pixel Pipeline)](https://developers.google.com/web/fundamentals/performance/rendering/#the_pixel_pipeline) (بالإنجليزية) من Google's Web Fundamentals.

والفائدة الرئيسة لاستخدام `transform` أنها تحدث أثناء **التركيب** (composition). وهذا يجعل استخدامها أرخص مقارنةً بكثير من خصائص CSS الأخرى. ويمكنك رؤية المحفّزات التي تُنفَّذ مع كل خاصية CSS في هذا [جدول محفّزات CSS](https://web.archive.org/web/20220727225220/https://csstriggers.com/) (بالإنجليزية).

وفائدة أخرى لـ `transform` أنه يمكن تسريعها بالعتاد (hardware-accelerated) عبر [وحدة معالجة الرسوميات (GPU)](https://en.wikipedia.org/wiki/Graphics_processing_unit) (بالإنجليزية) في الجهاز (لا يلزمك أن تفهم كيف تعمل GPU لكن من الجيد أن تعرف المصطلح ومعناه). وهذه الفائدة أبرز عندما يتعلق الأمر بالانتقالات (transitions) والحركات (animations) التي ستتعلّم عنها في الدروس التالية.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. ألقِ نظرة على هذا [العرض التوضيحي من MDN لـ `rotate3d`](https://developer.mozilla.org/en-US/docs/Web/CSS/transform-function/rotate3d()) (بالإنجليزية) ثم اقرأ المزيد عن الخاصية في هذه [مقالة QHMIT عن `rotate3d`](https://www.qhmit.com/css/functions/css_rotate3d_function.cfm) (بالإنجليزية).
1. تعلّم المزيد عن [المنظور في CSS](https://3dtransforms.desandro.com/perspective) (بالإنجليزية).
1. لدى MDN [عرض توضيحي رائع آخر باستخدام `translate3d`](https://developer.mozilla.org/en-US/docs/Web/CSS/transform-function/translate3d()) (بالإنجليزية).
1. اطّلع على [The World of CSS Transforms](https://www.joshwcomeau.com/css/transforms/) (بالإنجليزية) لـ Josh Comeau.

</div>
