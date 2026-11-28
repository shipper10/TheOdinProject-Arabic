### مقدمة {#introduction}

اكتشفنا في الدرس السابق أن لأنواع العرض المختلفة نماذج صناديق فريدة، وأننا نستطيع تعديل حساب الصندوق بتغيير الخاصية `box-sizing`. وفي CSS نوعان من الصناديق: الصناديق `block` و`inline`، وهي تحدد سلوك العناصر وتفاعلها. وتتحكم الخاصية `display` في كيفية ظهور عناصر HTML على صفحة الويب. وسنستكشف خياراتها المتنوعة أكثر في هذا الدرس.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- ستتعلّم عن "التدفق العادي" (Normal flow).
- ستتعلّم الفرق بين العناصر `block` و`inline`.
- ستتعلّم أي العناصر تكون افتراضيًا `block` وأيها تكون افتراضيًا `inline`.
- ستتعلّم ما هما عنصرا div وspan.

### Block مقابل inline {#block-vs-inline}

معظم العناصر التي تعلّمتَ عنها حتى الآن هي عناصر block.  أي أن نمطها الافتراضي هو `display: block`. وافتراضيًا، تظهر عناصر block في الصفحة مكدّسة بعضها فوق بعض، وكل عنصر جديد يبدأ في سطر جديد.

أما العناصر inline فلا تبدأ في سطر جديد. بل تظهر في السطر نفسه مع أي عناصر توضع بجانبها. ومن الأمثلة الواضحة على عنصر inline الرابط، أو وسم `<a>`. فإذا وضعتَ أحد هذه في منتصف فقرة نصية، فإن [الرابط سيتصرف كأنه جزء من الفقرة](https://www.youtube.com/watch?v=dQw4w9WgXcQ). وإضافة إلى ذلك، يتصرف الحشو (padding) والهامش (margin) بصورة مختلفة على عناصر inline. وبوجه عام، لا تريد أن تحاول وضع حشو أو هامش إضافي على عناصر inline.

#### الحل الوسط inline-block {#the-middle-ground-inline-block}

تتصرف عناصر inline-block مثل عناصر inline، لكن بحشو وهامش على نمط block. والخاصية `display: inline-block` أداة مفيدة أن تعرفها، لكن عمليًا ستنتهي على الأرجح بأن تلجأ إلى flexbox أكثر إن كنت تحاول محاذاة مجموعة من الصناديق. وسنتناول Flexbox بتعمّق في الدرس التالي.

### العنصران div وspan {#divs-and-spans}

عند بناء صفحة ويب، ليس لكل قطعة من المحتوى وسم دلالي محدد. وأحيانًا تحتاج فقط إلى حاوية يمكنك تنسيقها أو تموضعها! وهنا يأتي دور `div` و`span`.

العنصر `div` حاوية عامة على مستوى block. وهو يتصرف كقسم مستطيل يمتد افتراضيًا على كامل عرض أبيه ويبدأ في سطر جديد. وعادةً ستستخدم `div` لتجميع العناصر المترابطة داخل مكوّنات الصفحة، مثل تجميع البطاقات أو الأقسام أو الأشرطة الجانبية أو أشرطة التنقل.

في هذه الحالة، حين تحيط المحتوى بـ `div` وتعطيه `class` أو `id`، فإنك تنشئ نقطة ارتكاز مريحة لتخطيط CSS وتنسيقها!

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="html,result" data-slug-hash="KKXXbwR" data-preview="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/KKXXbwR">
  block-inline-lesson-div-example</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

العنصر `span` حاوية عامة inline. وهو يقع داخل سطر من النص ولا يشغل من المساحة إلا بقدر محتواه. وعلى خلاف `div`، فإنه لا يبدأ في سطر جديد. وتستخدم `span` حين تريد تنسيق جزء من جملة فقط أو استهدافه. فمثلًا، حين تريد إبراز كلمة واحدة أو إرفاق تلميح (tooltip) بعبارة، يمكنك إحاطتها بـ `span` ثم إضافة `class` أو `id` لتتمكن CSS من إيجادها والتعامل معها.

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="html,result" data-slug-hash="abLLPor" data-preview="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/abLLPor">
  block-inline-lesson-span-example</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

لا يضيف `div` ولا `span` معنى إلى المحتوى كما تفعل الوسوم الدلالية، فهما موجودان ليمنحاك «لبنات بناء» مرنة. والفرق الرئيس هو كيف يتصرفان في التخطيط: فـ `div` يشارك في التدفق كعنصر على مستوى block، بينما يتصرف `span` كعنصر inline. وبمجرد أن تفهم ذلك، يصبح الاختيار بينهما بسيطًا! يمكنك استخدام `div` حين تجمّع كتلًا أكبر من المحتوى وتحدد موضعها، و`span` حين تنسّق أو تبرمج قطعًا صغيرة داخل سطر.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. مفهوم "التدفق العادي" (Normal flow) مُضمَّن في مصادر نموذج الصندوق، لكنه غير موضّح بدقة شديدة. اقرأ ["Normal Flow" من MDN](https://developer.mozilla.org/en-US/docs/Learn/CSS/CSS_layout/Normal_Flow) (بالإنجليزية) لتتأكد من فهمك لكيفية تخطيط العناصر لنفسها افتراضيًا.
1. تحتوي صفحة W3 schools ["HTML Block and Inline Elements"](https://www.w3schools.com/html/html_blocks.asp) (بالإنجليزية) على وصف وقائمة بجميع عناصر block وinline الافتراضية.
1. يحتوي الدرس من Digital Ocean ["Inline vs Inline-block Display in CSS"](https://www.digitalocean.com/community/tutorials/css-display-inline-vs-inline-block) (بالإنجليزية) على مثالين رائعين يوضحان الفرق بين `inline` و`inline-block`.
1. أنجز التمارين في [مجلد `foundations/block-and-inline` في مستودع تمارين CSS](https://github.com/TheOdinProject/css-exercises/tree/main/foundations/block-and-inline) (تذكّر أن التعليمات في ملف README) بالترتيب:
   - `01-margin-and-padding-1`
   - `02-margin-and-padding-2`

   ملاحظة: يمكنك إيجاد حلول هذه التمارين في المجلد `solution` داخل كل تمرين.
1. هل تذكر صفحة الوصفات التي أنشأتها كتدريب في قسم أساسيات HTML؟ حسنًا، تبدو *بسيطة* جدًا، أليس كذلك؟ لنصلح ذلك بإضافة بعض CSS إليها!
   - كيفية تنسيقها فعليًا مفتوحة تمامًا، لكن ينبغي أن تستخدم طريقة CSS الخارجية (لهذا التدريب ومستقبلًا). وينبغي أن تحاول أيضًا استخدام عدة خصائص من المذكورة في الدرس السابق (اللون ولون الخلفية وخصائص الخطوط وغيرها). خذ بعض الوقت لتجرّب الخصائص المختلفة لتكوّن إحساسًا بما تفعله. وفي الوقت الحالي، لا تقلق إطلاقًا بشأن جعلها تبدو *جيدة*. فهذا مجرد تدريب للتعوّد على كتابة CSS، وليس لصنع شيء تتباهى به في سيرتك الذاتية.
   - لم نتناول بعد كيفية استخدام خط مخصص للخاصية `font-family`، ولذلك ألقِ نظرة في الوقت الحالي على [CSS Fonts](https://www.w3schools.com/Css/css_font.asp) (بالإنجليزية) للحصول على قائمة بعائلات الخطوط العامة التي يمكن استخدامها، وعلى [CSS Web Safe Fonts](https://www.w3schools.com/cssref/css_websafe_fonts.asp) (بالإنجليزية) للحصول على قائمة بالخطوط الآمنة للويب. ويعني الآمنة للويب أنها خطوط مثبّتة على كل حاسوب أو جهاز تقريبًا (لكن احرص مع ذلك على تضمين عائلة خطوط عامة احتياطية).

</div>
