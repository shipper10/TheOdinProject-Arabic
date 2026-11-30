### مقدمة {#introduction}

بعد أن أصبح لديك فهم أساسي لـ*لماذا* و*كيف* قد تستخدم الكائنات لتنظيم البيانات والوظائف، من المهم أن تتعلم بعض الاستراتيجيات الأساسية لإنشاء نسخ مكررة (تُسمى غالبًا **instances**) من الكائنات، واستخدام أنواع الكائنات الموجودة أساسًا لإنشاء أنواع جديدة عبر **الوراثة** (inheritance).

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- إنشاء كائنات (instantiating) باستخدام الدوال البانية (constructors).
- ما هو النموذج الأولي (prototype) وكيف يمكن استخدامه.
- الوراثة النموذجية (prototypal inheritance).
- الأمور الأساسية المسموحة والممنوعة في الوراثة النموذجية.
- كيف تتصرف الكلمة المفتاحية `this` في الحالات المختلفة.

### الدوال البانية للكائنات {#object-constructors}

كتابة محتويات كل كائناتنا يدويًا بالكائنات الحرفية (object literals) ليست ممكنة دائمًا. فحين يكون لديك نوع محدد من الكائنات وتحتاج إلى إنشاء عدة منه، فإن طريقة أفضل لإنشائها هي استخدام دالة بانية للكائنات (object constructor)، وهي في الواقع مجرد دالة:

```javascript
function Player(name, marker) {
  this.name = name;
  this.marker = marker;
}
```

والفرق الوحيد أنك تستخدمها باستدعاء الدالة بالكلمة المفتاحية `new`:

```javascript
const player = new Player("steve", "X");
console.log(player.name); // "steve"
```

وهذا ليس مثل استدعاء `Player("steve", "X")` (دون الكلمة المفتاحية `new`). فحين نستدعي دالة بـ`new`، فإنها تنشئ كائنًا جديدًا، وتجعل `this` داخل الدالة تشير إلى ذلك الكائن، وتجعل ذلك الكائن يرث من خاصية `.prototype` للدالة (المزيد عن ذلك لاحقًا). ثم يُعاد الكائن الجديد (مع أننا لم نحدد قيمة `return` في الدالة البانية).

وكما هو الحال مع الكائنات المنشأة بطريقة الكائن الحرفي، يمكنك إضافة دوال إلى الكائن:

```javascript
function Player(name, marker) {
  this.name = name;
  this.marker = marker;
  this.sayName = function() {
    console.log(this.name);
  };
}

const player1 = new Player("steve", "X");
const player2 = new Player("also steve", "O");
player1.sayName(); // logs "steve"
player2.sayName(); // logs "also steve"
```

<div class="lesson-note lesson-note--warning" markdown="1" >

#### حماية الدوال البانية {#safeguarding-constructors}

بما أن الدوال البانية يمكن استدعاؤها دون استخدام `new` بالخطأ، مما يسبب أخطاء يصعب تتبعها لأنها لن تنفذ كل ما يتعلق بالكائن الجديد وربط `this`، فينبغي أن نحميها. يمكنك استخدام الخاصية الفوقية `new.target` هكذا، وهي ستطلق خطأً إذا استُدعيت `Player` دون `new`:

```javascript
function Player(name, marker) {
  if (!new.target) {
    throw Error("You must use the 'new' operator to call the constructor");
  }
  this.name = name;
  this.marker = marker;
  this.sayName = function() {
    console.log(this.name);
  };
}
```

</div>

### تمرين {#exercise}

اكتب دالة بانية لإنشاء كائنات "Book" (كتاب). وسنعود إلى هذا في المشروع التالي. ينبغي أن تحتوي كائنات الكتب لديك على `title` (عنوان) الكتاب و`author` (المؤلف) وعدد `pages` (الصفحات) وهل `read` (قرأتَ) الكتاب أم لا.

ضع دالة `info()` داخل الدالة البانية تستطيع الإبلاغ عن معلومات الكتاب هكذا:

```javascript
console.log(theHobbit.info()); // "The Hobbit by J.R.R. Tolkien, 295 pages, not read yet"
```

<div class="lesson-note lesson-note--tip" markdown="1">

#### console.log مقابل return {#consolelog-vs-return}

نستخدم في العروض أمثلة لدوال تستدعي `console.log()` للتوضيح، لكن بدلًا من جعل الدوال تسجّل الأشياء مباشرةً، فمن الأنسب عمومًا جعلها `return` قيمًا. وبهذه الطريقة يمكنك تمرير القيم إلى أي مكان تريده دون أن تكون مرتبطًا بما تفعله تلك الدالة؛ فقد لا ترغب دائمًا في تسجيل القيمة.

</div>

### النموذج الأولي (prototype) {#the-prototype}

في JavaScript يمكن ربط جميع الكائنات بكائن آخر يسمى **نموذجها الأولي** (prototype) (ويُعرف أيضًا بـ`[[Prototype]]` الخاص به). فإذا لم تُوجد خاصية أو دالة على الكائن نفسه، تبحث JavaScript عنها في `[[Prototype]]`.

لنفصّل ذلك.

#### 1. جميع الكائنات في JavaScript لها [[Prototype]] {#all-objects-in-javascript-have-a-prototype}

جملة مباشرة جدًا هنا! كل كائن في JavaScript له `[[Prototype]]`. فمثلًا، الكائنان `player1` و`player2` من قبل (المنشآن بالدالة البانية `Player(name, marker)`) لهما أيضًا `[[Prototype]]`. والآن، ماذا يعني أن يكون للكائن `[[Prototype]]`؟ بل ما هو `[[Prototype]]` للكائن أصلًا؟

#### 2. الـ[[Prototype]] كائن آخر {#the-prototype-is-another-object}

وهذه الجملة تبدو مباشرة جدًا أيضًا! فـ`[[Prototype]]` *مجرد كائن آخر*، مثل الكائنين `player1` و`player2` تمامًا. ويمكن أن يكون لكائن `[[Prototype]]` خصائص ودوال، تمامًا كما أن كائنات `Player` هذه لها خصائص مثل `.name` و`.marker`، ودوال مثل `.sayName()` مرتبطة بها.

#### 3. ...الذي يرث منه الكائن الأصلي، ويستطيع الوصول إلى جميع دوال وخصائص الـ[[Prototype]] الخاص به {#that-the-original-object-inherits-from-and-has-access-to-all-of-its-prototypes-methods-and-properties}

هنا يشير "الكائن الأصلي" إلى كائن مثل `player1` أو `player2`. ويقال إن هذه الكائنات "ترث"، أي أن لها وصولًا إلى خصائص أو دوال `[[Prototype]]` إن كانت معرَّفة. فمثلًا، لو كانت هناك دالة `.sayHello()` معرَّفة على `[[Prototype]]`، فإن `player1` يستطيع الوصول إلى الدالة كأنها دالته الخاصة - `player1.sayHello()`. لكن `player1` ليس وحده من يستطيع استدعاء الدالة `.sayHello()`، بل حتى `player2` يستطيع استدعاءها، لأنها معرَّفة على `[[Prototype]]` الخاص به! تابع القراءة لتعرف تفاصيل كيفية عمل ذلك وكيف يمكنك فعله بنفسك!

#### الوصول إلى [[Prototype]] لكائن {#accessing-an-objects-prototype}

من الناحية المفاهيمية، قد تشعر الآن بأنك تعرف، أو على الأقل لديك فكرة، عن ماهية `[[Prototype]]` لكائن. لكن كيف *تعرف* أو *ترى* فعليًا ما هو النموذج الأولي لكائن ما؟ لنكتشف ذلك. يمكنك محاولة تشغيل الشيفرة التالية في وحدة تحكم المطوّر (developer console) في متصفحك. (تأكد من أنك أنشأتَ الكائنين `player1` و`player2` من قبل!)

```javascript
Object.getPrototypeOf(player1) === Player.prototype; // returns true
Object.getPrototypeOf(player2) === Player.prototype; // returns true
```

والآن، لفهم هذه الشيفرة، لنستخدم النقاط الثلاث من قبل:

1. **جميع الكائنات في JavaScript لها `[[Prototype]]`**:
   - يمكنك التحقق من `[[Prototype]]` للكائن باستخدام الدالة [`Object.getPrototypeOf()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/getPrototypeOf) على الكائن، مثل `Object.getPrototypeOf(player1)`.
   - ستعيد `Object.getPrototypeOf(player1)` الكائن الموجود في الخاصية `.prototype` للدالة البانية `Player` (أي `Player.prototype`).
1. **الـ`[[Prototype]]` كائن آخر...**
   - *قيمة* `Player.prototype` تحتوي على كائن.
   - *مرجع* إلى `Player.prototype` مخزَّن في كل نسخة من كائن `Player` بوصفه `[[Prototype]]` لها.
   - ومن ثم تُعاد `true` حين تأخذ الكائن `player1` ثم `[[Prototype]]` الخاص به وتتحقق من المساواة المرجعية مع الكائن الموجود في `Player.prototype`.
1. **...الذي *يرث* منه الكائن الأصلي، ويستطيع الوصول إلى جميع دوال وخصائص `[[Prototype]]` الخاص به**:
   - إذن، أي خصائص أو دوال معرَّفة على `Player.prototype` ستكون متاحة لكائنات `Player` المنشأة!

يحتاج البند الأخير إلى شرح أكثر قليلًا. ماذا يعني التعريف "على النموذج الأولي"؟ تأمل الشيفرة التالية:

```javascript
Player.prototype.sayHello = function() {
  console.log("Hello, I'm a player!");
};

player1.sayHello(); // logs "Hello, I'm a player!"
player2.sayHello(); // logs "Hello, I'm a player!"
```

هنا عرّفنا الدالة `.sayHello` "على" الكائن `Player.prototype`. ثم أصبحت متاحة للكائنين `player1` و`player2` لاستخدامها! وبالمثل، يمكنك إرفاق خصائص أو دوال أخرى تريد استخدامها على جميع كائنات `Player` بتعريفها على `[[Prototype]]` للكائنات (وهو `Player.prototype`).

<div class="lesson-note" markdown="1">

#### .\_\_proto__ {#proto}

في بعض التوثيقات أو قواعد الشيفرة، قد ترى استخدام `.__proto__` على كائن للحصول على `[[Prototype]]` الخاص به أو ضبطه بدلًا من استخدام `Object.getPrototypeOf()` أو `Object.setPrototypeOf()`. ويعود ذلك لأسباب تاريخية؛ فـ[`.__proto__` أسلوب غير قياسي ومهجور](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/proto) (بالإنجليزية)، لذلك لا يُنصح باستخدامه للوصول إلى `[[Prototype]]` لكائن.

</div>

<div class="lesson-note" markdown="1">

#### Object.getPrototypeOf() مقابل .prototype {#objectgetprototypeof-vs-prototype}

من أسباب الالتباس الشائعة التعامل مع الخاصية `.prototype` للدوال البانية.

`.prototype` خاصية في الدوال تحدد ما سيُضبط عليه `[[Prototype]]` لنسخة الكائن الجديدة حين تُستدعى الدالة بـ`new`. و`.prototype` *ليست* للوصول إلى `[[Prototype]]` لكائن - فهذا ما وُجدت `Object.getPrototypeOf()` من أجله.

![prototypal inheritance diagram](https://cdn.statically.io/gh/TheOdinProject/curriculum/cffc199a8cfbfcd61160b00c4cf61e1d6bb6ff2e/javascript/organizing_your_javascript_code/object_constructors/imgs/00.png)

</div>

#### الوراثة النموذجية {#prototypal-inheritance}

الآن، قد يكون لديك أيضًا سؤال - ما فائدة `[[Prototype]]` لكائن؟ وما الغرض من تعريف الخصائص والدوال على نموذج أولي؟

يمكننا حصر ذلك في سببين:

1. يمكننا تعريف الخصائص والدوال المشتركة بين جميع الكائنات على نموذج أولي لتوفير الذاكرة. فتعريف كل خاصية ودالة يستهلك الكثير من الذاكرة، خصوصًا إذا كانت لديك خصائص ودوال مشتركة كثيرة وكائنات منشأة كثيرة! وبتعريفها على كائن مركزي مشترك تستطيع الكائنات الوصول إليه، نوفر الذاكرة.
1. السبب الثاني هو السماح لعدة كائنات بمشاركة السلوك وإعادة استخدامه عبر آلية الوراثة النموذجية في JavaScript، كالسماح لـ`player1` و`player2` بالوصول إلى دوال مثل `.sayHello` المعرَّفة على `Player.prototype`.

لنحاول الآن فعل التالي:

```javascript
// Player.prototype.__proto__
Object.getPrototypeOf(Player.prototype) === Object.prototype; // true

// Output may slightly differ based on the browser
player1.valueOf(); // Output: Object { name: "steve", marker: "X", sayName: sayName() }
```

ما هذه الدالة `.valueOf`، ومن أين أتت إن لم نعرّفها نحن؟ إنها نتيجة كون `Object.getPrototypeOf(Player.prototype)` له القيمة `Object.prototype`! وهذا يعني أن `Player.prototype` يرث من `Object.prototype`. وهذه الدالة `.valueOf` معرَّفة على `Object.prototype` تمامًا كما أن `.sayHello` معرَّفة على `Player.prototype`.

كيف نعرف أن هذه الدالة `.valueOf` معرَّفة على `Object.prototype`؟ نستخدم دالة أخرى تسمى `.hasOwnProperty`:

```javascript
player1.hasOwnProperty("valueOf"); // false
Object.prototype.hasOwnProperty("valueOf"); // true
```

والآن من أين جاءت [الدالة `.hasOwnProperty`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/hasOwnProperty) هذه؟ يساعدنا فحص سريع:

```javascript
Object.prototype.hasOwnProperty("hasOwnProperty"); // true
```

في جوهره، هكذا تستخدم JavaScript النماذج الأولية. يرث الكائن من كائن `[[Prototype]]` الخاص به، الذي يرث بدوره من `[[Prototype]]` الخاص به وهكذا، مكوّنًا بذلك سلسلة. ولذلك سُمي هذا النوع من الوراثة باستخدام النماذج الأولية بالوراثة النموذجية (Prototypal inheritance). وتحدد JavaScript أي الخصائص موجودة (أو غير موجودة) على الكائن وتبدأ بالمرور عبر السلسلة للعثور على الخاصية أو الدالة، هكذا:

1. هل الدالة `.valueOf` جزء من الكائن `player1`؟ لا، ليست كذلك. (تذكّر أن الخصائص `name` و`marker` و`sayName` فقط هي جزء من كائنات `Player`.)
1. هل الدالة جزء من نموذج `player1` الأولي `[[Prototype]]` (قيمة `Object.getPrototypeOf(player1)`، أي `Player.prototype`)؟ لا، فالدالة `.sayHello` فقط جزء منه.
1. حسنًا، إذن هل هي جزء من `Object.getPrototypeOf(Player.prototype)` (=== `Object.prototype`)؟ نعم، فـ`.valueOf` معرَّفة على `Object.prototype`!

لكن هذه السلسلة لا تستمر إلى الأبد، وإذا كنتَ قد جرّبتَ بالفعل تسجيل قيمة `Object.getPrototypeOf(Object.prototype)`، فستجد أنها `null`، وهذا يدل على نهاية السلسلة. وعند نهاية هذه السلسلة، إن لم تُوجد الخاصية أو الدالة المحددة، تُعاد `undefined`.

ملاحظة:

1. كل كائن نموذج أولي يرث من `Object.prototype` افتراضيًا، سواء مباشرةً أو غير مباشرة.
1. يمكن أن تكون قيمة `Object.getPrototypeOf()` لكائن ما قيمة *واحدة* فقط (فلا يمكن أن يكون للكائن عدة `[[Prototype]]`).

#### الطريقة الموصى بها للوراثة النموذجية {#recommended-method-for-prototypal-inheritance}

الآن، كيف تستفيد من الوراثة النموذجية؟ ماذا تحتاج أن تفعل لاستخدامها؟ مثلما نستخدم `Object.getPrototypeOf()` "للحصول" على `[[Prototype]]` لكائن أو الاطلاع عليه، يمكننا استخدام `Object.setPrototypeOf()` "لضبطه" أو تغييره. لنرَ كيف يعمل ذلك بإضافة دالة بانية للكائن `Person` إلى مثال `Player`، وجعل `Player` يرث من `Person`!

```javascript
function Person(name) {
  this.name = name;
}

Person.prototype.sayName = function() {
  console.log(`Hello, I'm ${this.name}!`);
};

function Player(name, marker) {
  this.name = name;
  this.marker = marker;
}

Player.prototype.getMarker = function() {
  console.log(`My marker is "${this.marker}"`);
};

Object.getPrototypeOf(Player.prototype); // returns Object.prototype

// Now make `Player` objects inherit from `Person`
Object.setPrototypeOf(Player.prototype, Person.prototype);
Object.getPrototypeOf(Player.prototype); // returns Person.prototype

const player1 = new Player("steve", "X");
const player2 = new Player("also steve", "O");

player1.sayName(); // Hello, I'm steve!
player2.sayName(); // Hello, I'm also steve!

player1.getMarker(); // My marker is "X"
player2.getMarker(); // My marker is "O"
```

من الشيفرة نرى أننا عرّفنا `Person` ترث منه `Player` الخصائص والدوال، وأن كائنات `Player` المنشأة تستطيع الوصول إلى الدالتين `.sayName` و`.getMarker` كلتيهما، مع أنهما معرَّفتان على كائنين منفصلين من `.prototype`! ويتيح ذلك استخدام الدالة `Object.setPrototypeOf()`. فهي تأخذ وسيطين - الأول هو الذي يرث والثاني هو الذي تريد أن يرث منه الوسيط الأول. وهذا يضمن أن كائنات `Player` المنشأة تستطيع الوصول إلى الدالتين `.sayName` و`.getMarker` عبر سلسلة نماذجها الأولية.

ملاحظة:

مع أن استخدام `Object.setPrototypeOf()` يبدو طريقة سهلة لإعداد الوراثة النموذجية، فإن سلسلة النماذج الأولية يجب إعدادها بهذه الدالة *قبل* إنشاء أي كائنات. فاستخدام `setPrototypeOf()` بعد إنشاء الكائنات قد يؤدي إلى مشكلات في الأداء.

تحذير... هذا لا يعمل:

```javascript
Player.prototype = Person.prototype;
```

يصبح `Player.prototype` و`Person.prototype` كلاهما الكائن نفسه تمامًا في الذاكرة. وهذا يعني أن أي تغييرات تُجرى على `Player.prototype` ستؤثر أيضًا في `Person.prototype`، وهذا ليس السلوك المقصود. بل ينبغي أن نجعل `Player.prototype` يرث من `Person.prototype`، بدلًا من جعلهما الكائن نفسه. تأمل مثالًا آخر:

```javascript
function Person(name) {
  this.name = name;
}

Person.prototype.sayName = function() {
  console.log(`Hello, I'm ${this.name}!`);
};

function Player(name, marker) {
  this.name = name;
  this.marker = marker;
}

// Don't do this!
// Use Object.setPrototypeOf(Player.prototype, Person.prototype)
Player.prototype = Person.prototype;

function Enemy(name) {
  this.name = name;
  this.marker = "^";
}

// Not again!
// Use Object.setPrototypeOf(Enemy.prototype, Person.prototype)
Enemy.prototype = Person.prototype;

Enemy.prototype.sayName = function() {
  console.log("HAHAHAHAHAHA");
};

const carl = new Player("carl", "X");
carl.sayName(); // Uh oh! this logs "HAHAHAHAHAHA" because we edited the sayName function!
```

لو استخدمنا `Object.setPrototypeOf()` في هذا المثال، لأمكننا تعديل الدالة `Enemy.prototype.sayName` بأمان دون تغيير الدالة لـ`Player` أيضًا.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اقرأ عن مفهوم النموذج الأولي من المقالات أدناه.
   1. اقرأ مقالة [Understanding Prototypes and Inheritance in JavaScript](https://www.digitalocean.com/community/tutorials/understanding-prototypes-and-inheritance-in-javascript) (بالإنجليزية) من Digital Ocean. وهي مراجعة جيدة للوراثة النموذجية والدوال البانية، وفيها بعض الأمثلة.
   1. للتعمق قليلًا في السلسلة والوراثة معًا، اقضِ بعض الوقت مع [مقالة JavaScript.Info عن الوراثة النموذجية](http://javascript.info/prototype-inheritance) (بالإنجليزية). وكالعادة، فإن إنجاز التمارين في نهايتها سيساعد على ترسيخ هذه المعرفة في ذهنك. لا تتخطَّها! ملاحظة مهمة: تستخدم هذه المقالة `__proto__` بكثافة، وهو غير موصى به عمومًا. والمفاهيم هنا هي ما نبحث عنه في الوقت الحالي. وسنتعلم قريبًا طريقة أو طريقتين أخريين لضبط النموذج الأولي.
1. ربما لاحظتَ أننا نستخدم الكلمة المفتاحية `this` في الدوال البانية للكائنات ودوال النماذج الأولية في الأمثلة أعلاه. تغطي [مقالة JavaScript Tutorial عن الكلمة المفتاحية `this`](https://www.javascripttutorial.net/javascript-this/) (بالإنجليزية) كيف تتغير `this` في الحالات المختلفة. أَوْلِ اهتمامًا خاصًا للمزالق المذكورة في كل قسم.

</div>
