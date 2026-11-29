### مقدمة {#introduction}

تتيح لنا عمليات التحقق (validations) وضع قيود أو قواعد محددة تحدد ما البيانات التي يمكن للمستخدمين إدخالها في حقل إدخال. وعندما يُدخل المستخدم بيانات تخالف القواعد، تظهر رسالة تقدّم تغذية راجعة عمّا كان خاطئًا في البيانات المدخلة وكيف يمكن إصلاحه.

عمليات التحقق عنصر حيوي في النماذج المصمَّمة جيدًا. فهي تساعد على حماية أنظمتنا الخلفية من استقبال بيانات غير صحيحة، وتساعد على جعل تجربة التفاعل مع نموذجنا بسيطة قدر الإمكان لمستخدمينا.

سيستكشف هذا الدرس بعض عمليات التحقق المدمجة التي يمكنك استخدامها مع نماذج HTML. كما سنتعمق في تنسيق عمليات التحقق باستخدام CSS.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- شرح ما هي عمليات التحقق من النماذج.
- معرفة كيفية استخدام بعض عمليات التحقق الأساسية المدمجة في HTML.
- معرفة كيفية بناء عمليات تحقق مخصصة.

### التحقق من الحقول المطلوبة {#required-validation}

سنريد في كثير من الأحيان التأكد من ملء حقول معينة قبل إرسال النموذج، مثل البريد الإلكتروني وكلمة المرور في نموذج تسجيل الدخول.

ولجعل حقل ما مطلوبًا، نضيف إليه السمة `required`:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="html,result" data-slug-hash="vYeZGzB" data-preview="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

<span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/vYeZGzB">
forms-required-validation</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

ولضمان تجربة مستخدم جيدة ولتلبية إرشادات إمكانية الوصول، ينبغي أن نشير دائمًا إلى الحقول المطلوبة. وغالبًا ما يتم ذلك بإضافة نجمة(\*) إلى تسمية الحقل المطلوب كما فعلنا في المثال. ويمكنك أيضًا إضافة رسالة توضح معنى النجمة(\*) للمستخدم.

### التحقق من طول النص {#text-length-validations}

سنريد أحيانًا أن يُدخل المستخدمون حدًا أدنى أو أقصى من النص في حقل ما. ومن الأمثلة الواقعية على استخدام عمليات التحقق هذه حد الـ 140 حرفًا القديم الذي كانت تضعه X (المعروفة سابقًا باسم Twitter) في حقل حالتها، أو وضع قيود حد أدنى وحد أقصى للطول على حقل اسم المستخدم.

#### التحقق من الحد الأدنى للطول {#minimum-length-validation}

لإضافة التحقق من الحد الأدنى للطول، نعطي عنصر التحكم في النموذج السمة `minlength` بقيمة عدد صحيح تمثل الحد الأدنى لعدد الأحرف التي نريد السماح بها في عنصر التحكم:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="html,result" data-slug-hash="WNZOwgp" data-preview="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/WNZOwgp">
  forms-min-length-validation</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

جرّب إدخال أقل من ثلاثة أحرف في منطقة النص والنقر على زر النشر (post) لترى التحقق قيد العمل.

<div class="lesson-note lesson-note--tip" markdown="1">

#### minlength لا تعني required {#minlength-doesnt-imply-required}

يمكنك تجربة ذلك بنفسك في المثال أعلاه بعدم إدخال أي شيء في حقل الإدخال وسيظل يُرسَل. وسبب ذلك، كما ورد في [توثيق MDN عن minlength](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/minlength) (بالإنجليزية)، أن "Constraint validation is only applied when the value is changed by the user."

</div>

#### التحقق من الحد الأقصى للطول {#maximum-length-validation}

لإضافة التحقق من الحد الأقصى للطول، نعطي عنصر التحكم في النموذج السمة `maxlength` بقيمة عدد صحيح تمثل الحد الأقصى لعدد الأحرف التي نريد السماح بها في عنصر التحكم:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="html,result" data-slug-hash="zYEzqJJ" data-preview="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/zYEzqJJ">
  forms-maximum-length-validations</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

مع التحقق من الحد الأقصى للطول، سيمنع المتصفح المستخدمين من إدخال أحرف أكثر من قيمة سمة الحد الأقصى للطول. جرّب ذلك بنفسك في المثال أعلاه.

#### الجمع بين عمليات التحقق {#combining-validations}

يتيح لنا HTML تطبيق أي عدد نشاء من عمليات التحقق على عنصر تحكم في النموذج. فمثلًا، يمكننا إعطاء `<textarea>` الخاص بمنشورنا عمليتي التحقق `minlength` و`maxlength` معًا:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="html,result" data-slug-hash="vYeZGVY" data-preview="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/vYeZGVY">
  forms-combining-validations</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

هذا يمنحنا نطاقًا أوسع بكثير للتحكم في ما يدخله المستخدمون.

### التحقق من نطاق الأرقام {#number-range-validations}

كما نحتاج كثيرًا إلى التحكم في طول عناصر التحكم النصية في النموذج، ستكون هناك مواقف كثيرة نريد فيها التحكم في نطاق القيم التي يمكن للمستخدمين إدخالها في عناصر التحكم الرقمية.

ويمكننا فعل ذلك بالسمتين `min` و`max`، اللتين تتيحان لنا ضبط الحدين الأدنى والأعلى للقيمة المدخلة في عنصر التحكم. ولا تعمل السمتان `min` و`max` إلا مع عناصر التحكم الرقمية مثل حقول إدخال الأرقام والتواريخ والوقت. ويمكنك الاطلاع على القائمة الكاملة للعناصر المدعومة في [توثيق MDN عن السمة `max`](https://developer.mozilla.org/en-US/docs/Web/HTML/Attributes/max#syntax) (بالإنجليزية).

ومن حالات الاستخدام الواقعية لعمليات التحقق هذه تحديد الكمية في نموذج طلب منتج أو اختيار عدد الركاب في نموذج حجز رحلة طيران.

#### التحقق من الحد الأدنى (Min) {#min-validation}

لإضافة التحقق من الحد الأدنى للقيمة، نعطي عنصر التحكم في النموذج السمة `min` بقيمة عدد صحيح تمثل أدنى رقم نريد أن يقبله عنصر التحكم:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="html,result" data-slug-hash="poWwyxd" data-preview="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/poWwyxd">
  forms-min-validation</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

جرّب إرسال النموذج بكمية 0 لترى التحقق قيد العمل.

#### التحقق من الحد الأقصى (Max) {#max-validation}

لإضافة التحقق من الحد الأقصى للقيمة، نعطي عنصر التحكم في النموذج السمة `max` بقيمة عدد صحيح تمثل أقصى رقم نريد أن يقبله عنصر التحكم:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="html,result" data-slug-hash="XWegdxB" data-preview="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/XWegdxB">
  forms-max-validation</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

جرّب إرسال النموذج بسبعة ركاب لترى التحقق قيد العمل.

### التحقق من النمط (Pattern) {#pattern-validations}

لضمان حصولنا على المعلومات الصحيحة من المستخدمين، سنريد في كثير من الأحيان التأكد من أن البيانات تطابق نمطًا معينًا. ومن التطبيقات الواقعية التحقق مما إذا كانت كلمة المرور أو رقم بطاقة الائتمان أو الرمز البريدي بالتنسيق الصحيح.

ولإضافة التحقق من النمط، نعطي عنصر التحكم في النموذج السمة `pattern` بقيمة [تعبير نمطي](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Regular_Expressions) (regex) (بالإنجليزية). وفي مثالنا نستخدم التحقق من النمط للتأكد من أن الرمز البريدي الأمريكي (zip code) بالتنسيق الصحيح (5 أرقام تليها شرطة اختيارية و4 أرقام إضافية):

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="html,result" data-slug-hash="YzrQqRK" data-preview="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/YzrQqRK">
  forms-pattern-basic-validation</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

<div class="lesson-note lesson-note--tip" markdown="1">

#### التعابير النمطية للتحقق من النمط {#regex-for-pattern-validation}

لا حاجة فعلًا إلى التعمق في التعابير النمطية (regex) لهذا الغرض. فبما أن التعابير النمطية قد تصبح معقدة جدًا، خصوصًا أن الصيغة الدقيقة قد تختلف حين تكتبها لسمات HTML أو لسلاسل JavaScript النصية أو لحروفيات (literals) التعابير النمطية في JavaScript وغيرها، فمن الأفضل عمليًا أن تبحث عن تعبير نمطي معتمد يلبي حاجتك بدلًا من محاولة بنائه بنفسك.

</div>

سيؤدي إدخال رمز بريدي غير صحيح وإرسال النموذج إلى عرض خطأ التحقق التالي في المتصفح "Please match the requested format". وهذا ليس مفيدًا جدًا لأنه لا يوضح كيف يمكن إصلاح المشكلة.

ومن الممارسات الجيدة استخدام السمة `placeholder` لإظهار مثال للمستخدمين على النمط المتوقع الذي يحتاجون إلى إدخاله:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="html,result" data-slug-hash="LYzLNXv" data-preview="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/LYzLNXv">
  forms-pattern-with-placeholder-validation</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

لا يمكن استخدام السمة pattern إلا في عناصر `<input>`. وبعض عناصر الإدخال تتحقق أصلًا من أن البيانات تطابق نمطًا معينًا. فمثلًا، سيتأكد حقل إدخال البريد الإلكتروني من إدخال بريد إلكتروني صالح، وسيتحقق عنصر إدخال url من أن عنوان URL يبدأ بـ http أو https:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="html,result" data-slug-hash="eYGRZbK" data-preview="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/eYGRZbK">
  forms-built-in-pattern-validations</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

### تنسيق عمليات التحقق {#styling-validations}

تتيح الأصناف الزائفة `:user-valid` و`:user-invalid` استهداف عناصر التحكم في النموذج التي اجتازت التحقق أو فشلت فيه، مع ضمان بقاء حقول الإدخال محايدة إلى أن يتفاعل المستخدم.

ولنرى ذلك قيد العمل، سنستخدم مثال البريد الإلكتروني والموقع الذي نظرنا فيه سابقًا:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="html,result" data-slug-hash="dyVRMwx" data-preview="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/dyVRMwx">
  forms-styling-validations</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

في البداية، تحتفظ حقول البريد الإلكتروني وURL لدينا بتنسيق المتصفح الافتراضي، مما يمثل حالة محايدة لأن المستخدم لم يتفاعل معها بعد. ونبدأ باستهداف حقول الإدخال الصالحة، فنضبط حدًّا أخضر لحقل الإدخال المعني.

وبمجرد أن يدخل المستخدم قيمة غير صالحة وينقر خارج حقل الإدخال أو ينتقل عنه بمفتاح Tab (وهو ما يُعد تفاعلًا مكتملًا من المستخدم)، يتحول الحد إلى الأحمر. ومن ذلك الحين فصاعدًا، سيتبدل الحد تلقائيًا بين الأخضر والأحمر بحسب صلاحية محتوياته. جرّب ذلك بإدخال بريد إلكتروني أو URL بتنسيق غير صحيح، ثم انقر بعيدًا لتفعيل التحقق، ثم عدّل القيمة بين تنسيق صحيح وتنسيق غير صحيح.

### الخلاصة {#conclusion}

ستذهب بك عمليات التحقق المدمجة بعيدًا في ضمان إدخال المستخدمين البيانات الصحيحة. فهي سريعة وسهلة الإضافة. لكن لها حدودها.

ستحتاج أحيانًا إلى تضمين عمليات تحقق لا تستطيع عمليات التحقق المدمجة إجراءها. فمثلًا، التحقق من أن حقل إدخال كلمة المرور وحقل تأكيد كلمة المرور لهما القيمة نفسها، أو التحقق من أن اسم مستخدم لم يُؤخذ بالفعل. كما أننا محدودون في ما يمكننا فعله لتنسيق رسائل التحقق والمحتوى الذي بداخلها.

في هذه الحالة سيتعين علينا أن نبدع ونصنع عمليات تحقق مخصصة باستخدام JavaScript وCSS. وسنتعمق في كيفية تحقيق التحقق عبر JavaScript في درس قادم.

ومن الجدير بالذكر أيضًا أن عمليات التحقق من جهة العميل (client-side) ليست حلًا سحريًا لضمان إدخال المستخدمين البيانات الصحيحة. ولضمان سلامة أي بيانات مستخدمين تصل إلى أنظمتنا، ينبغي أن تكون لدينا أيضًا عمليات تحقق من جهة الخادم (server-side). وسنتناول هذا الجانب من عمليات التحقق لاحقًا في المنهج.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اقرأ وتابع مع [دليل التحقق من النماذج من جهة العميل لدى MDN](https://developer.mozilla.org/en-US/docs/Learn/Forms/Form_validation) (بالإنجليزية). تخطَّ القسم الخاص بـ "Validating forms using JavaScript". فسيُغطى في درس قادم.
1. اطّلع على [الدليل الكامل لنماذج HTML والتحقق بالقيود (Complete Guide to HTML Forms and Constraint Validation Guide)](https://www.sitepoint.com/html-forms-constraint-validation-complete-guide/) (بالإنجليزية) من SitePoint. ويمكنك تخطي قسمي "JavaScript and the Constraint Validation API" و"Creating a Custom Form Validator".
1. تصفّح سلسلة التغريدات هذه على X عن [ما ينبغي فعله وما لا ينبغي فعله في تجربة مستخدم التحقق من النماذج](https://threadreaderapp.com/thread/1400388896136040454.html) (بالإنجليزية).

</div>
