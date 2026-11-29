### مقدمة {#introduction}

في هذا الدرس سنفحص الأجزاء المختلفة للشبكة ونستكشف الخصائص الشائعة التي يمكن استخدامها لوضع عناصر الشبكة في مواضعها.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- وصف الفروق بين المسارات (tracks) والخطوط (lines) والخلايا (cells).
- وضع العناصر بتحديد خطوط بدايتها ونهايتها.
- استخدام الصيغة المختصرة.

### مراجعة المسارات {#reviewing-tracks}

قبل أن نغوص مباشرةً في التموضع، لنضع بعض المصطلحات لنفهم الأجزاء المختلفة للشبكة فهمًا أفضل. لقد تعلّمتَ في الدرس السابق أنك حين تعرّف شبكة باستخدام `grid-template`، فإنك تعرّف *المسارات* التي ستكون في الشبكة. ويمكنك اعتبار مسار الشبكة أي صف أو عمود مفرد في الشبكة.

وكمثال، إذا أردنا إنشاء شبكة 3x3 بصفوف عرضها 100 بكسل وأعمدة عرضها 100 بكسل، فنحن بحاجة إلى تعريف 3 مسارات أفقية بارتفاع 100 بكسل و3 مسارات عمودية بعرض 100 بكسل:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="poWvJXQ" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/poWvJXQ">
  3x3 Layout | CSS Grid</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

ستلاحظ أن سطرين من CSS قد عُلِّق عليهما (commented out) في هذا CodePen. أزل التعليق عن الخاصية في محدِّد الفئة `.first-row` لترى مسار الشبكة بين خطي الشبكة الأول والثاني للصفوف.

ثم أزل التعليق عن الخاصية في محدِّد الفئة `.last-column` لترى مسار الشبكة بين خطي الشبكة الثالث والرابع للأعمدة.

### الخطوط {#lines}

كلما أنشأنا مسارات شبكة، تُنشأ خطوط الشبكة *ضمنيًا*. وهذا مهم. فخطوط الشبكة لا تُنشأ إلا بعد أن تُعرَّف مسارات شبكتنا. ولا يمكننا إنشاء خطوط الشبكة صراحةً.

لكل مسار خط بداية وخط نهاية. وتُرقَّم الخطوط من اليسار إلى اليمين ومن الأعلى إلى الأسفل بدءًا من 1. فشبكتنا 3x3 أعلاه فيها خطوط عمودية للأعمدة تتراوح من 1 إلى 4 وخطوط أفقية للصفوف تتراوح من 1 إلى 4.

وخطوط الشبكة هي ما نستخدمه لوضع عناصر الشبكة. وسنصل إلى ذلك بعد قليل، لكن لنلقِ أولًا نظرة أعمق على خطوط الشبكة باستخدام أدوات المطوّر لدينا.

إذا فتحتَ أدوات المطوّر في Chrome، فيمكنك الانتقال إلى لوحة Layout والعثور على إعدادات عرض تراكب الشبكة (Grid overlay). تأكد من تفعيل *show line numbers*. وحدد العنصر الصحيح من تراكبات الشبكة (مثلًا قد يكون `div.container` إذا كنتَ تفحص CodePen لدينا). ينبغي أن ترى الآن تراكبًا لخطوط الشبكة.

لاحظ أن أدوات المطوّر تعرض أيضًا خطوطًا سالبة في الجهة المقابلة للخطوط الموجبة. لا يلزمك أن تقلق بشأن الخطوط السالبة الآن، لكن اعلم أن هذا يمنحك خيارًا آخر لاستخدامه عند وضع عناصر الشبكة.

### الخلايا {#cells}

تسمى المساحة المشتركة في الشبكة بين مسار صف واحد ومسار عمود واحد *خلية* شبكة. ويمكنك اعتبار خلية الشبكة كخلية في جدول بيانات: مساحة محددة بإحداثي *صف، عمود*.

افتراضيًا، سيشغل كل عنصر ابن لحاوية الشبكة خلية واحدة. وفي المثال أعلاه، لدينا 9 خلايا في شبكتنا (3 صفوف × 3 أعمدة)، في كل منها عنصر ابن واحد موضوع تلقائيًا. والعنصر الموسوم بالحرف "A" يشغل خلية تقع في مسار الصف 1 (بين خطي الشبكة 1 و2 للصفوف) ومسار العمود 1 (بين خطي الشبكة 1 و2 للأعمدة). أما العنصر الموسوم بالحرف "H" فهو في خلية عند مسار الصف 3 (بين خطي الشبكة 3 و4 للصفوف) ومسار العمود 2 (بين خطي الشبكة 2 و3 للأعمدة).

لكن ماذا يحدث لو أردنا تغيير ترتيب عناصر شبكتنا؟ أو لو أردنا أن تشغل العناصر أكثر من خلية واحدة؟

### التموضع {#positioning}

لنكوّن إحساسًا بكيفية وضع العناصر، سننشئ مخططًا أرضيًا تجريبيًا لشقة. لنبدأ بالمساحة الكلية لشقتنا (حاوية الشبكة) مقسَّمة إلى شبكة 5x5. ولجعل هذا المثال أوضح قليلًا، سنستخدم لون خلفية لتمييز مساحة حاويتنا. لاحظ أننا نستخدم هنا أيضًا `display: inline-grid` حتى لا تتمدد حاويتنا لتشغل المساحة كما يفعل صندوق على مستوى الكتلة (block-level). وهذا سيساعدنا فحسب على تخيّل المساحة.

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="rNGaOxB" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/rNGaOxB">
  Positioning 1 | CSS Grid</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

على وضعها هذا هي وحدة حزينة إلى حد ما. ولجعلها أقل شبهًا بصندوق فارغ وأكثر شبهًا ببيت، سنضيف بعض العناصر إلى حاوية الشبكة تمثل الغرف المختلفة.

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="poWvjgY" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/poWvjgY">
  Positioning 2 | CSS Grid</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

تمثل معظم غرفنا خلية شبكة واحدة. لكننا منحنا أنفسنا غرفة معيشة كبيرة. (رائع!) وقد وضعنا هذا العنصر باستخدام `grid-column-start` و`grid-column-end`. وتمثل قيم خصائصهما خطوط شبكة الأعمدة التي نريده أن يبدأ عندها وينتهي.

وستلاحظ أيضًا أننا علّقنا على قيم الخصائص الخاصة بتموضع صفوف هذا العنصر. أزل التعليق عن الخاصيتين `grid-row-start` و`grid-row-end` لترى كيف يمكن لغرفة المعيشة أن تصبح أكبر بشغلها مسار الشبكة بين خطي الشبكة الأول والثالث للصفوف.

تتيح لنا هذه الخصائص استخدام خطوط شبكتنا الحالية لإخبار العناصر بعدد الصفوف والأعمدة التي ينبغي أن يمتد عبرها كل عنصر. خذ دقيقة للعب بقيم الخصائص هنا. وإذا كانت أرقام الخطوط مربكة، فافحص الحاوية باستخدام أدوات المطوّر لإظهار تراكب الشبكة.

بعد ذلك نحتاج إلى استخدام مساحتنا بكفاءة أكبر. سنجعل بقية غرفنا تمتد عبر عدة خلايا شبكة ونملأ بقية شقتنا.

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="jOGEbrX" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/jOGEbrX">
  Positioning 3 | CSS Grid</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

لدينا الآن المخططات الهندسية لشقتنا كاملة. فإذا ألقيتَ نظرة على المحدِّد `#kitchen` فسترى أننا استخدمنا الخصائص المختصرة هنا. فالخاصية `grid-column` هي ببساطة تركيب من `grid-column-start` و`grid-column-end` مع شرطة مائلة بين القيمتين. والخاصية `grid-row` هي النسخة المختصرة لضبط تموضع صفوف عنصر ما.

ومن مشكلات مخططنا الأرضي أن الحمام والمطبخ في طرفين متقابلين من الشقة. وسنوفر المال في السباكة بوضع هاتين الغرفتين ظهرًا لظهر. خذ دقيقة الآن وانظر إن كنتَ تستطيع تغيير مواضع البداية والنهاية للحمام وغرفة النوم والخزانة بحيث يكون الحمام بجوار المطبخ مباشرةً. ويمكنك استخدام الخصائص الطويلة أو المختصرة هنا.

### grid-area {#grid-area}

أصبحتَ تعرف الآن كيف تضع عناصر شبكتك باستخدام خطوط الصفوف والأعمدة. لكن هناك طرائق أخرى لوضع العناصر، وهنا قد تصبح الأمور مربكة قليلًا.

هناك صيغة مختصرة أقصر من ذلك لوضع عناصر الشبكة بخطوط البداية والنهاية. إذ يمكنك الجمع بين `grid-row-start` / `grid-column-start` / `grid-row-end` / `grid-column-end` في سطر واحد باستخدام `grid-area`.

ويمكن كتابة غرفة المعيشة لدينا أعلاه هكذا:

```css
/* styles.css */

#living-room {
  grid-area: 1 / 1 / 3 / 6;
}
```

لكن `grid-area` يمكن أن تشير أيضًا إلى بضعة أشياء مختلفة.

فبدلًا من استخدام خطوط الشبكة لوضع جميع العناصر في شبكة، يمكننا إنشاء تخطيط مرئي للشبكة بالكلمات. وللقيام بذلك نعطي كل عنصر في الشبكة اسمًا باستخدام `grid-area`.

وهكذا يمكن كتابة غرفة المعيشة لدينا بهذه الطريقة ببساطة:

```css
/* styles.css */

#living-room {
  grid-area: living-room;
}
```

يمكننا فعل ذلك لجميع عناصر شبكتنا وإعطاء كل غرفة قيمة `grid-area` بوصفها اسمًا. ثم يمكننا رسم الهيكل كله مع حاوية الشبكة باستخدام `grid-template-areas`.

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="dyVPYpv" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/dyVPYpv">
  grid-template-areas 1 | CSS Grid</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

رائع! ربما تريد فتح متصفح CodePen وجعله كبيرًا بما يكفي لقراءة تخطيط `grid-template-areas` سطرًا سطرًا بصورة حقيقية. لكن هذه الأداة تمنحنا طريقة مختلفة تمامًا لوضع العناصر.

بل يمكننا استخدام `.` للإشارة إلى الخلايا الفارغة. لنقل إن شقتنا قد تحصل على سخّان مياه وغسالة/مجفف. قد لا نكون متأكدين من التخطيط الدقيق لكن يمكننا تخيّل بعض المساحة بسهولة بإزالة مزيد من المساحة في الحمام والمطبخ:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="ZEXYbpg" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/ZEXYbpg">
  grid-template-areas 2 | CSS Grid</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

أصبحتَ تعرف الآن طريقتين مختلفتين جدًا لاستخدام `grid-area` على عنصر شبكة. وقد ترى حتى المصطلح "grid area" يشير إلى مجموعة من الخلايا. فمثلًا، جميع خلايا الشبكة لغرفة المعيشة معًا هي منطقة شبكة (grid area). وينبغي أن يساعدك تشبيه الشقة. إذ يمكن لعنصر شبكة أن يشغل عدة خلايا تشكّل منطقة من الشبكة تمامًا كغرفة ذات أربعة جدران في شقة.

### الخلاصة {#wrapping-up}

أثناء مرورك بالمهام ستصادف مزيدًا من المصطلحات مثل `span` و`auto` عند وضع عناصر الشبكة عبر المسارات. وهناك أيضًا خصائص لمحاذاة عناصر الشبكة وضبطها (justify and align) على غرار Flexbox. وأفضل طريقة لتعلّم كل هذه المصطلحات وكيفية وضع العناصر هي الممارسة الكثيرة!

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اقرأ [Line-based Placement with CSS Grid](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Grid_Layout/Line-based_Placement_with_CSS_Grid) (بالإنجليزية) من MDN.
1. العب المستويات من 1 إلى 17 في [CSS Grid Garden](https://cssgridgarden.com/) (بالإنجليزية) لتتدرب على وضع العناصر. لاحظ أن بقية المستويات تتجاوز نطاق هذا الدرس.
1. أنجز التمرين في [مجلد `intermediate-html-css/positioning-grid` في مستودع تمارين CSS لدينا](https://github.com/TheOdinProject/css-exercises/tree/main/intermediate-html-css/positioning-grid) (بالإنجليزية) (لا تنسَ أن التعليمات في ملف README):
   - `01-basic-holy-grail`

   ملاحظة: عند إنجاز هذا التمرين، استخدم كل التوثيق والمصادر التي تحتاج إليها لإنجازه. فلا يُقصد منك أن تكون قد حفظتَ أيًّا من هذه الأمور في هذه المرحلة. راجع التوثيق، واستخدم Google، وافعل ما يلزم (باستثناء الاطلاع على الحلول) لإنجازه.

</div>
