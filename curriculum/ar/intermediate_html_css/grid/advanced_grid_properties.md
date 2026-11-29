### مقدمة {#introduction}

تعلّمتَ حتى الآن كيف تنشئ شبكة، وكيف تضبط أحجام المسارات، وكيف تضع عناصر الشبكة في صفوف وأعمدة محددة. وأصبح لديك الآن كل ما تحتاج إليه لإنشاء أي نوع من تخطيطات الشبكة الثابتة، لكن ماذا تفعل حين تريد أن تكون شبكتك أكثر استجابةً أو ديناميكيةً أو قابلية لإعادة الاستخدام؟

في هذا الدرس ستتعلّم بعض خصائص Grid المتقدمة التي تساعدك على ذلك.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- إنشاء عدة مسارات شبكة بسهولة أكبر باستخدام الدالة `repeat`.
- إنشاء مسارات شبكة باستخدام الوحدات `fr` بدلًا من حجم صريح.
- ضبط حدود دنيا وعليا ومثالية لحجم المسار.
- استخدام `auto-fit` و`auto-fill` لإنشاء شبكة بعدد ديناميكي من الصفوف أو الأعمدة.
- استخدام `auto-fit`/`auto-fill` مع `minmax()` لإنشاء شبكات مستجيبة.

### الإعداد {#setup}

سنتناول هذا الدرس عمليًا. لنُعدّ شبكة بخمسة أعمدة وصفين ونطبّق بعض التنسيقات حتى يسهل رؤية كل شيء.

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="wvrBBXK" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/wvrBBXK">
  Advanced Properties | CSS Grid</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

في هذا المثال، شيفرة HTML بسيطة إلى حد كبير، لكن لنتحدث سريعًا عن بعض شيفرة CSS المستخدمة التي *لا* ترتبط بالدرس، حتى تفهم سبب استخدامها.

#### محددات grid-item وp وimg {#grid-item-p-img-selectors}

كل الخصائص هنا غايتها أن تبدو عناصر الشبكة لدينا أجمل قليلًا. وهي كلها بسيطة نسبيًا، فلا حاجة إلى الخوض في التفاصيل.

#### grid-container {#grid-container}

بالنسبة إلى حاويتنا، نستخدم بطبيعة الحال `display: grid` لعرض الحاوية بوصفها شبكة CSS. لكن الخاصية التالية قد تكون غير مألوفة لك: `resize: both`. وهي خاصية تتيح للمستخدم تغيير حجم الحاوية بالنقر والسحب من الزاوية السفلية اليمنى. وسيفيدنا هذا حين نبدأ باستخدام خصائص تغيّر أحجام مسارات شبكتنا بحسب حجم الشبكة.

**غيّر مستوى التكبير:** احرص على عرض تضمينات CodePen بمستوى 0.5x أو 0.25x ليكون هناك متسع لتغيير حجم الحاوية.

نستخدم `overflow: auto` لتفعيل التمرير إذا غيّرنا حجم الحاوية إلى أصغر مما تستوعبه شبكتنا.

ونستخدم الخاصيتين `gap` و`padding` لإنشاء منطقة "فاصلة" (gutter) تتيح تصوّر عناصر الشبكة بصورة أفضل.

وأُدرجت الخاصيتان `border` و`background-color` لتبدو الحاوية أجمل.

```css
grid-template-rows: 150px 150px;
grid-template-columns: 150px 150px 150px 150px 150px;
```

من هنا نريد أن نبدأ تركيزنا في هذا الدرس. فلإنشاء صفين وخمسة أعمدة، عرّفنا يدويًا حجم مسار كل صف وكل عمود على حدة.

يا للملل!

حسنًا، ربما لم يكن مملًّا إلى ذلك الحد. لكننا في هذه الحالة أنشأنا شبكة 2x5 فقط، تتسع لعشرة عناصر إجمالًا. تخيّل استخدام هذه الطريقة في تعريف كل عمود وصف لشبكة تتسع لمئات العناصر!

هنا تأتي الدالة `repeat()`.

### Repeat {#repeat}

`repeat()` دالة CSS متاحة لخصائص قوالب CSS Grid، وتتيح لنا تعريف عدد من الصفوف أو الأعمدة والحجم الذي نريده لها دون الحاجة إلى كتابة حجم كل مسار بمفرده يدويًا. فعلى سبيل المثال، في إعدادنا أعلاه:

```css
.grid-container {
  grid-template-rows: 150px 150px;
  grid-template-columns: 150px 150px 150px 150px 150px;
}
```

يمكن إعادة كتابته هكذا:

```css
.grid-container {
  grid-template-rows: repeat(2, 150px);
  grid-template-columns: repeat(5, 150px);
}
```

جرّبه بنفسك!

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="wvrBBxK" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/wvrBBxK">
  repeat | CSS Grid</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

### الوحدات الكسرية {#fractional-units}

بعد أن عرفنا كيف ننشئ بسرعة عدة مسارات شبكة، حان وقت تعلّم كيف نجعلها *ديناميكية*. والديناميكي في هذا السياق يعني "مرنًا" أو "مستجيبًا بطريقة ما". وعكس الديناميكي هو *الثابت*، أي المحدد عند ارتفاع معيّن كالقيمة `150px` التي استخدمناها في إعداد شبكتنا النموذجية.

وأبسط طريقة لجعل عناصر شبكتنا ديناميكية هي استخدام **الوحدات الكسرية** (fractional units)، المعروفة أيضًا باسم `fr`.

الوحدة `fr` هي طريقة لتوزيع *المساحة المتبقية* في الشبكة. فمثلًا، إذا كانت لدينا شبكة من أربعة أعمدة بعرض إجمالي `400px` وأربعة عناصر شبكة، كلٌّ منها على مسار عمود حجمه `1fr`، فينبغي أن يُمنح كل عنصر **كسرًا واحدًا** من تلك المساحة البالغة `400px`، أي 100 بكسل.

لنرَ ما يحدث إذا أعطينا مساراتنا للأعمدة والصفوف في الشبكة النموذجية التي أنشأناها عرضًا ديناميكيًا قدره `1fr` بدلًا من عرض ثابت قدره 150px:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="WNZbbgG" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/WNZbbgG">
  fr Unit 1 | CSS Grid</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

هل لاحظتَ كيف تملأ عناصر شبكتنا الآن العرض والارتفاع كاملَين للشبكة؟ رائع، أليس كذلك؟ والآن جرّب تغيير حجم ذلك المثال وانظر ما يحدث. أروع بكثير!

يمكننا أيضًا أن نطلب من عناصر شبكتنا توزيع المساحة المتبقية بنسب غير متساوية. فمثلًا، إذا قسّمنا الأعمدة الخمسة بإعطاء أول عمودين حجم مسار `2fr` والثلاثة المتبقية حجم مسار `1fr`، فسيحصل أول مسارين على ضعف المساحة المتبقية التي يحصل عليها الباقون. قارن هذا المثال بالسابق:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="QWqwwJG" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/QWqwwJG">
  fr Unit 2 | CSS Grid</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

في هذا المثال يجري الكثير في `grid-template-columns`، لكن خذ دقيقة لفهم ما هو مكتوب:

```css
grid-template-columns: repeat(2, 2fr) repeat(3, 1fr);
```

<div class="lesson-note" markdown="1">

#### طرائق مختلفة لتعريف مسارات الشبكة {#different-ways-to-define-grid-tracks}

ما زلنا نستخدم الدالة `repeat()` هنا، لكن يمكن كتابة هذا أيضًا بالطريقة القديمة!

</div>

المهم هنا أن العمودين الأولين خُصِّصت لهما وحدات `2fr` والثلاثة المتبقية خُصِّصت لها وحدات `1fr`. وهذا يعني أنه مع نمو الشبكة وانكماشها ديناميكيًا ستُوزَّع المساحة بمقادير مختلفة بين هذه الأعمدة، وتحديدًا سيحصل العمودان الأولان على ضعف عدد البكسلات التي يحصل عليها الثلاثة المتبقية.

لاحظ أنك عند تغيير الحجم تنمو عناصر الشبكة بما يتناسب مع عدد وحدات `fr` المخصصة لها، كما ذُكر أعلاه.

ويمكنك أيضًا المزج بين الوحدات الثابتة (مثل `px`) والوحدات الديناميكية (مثل `fr`):

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="RwLNNqX" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/RwLNNqX">
  fr and px Units | CSS Grid</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

ربما لاحظتَ عند هذه النقطة أنك حين تكبّر الشبكة إلى أقصى حد ممكن فلا حدّ لمقدار كبر عناصر الشبكة. أما حين تصغّرها إلى أقصى حد ممكن فهناك حجم "أصغر" واضح تسمح الشبكة لعناصرها ببلوغه. وفي هذه الحالة هو أصغر حجم يمكن أن يكون عليه العنصر `<p>` أو العنصر `<img>` دون أن يفيض. وتسمى هذه النقطة الفاصلة قيمة `min-content` للعنصر. هذه الكلمة المفتاحية CSS مفيدة **جدًا**، لكنها خارج نطاق هذا الدرس. وللمزيد من المعلومات اطّلع على [توثيق MDN عن min-content](https://developer.mozilla.org/en-US/docs/Web/CSS/min-content) (بالإنجليزية).

### أحجام المسارات الدنيا والعليا: min() وmax() {#minimum-and-maximum-track-sizes-min-and-max}

حين نصغّر شبكتنا إلى حجم صغير جدًا، من المطمئن أن نعرف أن المتصفح سيمنع العنصر من الانكماش إلى ما دون قيمة `min-content`. لكننا في معظم الأوقات لا نريد الاعتماد على ذلك. فمن الأفضل كثيرًا أن تقرر أنت بوصفك مطوّرًا صراحةً مدى صغر محتواك وكبره، حتى في أشد الحالات تطرفًا.

تعلّمنا عن `min()` و`max()` في [درسنا السابق عن دوال CSS](https://www.theodinproject.com/lessons/intermediate-html-and-css-css-functions)، لكن مراجعة قصيرة لن تضر. كلتا الدالتين تعيد قيمة بحسب الوسائط التي تمررها إليها. فالدالة `min()` تعيد أصغر القيم الممررة، والدالة `max()` تعيد أكبرها. فمثلًا، `min(100px, 200px)` ستعيد القيمة `100px` في كل مرة، بينما `max(100px, 200px)` ستعيد القيمة `200px` في كل مرة.

ويمكنك تمرير أي عدد تريده من الوسائط إلى هاتين الدالتين:

```css
.grid-container {
  grid-template-rows: repeat(2, min(100px, 200px, 300px, 400px, 500px));
  grid-template-columns: repeat(5, max(100px, 200px, 300px, 400px, 500px));
}
```

وبالطبع، من العبث إعطاء هاتين الدالتين وحدات ثابتة لأن الحساب يصبح بلا معنى: إذ ستُعاد دائمًا أصغر القيم أو أكبرها. ففي المثال أعلاه، سيكون حجم صفوف الشبكة دائمًا `100px` (أصغر القيم الخمس) وحجم أعمدة الشبكة دائمًا `500px` (أكبر القيم الخمس). لكن حين نقدّم قيمة ديناميكية كأحد هذه الوسائط، نطلق الإمكانات الحقيقية لهاتين الدالتين، خصوصًا في سياق Grid:

```css
.grid-container {
  grid-template-rows: repeat(2, min(200px, 50%));
  grid-template-columns: repeat(5, max(120px, 15%));
}
```

في هذه الحالة، سيُحسب حجم صف الشبكة من القيمتين `200px` و`50%` من ارتفاع حاوية الشبكة. وسيقارن المتصفح في الوقت الفعلي بين هاتين القيمتين ويطبّق الأصغر منهما على حجم صف شبكتنا. وبالأساس، فما يقوله هذا للشبكة هو أن حجم المسار ينبغي أن يكون 50% من المساحة الرأسية الكلية للشبكة (لأننا نعرّف حجم صف)، *ما لم* يتجاوز ذلك الرقم `200px`. أي أنك في الواقع تحدد ارتفاعًا أقصى (max-height) للمسار.

وعلى العكس، سيُحسب حجم عمود الشبكة بناءً على الأكبر من القيمتين `120px` و`15%` من عرض حاوية الشبكة. وبذلك نحدد فعليًا عرضًا *أدنى* لعمود شبكتنا عند `120px`. اطّلع على المثال هنا، وجرّب النقر والسحب لتغيير أبعاد الشبكة لترى كيف تستجيب عناصرها:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="PoJwwLq" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/PoJwwLq">
  min and max | CSS Grid</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

### الأحجام الدنيا والعليا الديناميكية {#dynamic-minimum-and-maximum-sizes}

#### minmax() {#minmax}

`minmax()` دالة CSS تُستخدم مع Grid تحديدًا. ولا يمكن استخدامها إلا مع خصائص CSS التالية:

- `grid-template-columns`
- `grid-template-rows`
- `grid-auto-columns`
- `grid-auto-rows`

وهي دالة بسيطة نسبيًا تأخذ وسيطين فقط:

1. أصغر حجم يمكن أن يكون عليه مسار الشبكة
1. أكبر حجم يمكن أن يكون عليه مسار الشبكة

وعلى خلاف `min()` و`max()`، *قد* يكون منطقيًا استخدام قيم ثابتة للوسيطين معًا. وهذا مثال على الشبكة التي نستخدمها مكتوبةً بـ`minmax()` وبعض القيم الثابتة:

```css
.grid-container {
  grid-template-rows: repeat(2, 1fr);
  grid-template-columns: repeat(5, minmax(150px, 200px));
}
```

بعد ضبط `grid-template-columns` بقيم `minmax()`، سينمو عرض كل عنصر شبكة وينكمش مع حاوية الشبكة حين يتغير حجمها أفقيًا. لكن مع انكماش الشبكة ستتوقف مسارات الأعمدة عن الانكماش عند `150px`، ومع نمو الشبكة ستتوقف عن النمو عند `200px`. يا لها من مرونة! جرّب ذلك بنفسك أدناه:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="poWvvmr" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/poWvvmr">
  minmax | CSS Grid</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

#### clamp() {#clamp}

على خلاف `minmax()`، الدالة `clamp()` دالة CSS يمكن استخدامها في أي مكان، وليس داخل حاوية الشبكة فحسب. وكما في `min()` و`max()`، تعلّمنا عنها في درس سابق، لكن لنراجعها سريعًا. الصيغة كالتالي:

`clamp(minimum-size, ideal-size, maximum-size)`

وما تفعله هذه الدالة هو أنها تتيح لعنصرنا تغيير حجمه بنفسه إلى أن يبلغ إحدى قيمتَي العتبة الدنيا أو العليا.

ولأن غرض `clamp()` هو إنشاء مسار بحجم مرن مع قيود، فنريد استخدام قيمة ديناميكية لوسيط "الحجم المثالي"، و*عادةً* حجم ثابت للحجمين الأدنى والأقصى، مع أن استخدام قيمة ديناميكية هنا ممكن أيضًا.

وهذا مثال لا يتعلق بالشبكة. وسنعود إلى شبكتنا بعد قليل:

```css
.non-grid-example {
  width: clamp(500px, 80%, 1000px);
}
```

سيُعرض هذا العنصر، الذي يمكننا أن نتخيّله `div` عاديًا، بعرض يساوي 80% من عرض أصله، ما لم يكن ذلك الرقم أقل من `500px` أو أعلى من `1000px`، وفي هذه الحالة سيستخدم هذين الرقمين عرضًا له.

حسنًا، لنعد الآن إلى شبكتنا:

```css
.grid-container {
  grid-template-columns: repeat(5, clamp(150px, 20%, 200px));
}
```

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="dyVPPEL" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/dyVPPEL">
  clamp | CSS Grid</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

لاحظ كيف تبقى المسارات عند `20%` من عرض الحاوية إلى أن تبلغ العتبتين الدنيا أو العليا؟

إن استخدام `clamp()` و`minmax()` طريقتان رائعتان لجعل الشبكات أكثر استجابةً مع ضمان ألّا نصل إلى نقاط حرجة تجعل موقعنا يبدو سيئًا. وهذا ضروري عند استخدام الصور والعناصر التي قد تميل إلى الفيضان أو العرض بطرق غير مرغوبة عند دفعها إلى أحجام متطرفة.

### auto-fit وauto-fill {#auto-fit-and-auto-fill}

هاتان القيمتان في الحقيقة جزء من مواصفة الدالة `repeat()`، لكننا أرجأناهما إلى نهاية الدرس لأن فائدتهما لا تتضح إلا بعد أن تفهم الدالة `minmax()`. وهذه هي حالة الاستخدام: تريد أن تعطي شبكتك عددًا من الأعمدة مرنًا بحسب حجم الشبكة. فمثلًا، إذا كان عرض شبكتنا `200px` فقط فقد لا نريد سوى عمود واحد. وإذا كان `400px` فقد نريد عمودين، وهكذا. ولحسن الحظ، `auto-fit` و`auto-fill` هنا لإنقاذ الموقف!

بحسب [مواصفة W3 عن auto-fill وauto-fit](https://www.w3.org/TR/css-grid-1/#auto-repeat) (بالإنجليزية)، ستعيد كلتا القيمتين "أكبر عدد صحيح موجب ممكن" دون أن تفيض عناصر الشبكة عن حاويتها. وهذا مثال:

```css
.example {
  display: grid;
  width: 1000px;
  grid-template-columns: repeat(auto-fit, 200px);
}
```

في هذه الشبكة، لدينا عرض ثابت قدره `1000px` ونطلب منها ملء أعمدتنا بمسارات عرض كلٍّ منها `200px`. وما دام هناك خمسة عناصر شبكة على الأقل، فستنتج عن ذلك تخطيط من 5 أعمدة مهما حدث. وفي هذه الحالة ستفعل `auto-fill` الشيء نفسه. وسنتناول الفرق بينهما قريبًا.

يظهر السحر الحقيقي لـ`auto-fit` و`auto-fill` حين ندخل `minmax()` في المعادلة. فبـ`minmax()` يمكننا أن نخبر شبكتنا بأننا نريد أكبر عدد ممكن من الأعمدة، مستخدمين قيود دالة `minmax()` لتحديد حجم كل عمود، دون أن يفيض عن شبكتنا. انظر كم تبدو شبكتنا رائعة حين نغيّر حجمها الآن!

```css
.grid-container {
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
}
```

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="abLzzgR" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/abLzzgR">
  autofit 1 | CSS Grid</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

لاحظ كيف تعرف الأعمدة تلقائيًا عند تغيير الحجم عددَ ما يتسع منها عرضًا. وإن لم تجد *هذا* رائعًا فعليك أن تفحص نبضك!

إذن ما الذي يجري تحديدًا هنا مع `repeat(auto-fit, minmax(150px, 1fr));`؟ تذكّر أن `auto-fit` ستعيد **أكبر عدد صحيح موجب** دون أن تفيض الشبكة. فأولًا، يجب أن يعرف المتصفح عرض صندوق محتوى الشبكة (أي بتجاهل الهوامش والحدود والحشو).

ولغرض هذا المثال، لنتخيّل أن صندوق محتوى شبكتنا عرضه حاليًا `500px`. ثانيًا، يحتاج المتصفح إلى معرفة عدد مسارات أعمدة الشبكة التي يمكن أن تتسع في هذا العرض. وللقيام بذلك يستخدم القيمة الدنيا في دالة `minmax()` لدينا، لأنها ستعطي أكبر عدد من العناصر، وهي `150px`. فإذا كانت نافذتنا بعرض `500px` فهذا يعني أن شبكتنا ستعرض 3 أعمدة. لكن انتظر، هناك المزيد! فبعد أن يحدد المتصفح عدد الأعمدة التي يمكننا إدخالها، يعيد تحجيم أعمدتنا إلى القيمة العليا التي تسمح بها دالة `minmax()`. وفي هذه الحالة حجمنا الأقصى هو `1fr`، لذا ستُعطى الأعمدة الثلاثة جميعًا حصصًا متساوية من المساحة المتاحة. ومع تغيير حجم نافذتنا تجري هذه الحسابات في الوقت الفعلي، والنتيجة هي ما تراه في المثال أعلاه!

#### ماذا عن auto-fill؟ {#what-about-auto-fill}

في معظم الحالات ستعمل `auto-fill` تمامًا بالطريقة نفسها التي تعمل بها `auto-fit`. ولا يظهر الفرق إلا حين يكون عدد العناصر أقل مما يملأ صف الشبكة كاملًا مرة واحدة. فحين تتمدد الشبكة إلى حجم *يمكن* أن يتسع فيه عنصر شبكة آخر، لكن لا يتبقى أي عنصر، تُبقي `auto-fit` عناصر الشبكة عند حجمها الأقصى `max`. أما عند استخدام `auto-fill`، فستعود عناصر الشبكة فجأةً إلى حجمها الأدنى `min` بمجرد أن تصبح المساحة متاحة لإضافة عنصر شبكة آخر، حتى لو لم يكن هناك عنصر ليُعرض. وستواصل نمطها في النمو إلى `max` ثم العودة المفاجئة إلى `min` كلما تمددت الشبكة وتوفرت مساحة أكبر لمسارات شبكة جديدة.

ولرؤية ذلك عمليًا، انظر إلى المثالين التاليين، الأول بـ`auto-fit` والثاني بـ`auto-fill`، وانظر ما يحدث حين تغيّر حجم الشبكة أفقيًا:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="mdByJyJ" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/mdByJyJ">
  autofit 2 | CSS Grid</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="KKXwpwX" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/KKXwpwX">
  autofill | CSS Grid</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

وهذا كل شيء! تهانينا، فإن كنتَ قد وصلتَ إلى هنا فأنت في طريقك لتصبح سيد Grid!

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اقرأ الأقسام "CSS Grid Properties" و"Special Units, Values, & Functions" و"Subgrid" من [CSS-Tricks Grid Layout Guide](https://css-tricks.com/css-grid-layout-guide) (بالإنجليزية).
1. العب المستويات من 18 إلى 28 في [CSS Grid Garden](https://cssgridgarden.com/) (بالإنجليزية) لتتدرب على وضع العناصر.
1. أنجز التمارين في [مجلد `intermediate-html-css/advanced-grid` في مستودع تمارين CSS لدينا](https://github.com/TheOdinProject/css-exercises/tree/main/intermediate-html-css/advanced-grid) (بالإنجليزية) (لا تنسَ أن التعليمات في ملف README) بهذا الترتيب:
   - `01-responsive-holy-grail`
   - `02-holy-grail-mockup`

   ملاحظة: عند إنجاز هذه التمارين، استخدم كل التوثيق والمصادر التي تحتاج إليها لإنجازها. فلا يُقصد منك أن تكون قد حفظتَ أيًّا من هذه الأمور في هذه المرحلة. راجع التوثيق، واستخدم Google، وافعل ما يلزم (باستثناء الاطلاع على الحلول) لإنجازها.

</div>
