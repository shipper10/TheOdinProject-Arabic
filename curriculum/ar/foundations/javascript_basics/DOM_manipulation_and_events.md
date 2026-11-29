### مقدمة {#introduction}

من أكثر قدرات JavaScript تفرّدًا وفائدة قدرتها على التعامل مع DOM وتعديله. لكن ما هو DOM *أصلًا*، وكيف نغيّره؟ لنبدأ مباشرة...

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- شرح ما هو DOM وعلاقته بصفحة الويب.
- شرح الفرق بين «العقدة» (node) و«العنصر» (element).
- شرح كيفية استهداف العقد باستخدام «المحدِّدات» (selectors).
- شرح الطرائق الأساسية للعثور على عقد DOM وإضافتها وإزالتها وتعديلها.
- شرح الفرق بين «NodeList» و«مصفوفة العقد».
- شرح ما هو «الفقاعة» (bubbling) وكيف تعمل.

### نموذج كائن المستند (Document Object Model) {#document-object-model}

الـ DOM (أو نموذج كائن المستند، Document Object Model) هو تمثيل شجري لمحتويات صفحة الويب، أي شجرة من «العقد» تختلف علاقاتها بحسب ترتيبها في مستند HTML. وهناك أنواع كثيرة من العقد، لكن معظمها قليل الاستخدام. وسنركّز في هذا الدرس على عقد «العناصر» (element)، وهي التي تُستخدم أساسًا للتعامل مع DOM.

```html
<div id="container">
  <div class="display"></div>
  <div class="controls"></div>
</div>
```

في المثال أعلاه، يُعدّ `<div class="display"></div>` «ابنًا» (child) للعنصر `<div id="container"></div>` و«شقيقًا» (sibling) للعنصر `<div class="controls"></div>`. تخيّل الأمر كشجرة عائلة: العنصر `<div id="container"></div>` هو **الأب** (parent)، و**أبناؤه** في المستوى التالي، كلٌّ على «فرعه» الخاص.

### استهداف العقد بالمحدِّدات {#targeting-nodes-with-selectors}

عند العمل مع DOM تستخدم «المحدِّدات» لاستهداف العقد التي تريد العمل عليها. ويمكنك الجمع بين المحدِّدات على نمط CSS وخصائص العلاقات لاستهداف العقد المطلوبة. لنبدأ بالمحدِّدات على نمط CSS. في المثال أعلاه، يمكنك استخدام المحدِّدات التالية للإشارة إلى `<div class="display"></div>`:

- `div.display`
- `.display`
- `#container > .display`
- `div#container > div.display`

ويمكنك أيضًا استخدام المحدِّدات العلائقية (مثل `firstElementChild` أو `lastElementChild` وغيرهما) بخصائص خاصة تملكها العقد.

```javascript
// selects the #container div (don't worry about the syntax, we'll get there)
const container = document.querySelector("#container");

// selects the first child of #container => .display
const display = container.firstElementChild;
console.log(display);  // <div class="display"></div>
```

```javascript
// selects the .controls div
const controls = document.querySelector(".controls");

// selects the prior sibling => .display
const display = controls.previousElementSibling;
console.log(display); // <div class="display"></div>
```

وهكذا فأنت تحدّد عقدة معيّنة بناءً على علاقتها بالعقد المحيطة بها.

<div class="lesson-note" markdown="1">

#### كائنات JavaScript {#javascript-objects}

ربما تتساءل لماذا تأتي نقطة (`.`) بعد متغيراتنا. مثلًا: `container.firstElementChild`.

هذه هي طريقة الوصول إلى الكائنات (objects) في JavaScript. الكائن في JavaScript هو نوع بيانات يحمل خصائص. والخاصية هي زوج «مفتاح: قيمة». فمثلًا يحتوي `container` لدينا على خصائص كثيرة، ويمكننا الوصول إلى أول ابن عنصر له بالوصول إلى المفتاح `firstElementChild` لاسترجاع قيمته. وفي هذه الحالة قيمته هي عنصر `<div>` له الفئة `display`.

هذا كل ما تحتاج إلى معرفته عن كائنات JavaScript حاليًا. ترقّب درس أساسيات الكائنات (Objects Basics) لتتعلّم المزيد!

</div>

### دوال DOM {#dom-methods}

عندما يحلّل متصفح الويب شيفرة HTML الخاصة بك، فإنه يحوّلها إلى DOM كما ذُكر أعلاه. ومن الفروق الرئيسة أن هذه العقد هي كائنات JavaScript لها خصائص ودوال (methods) كثيرة مرتبطة بها. وهذه الخصائص والدوال هي الأدوات الرئيسة التي سنستخدمها للتعامل مع صفحة الويب عبر JavaScript.

#### محدِّدات الاستعلام (Query selectors) {#query-selectors}

- `element.querySelector(selector)` - تُرجع مرجعًا إلى أول عنصر يطابق *المحدِّد* (selector).
- `element.querySelectorAll(selectors)` - تُرجع «NodeList» تحتوي على مراجع لجميع العناصر المطابقة للمحدِّدات *selectors*.

<div class="lesson-note" markdown="1">

#### اعتبارات الأداء {#performance-consideration}

هناك عدة استعلامات أخرى أكثر تحديدًا تتيح فوائد أداء (طفيفة) محتملة، لكننا لن نتناولها الآن.

</div>

من المهم أن تتذكر أنه عند استخدام querySelectorAll فإن القيمة المُرجَعة **ليست** مصفوفة. فهي تبدو كمصفوفة وتتصرف إلى حد ما كمصفوفة، لكنها في الحقيقة «NodeList». والفرق الكبير أن عدة دوال خاصة بالمصفوفات غير موجودة في NodeList. وأحد الحلول، إن ظهرت مشكلات، هو تحويل NodeList إلى مصفوفة. ويمكنك فعل ذلك باستخدام `Array.from()` أو [معامل النشر (spread operator)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Spread_operator) (بالإنجليزية).

#### إنشاء العناصر {#element-creation}

- `document.createElement(tagName, [options])` - تنشئ عنصرًا جديدًا من نوع الوسم tagName. و`[options]` هنا تعني أنه يمكنك إضافة بعض المعاملات الاختيارية إلى الدالة. لا تقلق بشأنها في هذه المرحلة.

```javascript
const div = document.createElement("div");
```

هذه الدالة **لا** تضع عنصرك الجديد في DOM، بل تنشئه في الذاكرة. والغرض من ذلك أن تتمكن من التعامل مع العنصر (بإضافة أنماط وفئات ومعرّفات ونصوص وغيرها) قبل وضعه في الصفحة. ويمكنك وضع العنصر في DOM بإحدى الدوال التالية.

#### إلحاق العناصر {#append-elements}

- `parentNode.appendChild(childNode)` - تُلحق *childNode* بوصفه آخر ابن للعقدة *parentNode*.
- `parentNode.insertBefore(newNode, referenceNode)` - تُدرج *newNode* في *parentNode* قبل *referenceNode*.

#### إزالة العناصر {#remove-elements}

- `parentNode.removeChild(child)` - تُزيل *child* من *parentNode* في DOM وتُرجع مرجعًا إلى *child*.

#### تعديل العناصر {#altering-elements}

عندما يكون لديك مرجع إلى عنصر، يمكنك استخدام هذا المرجع لتعديل خصائص العنصر نفسه. وهذا يتيح لك تعديلات مفيدة كثيرة، مثل إضافة السمات أو إزالتها أو تغييرها، وتغيير الفئات، وإضافة معلومات نمط مضمّنة (inline)، وغير ذلك.

```javascript
// creates a new div referenced in the variable 'div'
const div = document.createElement("div");
```

#### إضافة نمط مضمّن {#adding-inline-style}

```javascript
// sets the indicated style rule to the element in the div variable
div.style.color = "blue";

// set the entire inline style
div.setAttribute("style", "color: blue; background: white;");
```

عند الوصول إلى خاصية CSS مكتوبة بنمط kebab-case مثل `background-color` من JS، سيكون عليك إما استخدام camelCase مع الصيغة النقطية (dot notation)، أو استخدام صيغة الأقواس (bracket notation). وعند استخدام صيغة الأقواس يمكنك استخدام camelCase أو kebab-case، لكن اسم الخاصية يجب أن يكون نصًا (string).

```javascript
// dot notation with kebab case: doesn't work as it attempts to subtract color from div.style.background
// equivalent to: div.style.background - color
div.style.background-color;

// dot notation with camelCase: works, accesses the div's background-color style
div.style.backgroundColor;

// bracket notation with kebab-case: also works
div.style["background-color"];

// bracket notation with camelCase: also works
div.style["backgroundColor"];
```

#### تعديل السمات {#editing-attributes}

```javascript
// if id exists, update it to 'theDiv', else create an id with value "theDiv"
div.setAttribute("id", "theDiv");

// returns value of specified attribute, in this case "theDiv"
div.getAttribute("id");

// removes specified attribute
div.removeAttribute("id");
```

راجع قسم MDN عن [سمات HTML](https://developer.mozilla.org/en-US/docs/Web/HTML/Attributes) (بالإنجليزية) لمزيد من المعلومات عن السمات المتاحة.

#### التعامل مع الفئات {#working-with-classes}

```javascript
// adds class "new" to your new div
div.classList.add("new");

// removes "new" class from div
div.classList.remove("new");

// if div doesn't have class "active" then add it, or if it does, then remove it
div.classList.toggle("active");
```

كثيرًا ما يكون من المعتاد (والأنظف) تبديل نمط CSS بدلًا من إضافة CSS المضمّن وإزالته.

#### إضافة محتوى نصي {#adding-text-content}

```javascript
// creates a text node containing "Hello World!" and inserts it in div
div.textContent = "Hello World!";
```

#### إضافة محتوى HTML {#adding-html-content}

```javascript
// renders the HTML inside div
div.innerHTML = "<span>Hello World!</span>";
```

<div class="lesson-note lesson-note--tip" markdown="1">

#### المخاطر الأمنية لـ innerHTML {#security-risks-of-innerhtml}

يُفضَّل استخدام textContent على innerHTML لإضافة النصوص، إذ ينبغي استخدام innerHTML بحذر لتجنب المخاطر الأمنية المحتملة.
وللاطلاع على مخاطر استخدام innerHTML، شاهد هذا [الفيديو عن منع أكثر هجمات البرمجة عبر المواقع (cross-site scripting) شيوعًا](https://youtube.com/watch?v=ns1LX6mEvyM) (بالإنجليزية).

</div>

لنأخذ دقيقة لمراجعة ما تناولناه ولنمنحك فرصة للتدرب على هذه الأمور قبل المتابعة. تأمّل هذا المثال على إنشاء عنصر DOM وإلحاقه بصفحة ويب.

```html
<!-- your HTML file: -->
<body>
  <h1>THE TITLE OF YOUR WEBPAGE</h1>
  <div id="container"></div>
</body>
```

```javascript
// your JavaScript file
const container = document.querySelector("#container");

const content = document.createElement("div");
content.classList.add("content");
content.textContent = "This is the glorious text-content!";

container.appendChild(content);
```

في ملف JavaScript نحصل أولًا على مرجع إلى عنصر `container` الموجود أصلًا في HTML لدينا. ثم ننشئ عنصر div جديدًا ونخزّنه في المتغير `content`. ونضيف فئة وبعض النص إلى العنصر `content`، وأخيرًا نُلحق هذا العنصر بـ `container`. وبعد تشغيل شيفرة JavaScript ستبدو شجرة DOM لدينا هكذا:

```html
<!-- The DOM -->
<body>
  <h1>THE TITLE OF YOUR WEBPAGE</h1>
  <div id="container">
    <div class="content">This is the glorious text-content!</div>
  </div>
</body>
```

تذكّر أن JavaScript *لا* تغيّر HTML الخاص بك، بل تغيّر DOM؛ فسيبدو ملف HTML كما هو، لكن JavaScript تغيّر ما يعرضه المتصفح.

<div id="important-note" class="lesson-note" markdown="1">

#### توقيت تنفيذ JavaScript {#timing-of-javascript}

تُنفَّذ شيفرة JavaScript لديك في معظم الأحيان حين يُشغَّل ملف JS أو عند الوصول إلى وسم script في HTML. وإذا كنت تضمّن JavaScript في أعلى الملف، فإن كثيرًا من دوال التعامل مع DOM هذه لن تعمل، لأن شيفرة JS تُنفَّذ *قبل* إنشاء العقد في DOM. وأبسط حل لذلك هو تضمين JavaScript في أسفل ملف HTML ليُنفَّذ بعد تحليل عقد DOM وإنشائها.

وبدلًا من ذلك يمكنك ربط ملف JavaScript في `<head>` من مستند HTML. استخدم الوسم `<script>` مع السمة `src` التي تحتوي مسار ملف JS، وأضف الكلمة المفتاحية `defer` لتحميل الملف *بعد* تحليل HTML، هكذا:

```html
<head>
  <script src="js-file.js" defer></script>
</head>
```

اطّلع على المزيد عن [السمة `defer` لوسوم script](https://javascript.info/script-async-defer#defer) (بالإنجليزية).

</div>

### التمرين {#exercise}

انسخ المثال أعلاه إلى ملفات على حاسوبك. ولكي يعمل، ستحتاج إلى توفير بقية هيكل HTML، وإما ربط ملف JavaScript وإما وضع شيفرة JavaScript داخل وسم script في الصفحة. تأكّد من أن كل شيء يعمل قبل المتابعة!

أضف العناصر التالية إلى الحاوية (container) باستخدام JavaScript ودوال DOM الموضحة أعلاه **فقط**:

1. عنصر `<p>` بنص أحمر يقول "Hey I'm red!"
1. عنصر `<h3>` بنص أزرق يقول "I'm a blue h3!"
1. عنصر `<div>` بحدّ أسود ولون خلفية وردي، ويحتوي بداخله العناصر التالية:
   - عنصر `<h1>` آخر يقول "I'm in a div"
   - عنصر `<p>` يقول "ME TOO!"
   - تلميح لهذا العنصر: بعد إنشاء `<div>` بـ createElement، ألحِق به `<h1>` و`<p>` قبل إضافته إلى الحاوية.

### الأحداث (Events) {#events}

الآن وقد أصبحنا نتحكم في التعامل مع DOM عبر JavaScript، فإن الخطوة التالية هي تعلّم كيفية جعل ذلك يحدث ديناميكيًا أو عند الطلب! الأحداث هي الوسيلة التي تصنع بها هذا السحر في صفحاتك. والأحداث هي إجراءات تقع في صفحة الويب، مثل النقر بالفأرة أو الضغط على المفاتيح. وباستخدام JavaScript يمكننا جعل صفحتنا تصغي إلى هذه الأحداث وتستجيب لها.

وهناك ثلاث طرائق رئيسة لذلك:

- يمكنك تحديد سمات الدوال مباشرة على عناصر HTML.
- يمكنك ضبط خصائص على هيئة `on<eventType>`، مثل `onclick` أو `onmousedown`، على عقد DOM في شيفرة JavaScript.
- يمكنك إرفاق مستمعي أحداث (event listeners) بعقد DOM في شيفرة JavaScript.

مستمعو الأحداث هم الطريقة المفضلة بلا شك، لكنك ستصادف الطرائق الأخرى مستخدمة بانتظام، ولذلك سنتناول الثلاث جميعًا.

سننشئ ثلاثة أزرار تعرض كلها تنبيه "Hello World" عند النقر عليها. جرّبها جميعًا باستخدام ملف HTML خاص بك أو باستخدام موقع مثل [CodePen](https://codepen.io/).

#### الطريقة 1 {#method-1}

```html
<button onclick="alert('Hello World')">Click Me</button>
```

هذا الحل ليس مثاليًا لأننا نزاحم HTML بشيفرة JavaScript. كما أنه لا يمكننا ضبط سوى خاصية "onclick" واحدة لكل عنصر DOM، فلا نستطيع بهذه الطريقة تشغيل عدة دوال منفصلة استجابةً لحدث النقر.

#### الطريقة 2 {#method-2}

```html
<!-- the HTML file -->
<button id="btn">Click Me</button>
```

```javascript
// the JavaScript file
const btn = document.querySelector("#btn");
btn.onclick = () => alert("Hello World");
```

<div class="lesson-note lesson-note--tip" markdown="1">

#### مراجعة صيغة الدوال السهمية {#reviewing-arrow-function-syntax}

إذا احتجت إلى مراجعة الصيغة السهمية `() =>`، فاطّلع على هذه [المقالة عن الدوال السهمية](http://javascript.info/arrow-functions-basics) (بالإنجليزية).

</div>

هذا أفضل قليلًا. فقد نقلنا JS من HTML إلى ملف JS، لكن ما زالت المشكلة قائمة، وهي أن عنصر DOM لا يمكن أن تكون له سوى خاصية "onclick" واحدة.

#### الطريقة 3 {#method-3}

```html
<!-- the HTML file -->
<button id="btn">Click Me Too</button>
```

```javascript
// the JavaScript file
const btn = document.querySelector("#btn");
btn.addEventListener("click", () => {
  alert("Hello World");
});
```

الآن نحافظ على فصل الاهتمامات (separation of concerns)، كما نتيح وجود عدة مستمعي أحداث إذا دعت الحاجة. والطريقة 3 أكثر مرونة وقوة بكثير، وإن كان إعدادها أعقد قليلًا.

لاحظ أنه يمكن استخدام الطرائق الثلاث جميعها مع دوال مسمّاة، هكذا:

```html
<!-- the HTML file -->
<!-- METHOD 1 -->
<button onclick="alertFunction()">CLICK ME BABY</button>
```

```javascript
// the JavaScript file
// METHOD 1
function alertFunction() {
  alert("YAY! YOU DID IT!");
}
```

```html
<!-- the HTML file -->
<!-- METHODS 2 & 3 -->
<button id="btn">CLICK ME BABY</button>
```

```javascript
// the JavaScript file
// METHODS 2 & 3
function alertFunction() {
  alert("YAY! YOU DID IT!");
}
const btn = document.querySelector("#btn");

// METHOD 2
btn.onclick = alertFunction;

// METHOD 3
btn.addEventListener("click", alertFunction);
```

يمكن لاستخدام الدوال المسمّاة أن يجعل شيفرتك أنظف بكثير، وهو فكرة جيدة *حقًا* إذا كانت الدالة شيئًا ستحتاج إلى تنفيذه في أماكن متعددة.

مع الطرائق الثلاث جميعها يمكننا الوصول إلى مزيد من المعلومات عن الحدث بتمرير معامل إلى الدالة التي نستدعيها. جرّب هذا على جهازك:

```javascript
btn.addEventListener("click", function (e) {
  console.log(e);
});
```

<div class="lesson-note lesson-note--tip" markdown="1">

#### فهم دوال الاستدعاء الراجع {#understanding-callbacks}

عندما نمرّر `alertFunction` أو `function (e) {...}` وسيطًا إلى `addEventListener`، فإننا نسمّي ذلك `callback` (دالة استدعاء راجع). ودالة الاستدعاء الراجع هي ببساطة دالة تُمرَّر إلى دالة أخرى بوصفها وسيطًا.

</div>

يحتوي المعامل `e` في دالة الاستدعاء الراجع هذه على كائن يشير إلى **الحدث** نفسه. وداخل هذا الكائن يمكنك الوصول إلى خصائص ودوال مفيدة كثيرة (الدوال هي دوال تعيش داخل كائن)، مثل أي زر فأرة أو مفتاح ضُغط، أو معلومات عن **هدف** الحدث (target)، أي عقدة DOM التي نُقر عليها. وليس في الاسم `e` ولا في مصدره أي سحر. فـ JavaScript تعرف أن المعامل هو حدث لأن دالة الاستدعاء الراجع لمستمع الحدث تأخذ كائن `Event` بحكم التعريف. وعند تشغيل دالة الاستدعاء الراجع يمرّر معالج الحدث مرجعه الخاص إلى الحدث. ويمكنك قراءة المزيد عن كائنات الأحداث في [مقدمة MDN عن الأحداث](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events#event_objects) (بالإنجليزية).

جرّب هذا:

```javascript
btn.addEventListener("click", function (e) {
  console.log(e.target);
});
```

والآن جرّب هذا:

```javascript
btn.addEventListener("click", function (e) {
  e.target.style.background = "blue";
});
```

رائع، أليس كذلك؟

#### إرفاق المستمعين بمجموعات من العقد {#attaching-listeners-to-groups-of-nodes}

قد يبدو هذا كثيرًا من الشيفرة إذا كنت ترفق مستمعي أحداث متشابهين كثيرين بعناصر كثيرة. وهناك عدة طرائق للقيام بذلك بكفاءة أكبر. تعلّمنا أعلاه أنه يمكننا الحصول على NodeList بجميع العناصر المطابقة لمحدِّد معين باستخدام `querySelectorAll('selector')`. ولإضافة مستمع إلى كلٍّ منها، نحتاج إلى المرور على القائمة كلها، هكذا:

```html
<div id="container">
  <button id="one">Click Me</button>
  <button id="two">Click Me</button>
  <button id="three">Click Me</button>
</div>
```

```javascript
// buttons is a node list. It looks and acts much like an array.
const buttons = document.querySelectorAll("button");

// we use the .forEach method to iterate through each button
buttons.forEach((button) => {
  // and for each one we add a 'click' listener
  button.addEventListener("click", () => {
    alert(button.id);
  });
});
```

هذا مجرد رأس جبل الجليد في التعامل مع DOM ومعالجة الأحداث، لكنه يكفي لتبدأ ببعض التمارين. في أمثلتنا حتى الآن استخدمنا حدث 'click' حصرًا، لكن هناك أحداثًا *كثيرة* أخرى متاحة لك.

من الأحداث المفيدة:

- click
- dblclick
- keydown
- keyup

يمكنك العثور على قائمة أشمل مع شرح لكل حدث في [صفحة مرجع أحداث JavaScript على W3Schools](https://www.w3schools.com/jsref/dom_obj_event.asp) (بالإنجليزية).

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

التعامل مع صفحات الويب هو الفائدة الرئيسة للغة JavaScript! وهذه التقنيات من الأشياء التي ستتعامل معها على الأرجح *كل يوم* بوصفك مطوّر واجهات أمامية، فلنتدرّب إذن!

1. اقرأ الأقسام التالية من سلسلة JavaScript Tutorial عن DOM لتكوين فكرة أوسع عن كيفية استخدام الأحداث في صفحاتك.

   أثناء القراءة، تذكّر أن الأفكار العامة يمكن تطبيقها على أي حدث، لا على الأحداث المستخدمة في الأمثلة فحسب، لكن المعلومات الخاصة بنوع معيّن من الأحداث يمكن دائمًا إيجادها بالرجوع إلى التوثيق. وتذكّر أن الهدف هنا ليس أن تفهم هذه المفاهيم فهمًا عميقًا وتطبّقها فورًا، بل أن تبني وعيًا بالأدوات المختلفة المتاحة لك فيما يتعلق بالأحداث.

   - [أحداث JavaScript](https://www.javascripttutorial.net/javascript-dom/javascript-events/) (بالإنجليزية)
   - [أحداث الفأرة](https://www.javascripttutorial.net/javascript-dom/javascript-mouse-events/) (بالإنجليزية)
   - [أحداث لوحة المفاتيح](https://www.javascripttutorial.net/javascript-dom/javascript-keyboard-events/) (بالإنجليزية)
   - [تفويض الأحداث (Event delegation)](https://www.javascripttutorial.net/javascript-dom/javascript-event-delegation/) (بالإنجليزية)
   - [الدالة dispatchEvent](https://www.javascripttutorial.net/javascript-dom/javascript-dispatchevent/) (بالإنجليزية)
   - [الأحداث المخصصة](https://www.javascripttutorial.net/javascript-dom/javascript-custom-events/) (بالإنجليزية)

1. اقرأ [فهم دوال الاستدعاء الراجع في JavaScript](https://dev.to/i3uckwheat/understanding-callbacks-2o9e) (بالإنجليزية) لفهم أعمق لدوال الاستدعاء الراجع.

1. أكمل الأقسام التالية من MDN لاختبار مهاراتك:
   - [إجراء بعض عمليات التعامل الأساسية مع DOM](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/DOM_scripting#doing_some_basic_dom_manipulation) (بالإنجليزية)
   - [إنشاء قائمة تسوق ديناميكية](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/DOM_scripting#creating_a_dynamic_shopping_list) (بالإنجليزية)

</div>
