### مقدمة {#introduction}

النماذج (forms) من أهم أجزاء موقعك. فهي بوابة المستخدم إلى الواجهة الخلفية (backend) لديك: يقدّم المستخدم البيانات في نموذج، وتقوم أنت بشيء ما بها.

عليك تحديد الأنواع الصحيحة من حقول الإدخال لكل عنصر بيانات ممكن، لأن هناك غالبًا عدة طرائق لجمع قطعة من البيانات، لكن طريقة واحدة فقط هي الأسهل على المستخدم.

في هذا الدرس سنستكشف أساسيات نماذج HTML وبعض أنواع حقول الإدخال المختلفة المتاحة لك.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- إنشاء نماذج باستخدام HTML.
- امتلاك فكرة أساسية عن كيفية تنسيق النماذج.

### عنصر النموذج (form) {#the-form-element}

عنصر form هو عنصر حاوية مثل عنصر div الذي تعلّمناه سابقًا في المنهج. ويحتضن عنصر form جميع حقول الإدخال التي سيتفاعل معها المستخدم في النموذج.

يقبل عنصر form سمتين أساسيتين؛ الأولى هي السمة `action` التي تأخذ قيمة عنوان URL تخبر النموذج إلى أين ينبغي أن يرسل بياناته لمعالجتها.
وسنتعلّم لاحقًا في المنهج كيف نربط أنظمة الواجهة الخلفية بنماذج الواجهة الأمامية باستخدام هذه السمة. أما الآن فيكفي أن تعرف فيمَ تُستخدم السمة `action`.

والثانية هي السمة `method` التي تخبر المتصفح [أي طريقة طلب HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods) (بالإنجليزية) ينبغي أن يستخدمها لإرسال النموذج.
وطريقتا الطلب GET وPOST هما الأكثر استخدامًا لديك.

نستخدم GET عندما نريد استرجاع شيء من خادم. فمثلًا، تستخدم Google طلب GET عند البحث لأنها *تجلب* نتائج البحث.

ونستخدم POST عندما نريد تغيير شيء على الخادم، كأن ينشئ مستخدم حسابًا أو يُجري دفعة في موقع ما.

وتبدو الشيفرة الخاصة بإنشاء عنصر form هكذا:

```html
<form action="example.com/path" method="post">

</form>
```

### عناصر التحكم في النموذج {#form-controls}

لبدء جمع بيانات المستخدم، نحتاج إلى استخدام عناصر التحكم في النموذج (form controls). وهي جميع العناصر التي سيتفاعل معها المستخدمون في النموذج، مثل مربعات النص والقوائم المنسدلة ومربعات الاختيار والأزرار. وفي الأقسام القليلة التالية سنستكشف بعض عناصر التحكم التي ستستخدمها بأكثر الطرائق شيوعًا.

### عنصر الإدخال (input) {#the-input-element}

عنصر input هو الأكثر تنوعًا بين جميع عناصر التحكم في النموذج. فهو يقبل السمة `type` التي تخبر المتصفح بـ*نوع* البيانات التي ينبغي أن يتوقعها وكيف ينبغي أن يعرض عنصر الإدخال.

ويبدو إدخال النص هكذا:

```html
<form action="example.com/path" method="post">
  <input type="text">
</form>
```

تقبل حقول إدخال النص أي نص. فمثلًا، تستخدمها لجمع أشياء مثل الأسماء الأولى وأسماء العائلة للمستخدمين.

#### التسميات (Labels) {#labels}

لا فائدة كبيرة من حقل إدخال بمفرده، لأن المستخدم لن يعرف أي نوع من البيانات يُفترض أن يقدمها. وبدلًا من ذلك، يمكننا إعطاء حقول الإدخال لدينا تسمية (label) لإعلام المستخدمين بنوع البيانات المتوقع إدخالها.

لإنشاء تسمية نستخدم العنصر `<label>`. والنص الذي نريد عرضه في التسمية يوضع بين وسمي الفتح والإغلاق:

```html
<form action="example.com/path" method="post">
  <label for="first_name">First Name:</label>
  <input type="text" id="first_name">
</form>
```

تقبل التسميات السمة `for` التي تربطها بحقل إدخال معين. ويحتاج حقل الإدخال الذي نريد ربطه بتسمية إلى السمة `id` بالقيمة نفسها للسمة `for` الخاصة بالتسمية.

وعندما تكون التسمية مرتبطة بحقل إدخال ويُنقر عليها، فإنها ستنقل المؤشر إلى حقل الإدخال ذاك، جاهزًا لأن يدخل المستخدم بعض البيانات. وهذا يساعد على جعل نماذجنا أيسر وصولًا للمستخدمين الذين يعتمدون على التقنيات المساعدة.

#### السمة placeholder {#placeholder-attribute}

لإرشاد المستخدمين إلى ما ينبغي إدخاله في عناصر النموذج، يمكننا تضمين نص عنصر نائب (placeholder) في حقول الإدخال.

ويتم ذلك بإضافة السمة `placeholder` إلى حقل الإدخال. وتكون القيمة هي نص *العنصر النائب* الذي نريد عرضه في حقل الإدخال:

```html
<label for="first_name">First Name:</label>
<input type="text" id="first_name" placeholder="Bob...">
```

استخدم نص العنصر النائب لتوضيح كيفية إدخال النص وتنسيقه.

#### السمة name {#the-name-attribute}

نحتاج إلى استخدام التسميات حتى يفهم المستخدمون ما الذي ستمثله البيانات المدخلة في حقل الإدخال. وبالمثل، نحتاج أيضًا إلى إعلام الواجهة الخلفية، حيث نرسل بياناتنا، بما تمثله كل قطعة من البيانات.

ونفعل ذلك بإضافة السمة `name` إلى حقول الإدخال لدينا:

```html
<label for="first_name">First Name:</label>
<input type="text" id="first_name" name="first_name">
```

تعمل السمة `name` مرجعًا للبيانات المدخلة في عنصر تحكم في النموذج بعد إرساله. ويمكنك اعتبارها اسم متغير لحقل الإدخال. وينبغي أن يكون لحقل إدخال النموذج دائمًا السمة `name`؛ وإلا فسيُتجاهل عند إرسال النموذج.

ولفهم أفضل لكيف يبدو ذلك، يمكننا إرسال نموذج إلى [httpbin](http://httpbin.org/). ستُرجع هذه الخدمة استجابة تتيح لنا عرض البيانات التي أُرسلت. املأ النموذج أدناه وانقر على إرسال (submit):

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="html,result" data-slug-hash="dyVRMbq" data-preview="true" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/dyVRMbq">
  form-basics-name-attribute</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

المخرجات التي تهمنا من الاستجابة هي الكائن "form". وينبغي أن يبدو شيئًا كهذا:

```json
"form": {
    "age": "33",
    "first_name": "John",
    "last_name": "Doe"
  },
```

جرّب تغيير السمات `name` لبعض حقول الإدخال في النموذج وإزالة السمة بالكامل، ثم أرسل النموذج مرة أخرى لترى كيف تتغير بيانات النموذج في الاستجابة.

#### استخدام عناصر التحكم في النموذج خارج النماذج {#using-form-controls-outside-of-forms}

من الجدير بالذكر أنه يمكنك استخدام أي من عناصر التحكم في النموذج التي يوفرها HTML خارج العنصر `<form>`، حتى حين لا يكون لديك خادم خلفي ترسل إليه البيانات.

فمثلًا، قد ترغب في حقل إدخال يحصل على بعض البيانات من المستخدم ثم تعرضها في مكان آخر من الصفحة باستخدام JavaScript:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="result" data-slug-hash="PoJjNYr" data-preview="true" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/PoJjNYr">
  using-form-controls-outside-of-form</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

سنحتاج إلى معالجة البيانات من عناصر تحكم النموذج هذه في مشاريع لاحقة في المنهج.

#### السمة type {#the-type-attribute}

حقول إدخال `Email` هي حقول إدخال نصية متخصصة لعناوين البريد الإلكتروني فقط. وتختلف عن حقول إدخال النص في أنها ستعرض لوحة مفاتيح مختلفة تتضمن الرمز @ على الأجهزة المحمولة لتسهيل إدخال عناوين البريد الإلكتروني.

وتتحقق أيضًا من أن المستخدم قد أدخل عنوان بريد إلكتروني بتنسيق صحيح، لكن سيأتي المزيد عن التحقق لاحقًا.

ولإنشاء حقل إدخال بريد إلكتروني، نستخدم عنصر input مع السمة `type` بقيمة "email":

```html
<label for="user_email">Email Address:</label>
<input type="email" id="user_email" name="email" placeholder="you@example.com">
```

وحقول إدخال `Password` هي نوع آخر من حقول الإدخال النصية المتخصصة. وتختلف عن حقول إدخال النص العادية في أنها تخفي البيانات المدخلة بحرف آخر - عادةً نجمة (*) أو نقطة (•) - لمنع أي شخص من رؤية ما أُدخل.

ويمكن إنشاء حقل إدخال كلمة مرور باستخدام عنصر input بقيمة type هي "password":

```html
<label for="user_password">Password:</label>
<input type="password" id="user_password" name="password">
```

ولا يقبل حقل الإدخال `number` سوى القيم الرقمية ويتجاهل أي أحرف أخرى يحاول المستخدم إدخالها.

وننشئ حقل إدخال رقمي باستخدام عنصر input مع السمة `type` بقيمة "number":

```html
<label for="amount">Amount:</label>
<input type="number" id="amount" name="amount">
```

ولجمع التواريخ من المستخدم، يمكننا استخدام حقل إدخال `date`. وهذا الحقل فريد لأنه يوفر تجربة مستخدم أفضل لاختيار التواريخ بعرضه تقويمًا لانتقاء التاريخ.

ولإنشاء حقل إدخال تاريخ، نستخدم عنصر input مع السمة `type` بقيمة "date":

```html
<label for="dob">Date of Birth:</label>
<input type="date" id="dob" name="dob">
```

#### منطقة النص (Text area) {#text-area}

مع أن عنصر منطقة النص ليس عنصر إدخال من الناحية التقنية، فإنه يوفر مربع إدخال يقبل نصًا يمتد على عدة أسطر كتعليقات المستخدمين ومراجعاتهم. ويمكن أيضًا تغيير حجمه بالنقر والسحب من الزاوية السفلية اليمنى لتكبيره أو تصغيره.

لإنشاء منطقة نص نستخدم العنصر `<textarea>`:

```html
<textarea></textarea>
```

وعلى خلاف عناصر input، فإن لعناصر Textarea وسم إغلاق. وهذا يتيح لك تضمين بعض المحتوى الأولي الذي تريد أن تعرضه منطقة النص:

```html
<textarea>Some initial content</textarea>
```

تقبل عناصر منطقة النص بعض السمات الفريدة التي لا تقبلها عناصر التحكم الأخرى في النموذج. وهي السمتان `rows` و`cols`. وتتيحان لك التحكم في الارتفاع الأولي (rows) والعرض الأولي (cols) لمنطقة النص:

```html
<textarea rows="20" cols="60"></textarea>
```

### عناصر الاختيار {#selection-elements}

ستريد أحيانًا أن يختار المستخدمون قيمة من قائمة محددة مسبقًا. وهنا تفيد عناصر select.

#### القائمة المنسدلة (Select dropdown) {#select-dropdown}

يعرض عنصر select قائمة منسدلة يمكن للمستخدمين اختيار خيار منها. ومن حيث الصيغة، فإن عناصر select لها ترميز مشابه للقوائم غير المرتبة. فيحتضن عنصر select عناصر option، وهي الخيارات التي يمكن اختيارها.

ولإنشاء قائمة منسدلة نستخدم العنصر `<select>`. وأي خيارات نريد عرضها داخل عنصر select تُعرَّف باستخدام العناصر `<option>`:

```html
<select name="Car">
  <option value="mercedes">Mercedes</option>
  <option value="tesla">Tesla</option>
  <option value="volvo">Volvo</option>
  <option value="bmw">BMW</option>
  <option value="mini">Mini</option>
  <option value="ford">Ford</option>
</select>
```

ينبغي أن يكون لجميع عناصر option السمة `value` (وإلا فسيُستخدم المحتوى النصي داخلها). وستُرسل هذه القيمة إلى الخادم عند إرسال النموذج.

ويمكننا جعل أحد الخيارات هو العنصر المحدد افتراضيًا حين يعرض المتصفح النموذج لأول مرة بإعطاء أحد الخيارات السمة `selected`:

```html
<select name="Car">
  <option value="mercedes">Mercedes</option>
  <option value="tesla">Tesla</option>
  <option value="volvo" selected>Volvo</option>
  <option value="bmw">BMW</option>
  <option value="mini">Mini</option>
  <option value="ford">Ford</option>
</select>
```

ويمكننا أيضًا تقسيم قائمة الخيارات إلى مجموعات باستخدام العنصر `<optgroup>`. ويأخذ عنصر optgroup السمة `label` التي يستخدمها المتصفح تسميةً لكل مجموعة:

```html
<select name="fashion">
  <optgroup label="Clothing">
    <option value="t_shirt">T-Shirts</option>
    <option value="sweater">Sweaters</option>
    <option value="coats">Coats</option>
  </optgroup>
  <optgroup label="Foot Wear">
    <option value="sneakers">Sneakers</option>
    <option value="boots">Boots</option>
    <option value="sandals">Sandals</option>
  </optgroup>
</select>
```

#### أزرار الراديو (Radio buttons) {#radio-buttons}

القوائم المنسدلة رائعة لتوفير المساحة في الصفحة حين تكون لدينا قائمة خيارات طويلة نريد أن يختار المستخدمون منها. لكن حين تكون لدينا قائمة أصغر من 5 خيارات أو أقل، فكثيرًا ما تكون تجربة المستخدم أفضل بعرضها في الصفحة بدلًا من إخفائها خلف قائمة منسدلة.

في هذه الحالة، يمكننا استخدام أزرار الراديو. فهي تتيح لنا إنشاء عدة خيارات يستطيع المستخدم اختيار واحد منها. ولإنشاء أزرار الراديو نستخدم عنصر input الدائم التكيّف مرة أخرى مع السمة `type` بقيمة "radio":

```html
<h1>Ticket Type</h1>
<div>
  <input type="radio" id="child" name="ticket_type" value="child">
  <label for="child">Child</label>
</div>

<div>
  <input type="radio" id="adult" name="ticket_type" value="adult">
  <label for="adult">Adult</label>
</div>

<div>
  <input type="radio" id="senior" name="ticket_type" value="senior">
  <label for="senior">Senior</label>
</div>
```

عندما نختار أحد أزرار الراديو ثم نختار آخر، فإنه سيُلغي تحديد الأول. وتعرف أزرار الراديو أن عليها فعل ذلك لأن لها السمة `name` نفسها. وبهذه الطريقة يعرف المتصفح أن هذه العناصر جزء من مجموعة الخيارات نفسها.

ويمكننا ضبط زر الراديو المحدد افتراضيًا بإضافة السمة `checked` إليه:

```html
<h1>Ticket Type</h1>
<div>
  <input type="radio" id="child" name="ticket_type" value="child">
  <label for="child">Child</label>
</div>

<div>
  <input type="radio" id="adult" name="ticket_type" value="adult" checked>
  <label for="adult">Adult</label>
</div>

<div>
  <input type="radio" id="senior" name="ticket_type" value="senior">
  <label for="senior">Senior</label>
</div>
```

#### مربعات الاختيار (Checkboxes) {#checkboxes}

تشبه مربعات الاختيار أزرار الراديو في أنها تتيح للمستخدمين الاختيار من مجموعة خيارات محددة مسبقًا. لكن على خلاف أزرار الراديو، فإنها تتيح اختيار عدة خيارات في آن واحد.

ولإنشاء مربع اختيار نستخدم عنصر input مع السمة `type` بقيمة "checkbox":

```html
<h1>Pizza Toppings</h1>

<div>
  <input type="checkbox" id="sausage" name="topping" value="sausage">
  <label for="sausage">Sausage</label>
</div>

<div>
  <input type="checkbox" id="onions" name="topping" value="onions">
  <label for="onions">Onions</label>
</div>

<div>
  <input type="checkbox" id="pepperoni" name="topping" value="pepperoni">
  <label for="pepperoni">Pepperoni</label>
</div>

<div>
  <input type="checkbox" id="mushrooms" name="topping" value="mushrooms">
  <label for="mushrooms">Mushrooms</label>
</div>
```

ويمكننا أيضًا استخدام مربع اختيار واحد حين نريد أن يبدّل المستخدمون ما إذا كانوا يريدون شيئًا ما صحيحًا أو خاطئًا. كالاشتراك في نشرة إخبارية عند إنشاء حساب، على سبيل المثال:

```html
<div>
  <input type="checkbox" id="newsletter" name="news_letter">
  <label for="newsletter">Send me the news letter</label>
</div>
```

ويمكننا ضبط مربعات الاختيار لتكون محددة افتراضيًا عند تحميل الصفحة بإعطائها السمة `checked`:

```html
<div>
  <input type="checkbox" id="newsletter" name="news_letter" checked>
  <label for="newsletter">Send me the news letter</label>
</div>
```

### الأزرار (Buttons) {#buttons}

ينشئ عنصر button أزرارًا قابلة للنقر يستطيع المستخدم التفاعل معها لإرسال النماذج وتشغيل إجراءات أخرى.

ولإنشاء زر نستخدم العنصر `<button>`. والمحتوى أو النص الذي نريد عرضه داخل الزر يوضع داخل وسمي الفتح والإغلاق:

```html
<button>Click Me</button>
```

كما يقبل عنصر button السمة `type` التي تخبر المتصفح بأي نوع من الأزرار يتعامل. وهناك ثلاثة أنواع من الأزرار متاحة لنا.

#### أزرار الإرسال (Submit buttons) {#submit-buttons}

بعد أن ينتهي المستخدم من ملء نموذج، سيحتاج إلى طريقة لإرساله. وهناك زر متخصص لذلك؛ زر الإرسال. وعند النقر على زر إرسال، سيرسل النموذج الذي يحتويه. وللسمة `type` قيمة هي submit افتراضيًا، أي إذا لم تُحدَّد `type` أو كانت القيمة المقدَّمة غير صالحة.

ولإنشاء زر إرسال نستخدم عنصر button مع السمة `type` بقيمة "submit":

```html
<button type="submit">Submit</button>
```

#### أزرار إعادة الضبط (Reset buttons) {#reset-buttons}

يمسح زر إعادة الضبط جميع البيانات التي أدخلها المستخدم في النموذج ويعيد جميع حقول الإدخال في النموذج إلى ما كانت عليه في البداية.

ولإنشاء زر إعادة ضبط نستخدم عنصر button مع السمة `type` بقيمة "reset":

```html
<button type="reset">Reset</button>
```

#### الأزرار العامة (Generic buttons) {#generic-buttons}

النوع الثالث والأخير من الأزرار هو زر عام يمكن استخدامه لأي غرض. ويُستخدم عادةً مع JS لإنشاء واجهات مستخدم تفاعلية.

ولإنشاء زر عام نستخدم عنصر button مع السمة `type` بقيمة "button":

```html
<button type="button">Click to Toggle</button>
```

<div class="lesson-note lesson-note--tip" markdown=1>

#### القيم الافتراضية لنوع الزر داخل النماذج {#button-type-defaults-in-forms}

من المهم أن تتذكر أن زرًا داخل نموذج قيمة `type` له هي submit (وهي القيمة الافتراضية) سيحاول دائمًا إجراء طلب جديد وإرسال البيانات إلى الخادم. ومن ثَمّ، فبالنسبة إلى الأزرار المستخدمة داخل نموذج لأغراض مختلفة غير إرسال البيانات، ينبغي دائمًا تحديد السمة `type` لتجنب الآثار غير المرغوبة لإرسال نموذج.

</div>

### تنظيم عناصر النموذج {#organizing-form-elements}

إن استخدام حقول الإدخال الصحيحة للبيانات التي نريد أن يدخلها المستخدمون يقطع شوطًا طويلًا نحو جعل نماذجنا سهلة الاستخدام. لكن في النماذج الأكبر، قد يشعر المستخدمون بالإرهاق والإحباط بسهولة إذا كان هناك كثير من حقول الإدخال لملئها.

ولحسن الحظ، يوفر HTML عنصرين يسهّلان تنظيم النماذج في أقسام متميزة بصريًا ويسهل استيعابها.

#### عنصر fieldset {#fieldset-element}

عنصر fieldset هو عنصر حاوية يتيح لنا تجميع حقول إدخال النموذج ذات الصلة في وحدة منطقية واحدة.

ولإنشاء fieldset نستخدم العنصر `<fieldset>`. وأي حقول إدخال نموذج نريد تجميعها معًا توضع داخل وسمي فتح وإغلاق fieldset:

```html
<fieldset>
  <label for="first_name">First Name</label>
  <input type="text" id="first_name" name="first_name">

  <label for="last_name">Last Name</label>
  <input type="text" id="last_name" name="last_name">
</fieldset>
```

#### العنصر legend {#legend}

يُستخدم عنصر legend لإعطاء مجموعات الحقول (field sets) عنوانًا أو تسمية توضيحية ليرى المستخدم الغرض من مجموعة حقول الإدخال.

ولإنشاء legend نستخدم العنصر `<legend>` مع النص الذي نريد عرضه داخل وسمي الفتح والإغلاق. وينبغي أن يأتي legend دائمًا مباشرةً بعد وسم فتح fieldset:

```html
<fieldset>
  <legend>Contact Details</legend>

  <label for="name">Name:</label>
  <input type="text" id="name" name="name">

  <label for="phone_number">Phone Number:</label>
  <input type="tel" id="phone_number" name="phone_number">

  <label for="email">Email:</label>
  <input type="email" id="email" name="email">
</fieldset>

<fieldset>
  <legend>Delivery Details</legend>

  <label for="street_address">Street Address:</label>
  <input type="text" id="street_address" name="street_address">

  <label for="city">City:</label>
  <input type="text" id="city" name="city">

  <label for="zip_code">Zip Code:</label>
  <input type="text" id="zip_code" name="zip_code">
</fieldset>
```

ومن حالات الاستخدام الشائعة لهذين العنصرين استخدام fieldset لتجميع أزرار الراديو واستخدام legend لإبلاغ المستخدم بالغرض النهائي من كل خيار:

```html
<fieldset>
  <legend>What would you like to drink?</legend>

  <div>
    <input type="radio" name="drink" id="coffee" value="coffee">
    <label for="coffee">Coffee</label>
  </div>

  <div>
    <input type="radio" name="drink" id="tea" value="tea">
    <label for="tea">Tea</label>
  </div>

  <div>
    <input type="radio" name="drink" id="soda" value="soda">
    <label for="soda">Soda</label>
  </div>
</fieldset>
```

### ملاحظة عن تنسيق النماذج {#a-note-on-styling-forms}

سنقدّم مصادر تتعمق في تنسيق النماذج في قسم المهمة التالي. لكن قبل أن نصل إلى المهمة، ينبغي أن نتحدث عن بعض التحديات في تنسيق نماذج HTML وكيف يمكننا تجاوزها:

#### أنماط المتصفح الافتراضية {#default-browser-styles}

لكل متصفح أنماطه الافتراضية الخاصة لعناصر التحكم في النموذج، مما يجعل نماذجك تبدو مختلفة بصريًا للمستخدمين بحسب المتصفح الذي يستخدمونه.

ولتحقيق تصميم متسق بين جميع المتصفحات، علينا تجاوز هذه الأنماط الافتراضية وتنسيقها بأنفسنا.

#### عناصر تحكم صعبة التنسيق أو يستحيل تنسيقها {#tricky-and-downright-impossible-to-style-form-controls}

عناصر التحكم النصية مثل النص والبريد الإلكتروني وكلمة المرور ومناطق النص سهلة التنسيق نسبيًا. فهي تعمل كأي عنصر HTML آخر، ويمكن استخدام معظم خصائص CSS عليها.

وتصبح الأمور أصعب عند إنشاء أنماط مخصصة لأزرار الراديو ومربعات الاختيار. لكن هناك أدلة كثيرة يمكنك استخدامها لتحقيق التصميم المطلوب، مثل هذا [الدليل عن تنسيق مربعات الاختيار المخصصة](https://moderncss.dev/pure-css-custom-checkbox-style) (بالإنجليزية). كما أُتيحت [خصائص CSS جديدة](https://developer.mozilla.org/en-US/docs/Web/CSS/accent-color) (بالإنجليزية) في الآونة الأخيرة لجعل تنسيق أزرار الراديو ومربعات الاختيار أسهل بكثير.

وبعض جوانب العناصر الأخرى يستحيل تنسيقها فعلًا، مثل التقويمات أو منتقيات التاريخ. وإذا أردنا أنماطًا مخصصة لها، فسيتعين علينا بناء عناصر تحكم مخصصة باستخدام JavaScript أو استخدام إحدى مكتبات JavaScript الكثيرة التي توفر لنا حلولًا جاهزة.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

#### أساسيات النماذج {#form-basics}

1. اقرأ وتابع مع [«Introductory Tutorials» على النماذج لدى MDN](https://developer.mozilla.org/en-US/docs/Learn/Forms#introductory_tutorials) (بالإنجليزية).
1. اقرأ وتابع مع [أدلة «The Different Form Controls» لدى MDN](https://developer.mozilla.org/en-US/docs/Learn/Forms#the_different_form_controls) (بالإنجليزية).

#### تنسيق النماذج {#styling-forms}

1. اقرأ وتابع مع هذه الدروس الثلاثة من MDN عن تنسيق النماذج (بالإنجليزية):
   - [Styling web forms](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Styling_web_forms)
   - [Advanced form styling](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Advanced_form_styling)
   - [UI pseudo-classes](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/UI_pseudo-classes)
1. اقرأ وتابع مع [الدرس عن النماذج من Interneting Is Hard](https://internetingishard.netlify.app/html-and-css/forms/index.html) (بالإنجليزية).

</div>
