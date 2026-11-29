### مقدمة {#introduction}

لقد حظيتَ حتى الآن بقدر لا بأس به من التدريب على تحريك العناصر في الشاشة باستخدام أشياء مثل الهامش (margin) والحشو (padding) وflexbox. وقد اعتمدت هذه التقنيات كلها على «وضع التموضع» الافتراضي في CSS. وهذا الوضع الافتراضي بديهي، وستواصل استخدامه في كل احتياجات التخطيط تقريبًا. لكن هناك طرائق أخرى تحت تصرفك يمكن أن تكون مفيدة جدًا في بعض المواقف.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- ستتعلّم كيفية استخدام التموضع المطلق (absolute positioning).
- ستتعلّم كيفية استخدام التموضع الثابت (fixed positioning).
- ستتعلّم كيفية استخدام التموضع اللاصق (sticky positioning).
- ستعرف الفرق بين كل خاصية وكيفية الجمع بينها.

### التموضع الساكن والنسبي {#static-and-relative-positioning}

وضع التموضع الافتراضي الذي اعتدتَ عليه هو `position: static`. والفرق بين الساكن (static) والنسبي (relative) بسيط إلى حد ما. فالساكن هو الموضع الافتراضي لكل عنصر، ولا تؤثر الخصائص `top` و`right` و`bottom` و`left` في موضع العنصر. أما النسبي فهو تقريبًا مثل الساكن، لكن الخصائص `top` و`right...(etc.)` تزيح العنصر نسبةً إلى موضعه العادي في تدفق المستند.

### التموضع المطلق {#absolute-positioning}

تتيح لك `position: absolute` وضع شيء ما في نقطة محددة بالضبط من الشاشة دون إزعاج العناصر الأخرى المحيطة به. وبمزيد من التحديد، فإن استخدام التموضع المطلق على عنصر ما يزيل ذلك العنصر من تدفق المستند العادي مع تحديد موضعه نسبةً إلى عنصر سلف (ancestor). وبعبارة أخرى: العناصر التي تُزال من تدفق المستند العادي لا تؤثر في العناصر الأخرى ولا تتأثر بها. ويتيح لك التموضع المطلق وضع العناصر في أي مكان على الشاشة باستخدام الخصائص `top` و`right` و`bottom` و`left`. وهذه الخاصية مفيدة جدًا حين تريد وضع شيء ما في نقطة محددة بالضبط من الشاشة دون إزعاج أي عنصر آخر. ومن حالات الاستخدام الجيدة للتموضع المطلق:

- النوافذ المنبثقة (modals)
- صورة عليها تعليق توضيحي
- أيقونات فوق عناصر أخرى

في المثال التالي، نستخدم التموضع المطلق لعرض نص فوق صورة.

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="poWyWeJ" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

<span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/poWyWeJ">
Absolute Position | CSS Positioning</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

تنبيه: للتموضع المطلق حالات استخدام محددة جدًا، وإن أمكن فينبغي إعطاء الأولوية لاستخدام flexbox أو grid. ولا ينبغي استخدام التموضع المطلق لعمل تخطيطات صفحات كاملة.

### التموضع الثابت {#fixed-positioning}

العناصر الثابتة (fixed) تُزال أيضًا من تدفق المستند العادي ويُحدَّد موضعها نسبةً إلى `viewport` (إطار العرض). وأنت تستخدم أساسًا الخصائص `top` و`right` و`bottom` و`left` لتحديد موضعها، وستبقى في مكانها أثناء تمرير المستخدم. وهذا مفيد خصوصًا لأشياء مثل أشرطة التنقل وأزرار الدردشة العائمة.

### التموضع اللاصق {#sticky-positioning}

تتصرف العناصر اللاصقة (sticky) كالعناصر العادية إلى أن تمرّر الصفحة متجاوزًا إياها، ثم تبدأ بالتصرف كالعناصر الثابتة. وهي أيضًا لا تُزال من تدفق المستند العادي. قد يبدو الأمر محيّرًا، فاطّلع على [مثال التموضع اللاصق](https://codepen.io/theanam/pen/MPLBYy) هذا لعله يوضح لك الأمور. وهو مفيد لأشياء مثل عناوين الأقسام. هل تتذكر أنك كنت تستطيع أن ترى أي فئة تنظر إليها أثناء التمرير في متجر؟ هكذا يتم ذلك!

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. فيديو [Learn CSS Position](https://www.youtube.com/watch?v=jx5jmI0UlXU) (بالإنجليزية) من Web Dev Simplified سريع الإيقاع لكنه يقدم تمثيلًا بصريًا جيدًا لسلوكيات التموضع المختلفة. شاهده.
1. يغطي [توثيق MDN عن `position`](https://developer.mozilla.org/en-US/docs/Web/CSS/position) (بالإنجليزية) جميع التفاصيل المفاهيمية عن التموضع.
1. ينبغي أن تمنحك صفحة CSS Tricks [Absolute, Relative, Fixed Positioning](https://css-tricks.com/absolute-relative-fixed-positioining-how-do-they-differ/) (بالإنجليزية) نظرة مختلفة على الموضوع. اقرأها هي أيضًا.
1. وأخيرًا، تناقش مقالة Kevin Powell [الفرق بين التموضع الثابت واللاصق](https://www.kevinpowell.co/article/positition-fixed-vs-sticky/) (بالإنجليزية). وهي قراءة رائعة لفهم الفرق بصورة أفضل.

</div>
