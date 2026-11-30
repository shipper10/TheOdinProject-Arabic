### مقدمة {#introduction}

ناقشنا الدوال البانية للكائنات (object constructors) في الدرس السابق. لكنها إحدى طرائق عديدة لتنظيم شيفرتك. ومع أنها شائعة إلى حد كبير ولبنة أساسية في لغة JavaScript، فإن لها عيوبها.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- نطاق المتغيرات (variable scope).
- الإغلاقات (closures).
- دوال المصنع (factory functions).
- المتغيرات الخاصة (private variables).
- التركيب (composition).
- IIFE ونمط الوحدة (module pattern).
- التغليف (encapsulation).

### كل شيء عن النطاقات {#scoopfuls-of-scopes}

كلمة "النطاق" (scoping) تسأل في جوهرها: "أين يكون متغير معين متاحًا لي؟" - فهي تشير إلى السياق الحالي للمتغير. فحين لا يُصرَّح عن متغير داخل **أي** دالة، ويوجد خارج أي `{ curly braces }`، يقال إنه في **النطاق العام** (global scope)، أي أنه متاح في كل مكان. أما إذا كان داخل دالة أو `{ curly braces }`، فيُعرف بأنه **محلي النطاق** (locally scoped).

قبل ECMAScript 6، كان لدى JavaScript كلمة مفتاحية واحدة للتصريح عن متغير هي `var`. ويمكن إعادة تعريف هذه المتغيرات وتحديثها، ويقال إنها معرَّفة ضمن **نطاق الدالة** (function scope)، أي أنها متاحة فقط داخل الدالة التي صُرِّح عنها فيها.

وفي ECMAScript 6 أُدخلت الكلمتان المفتاحيتان `let` و`const`. فبينما تكون المتغيرات `var` محصورة بنطاق الدالة، تتيح لك `let` و`const` تعريف متغيرات **محصورة بنطاق الكتلة** (block scoped) - أي أن المتغير يكون متاحًا فقط داخل أقرب مجموعة `{ curly braces }` عُرِّف فيها. ويمكن أن تكون هذه الأقواس أقواس حلقة `for` أو شرط `if-else` أو أي بنية مشابهة، وتسمى كتلة (block). لنرَ مثالًا يلخّص كل هذا.

```javascript
// This is a global variable
let globalAge = 23;

// This is a function - and hey, a curly brace indicating a block
function printAge(age) {
  // This is a function scoped variable
  var varAge = 34;

  // This is yet another curly brace, and thus a block
  if (age > 0) {
    // This is a block-scoped variable that exists
    // within its nearest enclosing block: the if's block
    const constAge = age * 2;
    console.log(constAge);
  }

  // ERROR! We tried to access a block scoped variable
  // outside its scope
  console.log(constAge);
}

printAge(globalAge);

// ERROR! We tried to access a function scoped variable
// outside the function it's defined in
console.log(varAge);
```

خذ بعض الوقت لتتأمل ذلك المثال. في النهاية ليس مفهومًا مذهلًا للعقل، لكن فيه مجموعة كبيرة من المصطلحات - وكلها ستساعدنا على فهم العملاق التالي - الإغلاقات (closures).

### الإغلاقات ليست مخيفة {#closures-arent-scary}

تعرف كيف أنك إذا احتجتَ إلى الحصول على قيمة ما أو إنشائها بصورة متكررة بناءً على نوع من المدخلات، فستستخدم دالة بمعاملات؟ فمثلًا، يمكنك كتابة دالة تأخذ وسائط وتعيد مصفوفة أو سلسلة نصية أو رقمًا نتيجةً لاستخدام تلك الوسائط. والدوال ليست مختلفة. فيمكنك استخدام دالة لإنشاء دالة أخرى.

وأفضل طريقة لتناول هذا هي البدء بمثال - ألقِ نظرة على هذه القطعة من الشيفرة أدناه.

```javascript
function makeAddingFunction(firstNumber) {
  // firstNumber is scoped anywhere within makeAddingFunction,
  // including returnedFunction
  // any variables declared here will also be accessible within returnedFunction

  // we don't need to name the returned function
  // this is just to reference more easily in explanation
  return function returnedFunction(secondNumber) {
    // secondNumber is scoped only within returnedFunction
    return firstNumber + secondNumber;
  }
}
```

يمكننا بعد ذلك إنشاء دالتنا باستدعاء `makeAddingFunction`:

```javascript
const add5 = makeAddingFunction(5);
console.log(add5(2)); // 7

const add8 = makeAddingFunction(8);
console.log(add8(2)); // 10

const add79100105110 = makeAddingFunction(79100105110);
console.log(add79100105110(111687378)); // 79211792488
```

بدلًا من كتابة دالة جديدة في كل مرة، نستخدم فقط دالة لتنشئ لنا دالة - بالطريقة نفسها التي قد نكتب بها دالة `toFormattedDateString(date)` ونستدعيها مرات عدة بتواريخ مختلفة، بدلًا من كتابة المنطق والسلسلة الناتجة بصورة ثابتة في كل مرة.

تشكّل `returnedFunction` إغلاقًا حول المعامل `firstNumber`. ويشير الإغلاق إلى الجمع بين دالة و**الحالة المحيطة** التي صُرِّح عن الدالة فيها. وتسمى هذه الحالة المحيطة أيضًا **البيئة المعجمية** (lexical environment)، وهي تتكون من أي متغيرات محلية كانت ضمن النطاق وقت إنشاء الإغلاق. وهنا، `add5` مرجع إلى الدالة التي أعادها استدعاء `makeAddingFunction(5)`. وبعد انتهاء تنفيذ `makeAddingFunction(5)`، لا يُنظَّف الرقم 5 من الذاكرة لأن الدالة المُعادة ما زالت بحاجة إليه: فالدالة المُعادة تستطيع الوصول إلى بيئتها المعجمية (التي تحتوي في هذه الحالة على المعامل `firstNumber`).

وهذا سلوك **حاسم** في الدوال؛ إذ يتيح لنا ربط البيانات بالدوال والتعامل مع تلك البيانات في أي مكان خارج الدالة المحيطة. ويمكننا الاستفادة من هذا في دوال المصنع، التي سنصل إليها قريبًا.

### إذن، ما المشكلة في الدوال البانية؟ {#so-whats-the-matter-with-constructors}

هناك بضعة أمور في الدوال البانية لم يكن بعض الناس يحبذها تاريخيًا. وهذا لا يعني أنها سيئة أو ينبغي تجنبها، بل فقط أنه عند إنشاء الكائنات كانت لدى بعض الناس مآخذ على طريقة عمل الدوال البانية مقارنةً بالبدائل.

أحد هذه الأمثلة أنها لا توفر ضمانات تلقائية تمنعنا من استخدامها خطأً، مثل استدعائها دون الكلمة المفتاحية `new` (عليك أن تضيف الضمانة بنفسك). وبما أنها مطابقة نحويًا للدوال العادية، فإنها ما زالت "تعمل" إن استدعيتَها دون `new`. وفي بعض الحالات يُستخدم هذا عمدًا، كما في [الدالة البانية `Date()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/Date) (بالإنجليزية) التي تعيد شيئًا مختلفًا بحسب ما إذا استُدعيت بـ`new` أم لا. لكن هذا ليس مرغوبًا دائمًا. فنسيان إضافة ضمانة قد يعني أنك تحاول إنشاء كائن دون `new` وبدلًا من خطأ عند تلك النقطة، "تعمل" لكن بسلوك خاطئ (مما قد يعطيك خطأً مربكًا جدًا قادمًا من مكان آخر في البرنامج).

ومأخذ تاريخي آخر جاء من كيفية عمل `instanceof` *فعليًا*. ففي بعض لغات البرمجة الأخرى، تكون الكلمة المفتاحية طريقة موثوقة لمعرفة الشيفرة التي صُنع بها الكائن. أما في JavaScript فهي تتحقق من وجود النموذج الأولي لدالة بانية في سلسلة النماذج الأولية *الكاملة* للكائن، وهذا لا يؤكد شيئًا بشأن ما إذا كان الكائن قد صُنع فعلًا بتلك الدالة البانية؛ فيمكن حتى إعادة إسناد النماذج الأولية بعد إنشاء الكائن.

ولهذا السبب، لم يحب بعض الناس (وليس جميعهم) استخدام الدوال البانية في بعض المواقف، ففضّلوا بدلًا منها نمطًا مشابهًا يعالج بعض هذه المشكلات. ومع أن لدينا الآن طرائق أكثر للتعامل مع الكائنات/النماذج الأولية دون كثير من سلبيات الدوال البانية (ستتعلم صيغة الفئات لاحقًا)، فإن هذا ما زال شيئًا سترى كثيرًا في الواقع وله إيجابياته وسلبياته.

وهنا تأتي "دوال المصنع" (factory functions).

### دوال المصنع 🏭 {#factory-functions}

تعمل هذه الدوال ذات الاسم الفخم بصورة مشابهة جدًا لعمل الدوال البانية، لكن بفرق رئيسي واحد - فهي تستغل قوة الإغلاقات. فبدلًا من استخدام الكلمة المفتاحية `new` لإنشاء كائن، تُعدّ دوال المصنع الكائن الجديد وتعيده حين تستدعي الدالة. وهي في الحقيقة مجرد دوال عادية تعيد كائنات، ولا شيء فخم يجري هنا. وإنما تحصل على اسم فخم مثل "دالة مصنع" لأنها تُستخدم بطريقة معينة في سياق أكثر تحديدًا (كمصنع ينتج كائنات).

وهي لا تستخدم النموذج الأولي مباشرةً، مما يترتب عليه ثمن في الأداء، لكن كقاعدة عامة لا يكون هذا الثمن كبيرًا ما لم تكن تنشئ آلاف الكائنات (تخيّل لو أن كل مصفوفة تصنعها جاءت مع نسخها الخاصة من كل دالة مصفوفة وكائن في كل مرة... بالنظر إلى مدى أساسيتها وعدد ما ستستخدمه منها على الأرجح في برنامج واحد، سيكون ذلك جنونًا).

لنأخذ مثالًا أساسيًا لنقارنها بالدوال البانية.

```javascript
function User(name) {
  this.name = name;
  this.discordName = "@" + name;
}
```

مهلًا، هذه دالة بانية... إذن يمكن إعادة هيكلتها لتصبح مصنعًا!

```javascript
function createUser(name) {
  const discordName = "@" + name;
  return { name, discordName };
}
```

كل هذا مشابه جدًا للدالة البانية، إلا أن هذه دالة عادية، مما يعني أننا لا نحتاج إلى استدعائها بالكلمة المفتاحية `new`.

<div class="lesson-note" markdown="1">

#### صيغة الكائن المختصرة {#the-object-shorthand-notation}

قد يرتبك البعض من الطريقة التي كُتب بها الكائن المُعاد في مثال دالة المصنع. ففي عام 2015 أُضيف اختصار لإنشاء الكائنات إلى JavaScript. فلنفترض أننا أردنا إنشاء كائن بالاسم والعمر واللون، فسنكتبه كما يلي:

```javascript
const name = "Bob";
const age = 28;
const color = "red";

const thatObject = { name: name, age: age, color: color };
```

لكن الآن، إذا كان لدينا متغير بالاسم نفسه لاسم الخاصية التي نسند إليها قيمته، فيمكننا كتابته مرة واحدة!

```javascript
const nowFancyObject = { name, age, color };
```

ومن مزايا هذا أنه أصبح من الممكن الآن تسجيل القيم بوضوح عبر console.log! فلو أردتَ تسجيل متغيرات الاسم والعمر واللون معًا سابقًا، لكنتَ فعلتَ شيئًا مثل:

```javascript
console.log(name, age, color);
```

وهذا سيسجّل شيئًا مثل `Bob 28 red`. ليس *سيئًا*، لكنه ليس الأوضح في بيان أي قيمة هي أي شيء. بدلًا من ذلك، جرّب تغليفها بأقواس معقوفة الآن، مما يجعلها كائنًا:

```javascript
// shorthand for console.log({ name: name, age: age, color: color })
console.log({ name, age, color });
```

الآن ستُسجَّل هكذا `{ name: "Bob", age: 28, color: "red" }` وهذا أوضح بكثير، ولم نحتج إلى إضافة التسميات يدويًا!

#### التفكيك (Destructuring) {#destructuring}

وهناك تعبير آخر يتيح لك "فك" أو "استخراج" قيم من كائن (أو مصفوفة). ويُعرف هذا بـ**التفكيك** (destructuring). فحين يكون لديك كائن، يمكنك استخراج خاصية من الكائن إلى متغير بالاسم نفسه، أو إلى أي متغير مسمى في حالة المصفوفة. ألقِ نظرة على المثال أدناه:

```javascript
const obj = { a: 1, b: 2 };

// equivalent of doing
// const a = obj.a;
// const b = obj.b;
const { a, b } = obj;
```

ومع المصفوفات:

```javascript
const array = [1, 2, 3, 4, 5];

// equivalent of doing
// const zerothEle = array[0];
// const firstEle = array[1];
const [zerothEle, firstEle] = array;
```

يحتوي [توثيق MDN عن إسناد التفكيك (destructuring assignment)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Destructuring_assignment) (بالإنجليزية) على أمثلة رائعة وينبغي أن يكون قراءة جيدة لهذا المفهوم.

</div>

### المتغيرات والدوال الخاصة {#private-variables-and-functions}

قد تفكر الآن - أين يأتي الإغلاق في كل هذا؟ يبدو أن المصانع تعيد كائنًا. وهنا يمكننا توسيع مصنع `User` لدينا لنضيف بضعة متغيرات أخرى ونقدّم متغيرات "خاصة". ألقِ نظرة على هذا الآن:

```javascript
function createUser(name) {
  const discordName = "@" + name;

  let reputation = 0;
  const getReputation = () => reputation;
  const giveReputation = () => { reputation++; };

  return { name, discordName, getReputation, giveReputation };
}

const josh = createUser("josh");
josh.giveReputation();
josh.giveReputation();

// logs { discordName: "@josh", reputation: 2 }
console.log({
  discordName: josh.discordName,
  reputation: josh.getReputation()
});
```

لقد أدخلنا مقياسًا جديدًا لمستخدم جديد - السمعة (reputation). لاحظ أن الكائن الذي نعيده في دالة المصنع لا يحتوي على المتغير `reputation` نفسه، ولا على أي نسخة من قيمته. بل يحتوي الكائن المُعاد على دالتين - إحداهما تقرأ قيمة المتغير `reputation`، والأخرى تزيد قيمته بمقدار واحد. والمتغير `reputation` هو ما نسميه متغيرًا "خاصًا"، لأننا لا نستطيع الوصول إلى المتغير مباشرةً في نسخة الكائن - ولا يمكن الوصول إليه إلا عبر الإغلاقات التي عرّفناها.

<div class="lesson-note lesson-note--warning" markdown="1">

#### مزلق: «إعادة المتغير في الكائن» {#pitfall-returning-the-variable-in-the-object}

ما يلي لن يتصرف كما يتوقع كثيرون في البداية:

```javascript
return { name, discordName, reputation };
```

وهذا لا "يعيد المتغير `reputation`". ففي الصيغة الطويلة، هذا مماثل لـ:

```javascript
return { name: name, discordName: discordName, reputation: reputation };
```

نحن فقط ننشئ خاصية كائن منفصلة (تُسمى `reputation` تلقائيًا بفضل صيغة الكائن المختصرة) ونسند إليها قيمة المتغير `reputation`. وهذا مماثل تمامًا لإسناد متغير آخر بقيمة متغير بالطريقة المعتادة. فالمتغير الآخر لا "يتتبع" الأصلي. وهو السلوك نفسه في:

```javascript
let a = 1;
let b = a;
console.log(a, b); // 1 1

a = 5; // only reassigns a
console.log(a, b); // 5 1

b = 23; // only reassigns b
console.log(a, b); // 5 23
```

الطريقة *الوحيدة* للوصول إلى المتغيرات الخاصة هي عبر الإغلاق.

</div>

وفيما يخص دوال المصنع، يستخدم المتغير أو الدالة الخاصة الإغلاقات لإنشاء متغيرات ودوال أصغر ومخصصة داخل دالة المصنع نفسها - أشياء لا *نحتاج* إلى إعادتها في الكائن نفسه. وبهذه الطريقة يمكننا إنشاء شيفرة أنظف دون تلويث الكائن المُعاد بمتغيرات غير ضرورية. وغالبًا لا تحتاج إلى أن تُعاد كل دالة داخل المصنع مع الكائن، أو أن تكشف متغيرًا داخليًا. ويمكنك استخدامها بصورة خاصة لأن خاصية الإغلاقات تتيح لك ذلك.

وفي هذه الحالة، لم نكن بحاجة إلى التحكم في المتغير `reputation` نفسه. ولتجنب الأخطاء الفادحة، مثل ضبط السمعة عن طريق الخطأ على `-18000`، نكشف التفاصيل اللازمة في صورة `getReputation` و`giveReputation`.

<div class="lesson-note" markdown="1" >

#### الدوال البانية والإغلاق {#constructors-and-closure}

لاحظ أنه يمكنك تقنيًا استخدام الإغلاق في الدوال البانية أيضًا، بتعريف الدوال التي تصل إلى "خاصية خاصة" داخل الدالة البانية بدلًا من تعريفها على النموذج الأولي. لكن هذا سيجعلها غير قابلة للوراثة، مما يُفقد الدوال البانية غرضها.

</div>

### التركيب مع المصانع {#composition-with-factories}

في الدرس عن الدوال البانية، تعمقنا في مفهوم النموذج الأولي والوراثة، وكيف نمنح كائناتنا الوصول إلى خصائص كائن آخر. ومع دوال المصنع، يمكننا محاكاة سلوك شبيه بالوراثة، وإن لم يكن عبر آلية النموذج الأولي نفسها. ضع في اعتبارك سيناريو افتراضيًا آخر. نحتاج إلى مصنع `Player` يملك، فوق خصائصه الخاصة، وصولًا إلى بعض (أو كل) الخصائص من `User` - وهناك بعض الطرائق لفعل ذلك:

```javascript
function createPlayer(name, level) {
  const { getReputation, giveReputation } = createUser(name);

  const getLevel = () => level;
  const increaseLevel = () => { level++; };
  return {
    name,
    getReputation,
    giveReputation,
    getLevel,
    increaseLevel,
  };
}
```

وها هو! يمكنك إنشاء مستخدمك، واستخراج ما تحتاج إليه منه، وإعادة أي شيء تريده - مع إخفاء البقية بوصفها متغيرات أو دوال خاصة! ويمكنك أيضًا استخدام [الدالة `Object.assign`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/assign) (بالإنجليزية) إن كانت لديك عدة كائنات تريد أخذ أشياء منها:

```javascript
function createPlayer(name, level) {
  const user = createUser(name);

  const getLevel = () => level;
  const increaseLevel = () => { level++; };
  return Object.assign({}, user, { getLevel, increaseLevel });
}
```

وهذا ما زال ينشئ نسخًا جديدة تمامًا من الدوال "الموروثة" لكل كائن ننشئه بـ`createPlayer` (على خلاف مشاركة الدالة نفسها في الذاكرة عند استخدام الوراثة النموذجية)، لكن كما قيل سابقًا، ما لم تكن تنشئ كمية هائلة من الكائنات فمن غير المرجح أن يكون هذا مشكلة كبيرة عمليًا.

ويسمى هذا **التركيب** (composition). ومع أنه يتيح لنا فعل أمور مشابهة للوراثة، فإنه يمنحنا مرونة أكبر قليلًا، إذ قد لا نريد بالضرورة كل شيء من كائن آخر (مع أننا نستطيع أخذ كل شيء إن أردنا ذلك). فنحن "نركّب" كائنًا جديدًا من مصادر متعددة. وأحيانًا تناسب مشكلة معينة الوراثة جيدًا، لكن أحيانًا يكون ذلك هشًّا، وتكون مرونة التركيب مناسبة جدًا. ومع أنه يمكنك تقنيًا التركيب بالدوال البانية، فإنها تناسب مقاربات الوراثة أفضل بكثير؛ أما التركيب فيأتي غالبًا بصورة أكثر طبيعية مع دوال المصنع.

### نمط الوحدة (The module pattern) {#the-module-pattern}

#### IIFE {#iifes}

غالبًا لا تحتاج إلى مصنع لإنتاج عدة كائنات - بل تستخدمه لتغليف أجزاء من الشيفرة معًا، وإخفاء المتغيرات والدوال التي لا تحتاج إليها في مكان آخر بوصفها خاصة. ويمكن تحقيق ذلك بسهولة بتغليف دالة المصنع بين أقواس واستدعائها فورًا. ويُشار إلى هذا الاستدعاء الفوري للدالة عادةً بـ"تعبير دالة مستدعى فورًا" (Immediately Invoked Function Expression - والاسم يشرح نفسه) أو IIFE اختصارًا. وIIFE هي حرفيًا مجرد تعبيرات دوال تُستدعى فورًا:

```javascript
// This is a function expression
() => console.log("foo");

// The function expression is now an IIFE!
// Although this one is not particularly useful of course
(() => console.log("foo"))();
```

#### استخدام IIFE لتنفيذ نمط الوحدة {#using-iifes-to-implement-the-module-pattern}

<div class="lesson-note lesson-note--warning" markdown="1">

#### وحدات ES6 {#es6-modules}

قدّمت ECMAScript 6 (التي صدرت عام 2015) ميزة جديدة في JavaScript تسمى "الوحدات" (modules)، وهي مجموعة صيغ لاستيراد الشيفرة وتصديرها بين ملفات JavaScript المختلفة. وفي الوقت الحالي سنتحدث بصورة أعم عن نمط الوحدة باستخدام IIFE، وهو ما ستظل تراه في الواقع. وفي درس لاحق سنتناول استخدام وحدات ES6 لأغراض مشابهة.

</div>

استخدام أنفع لـIIFE هو نمط تغليف الشيفرة "الخاصة" داخل IIFE: نمط الوحدة. وغالبًا يتم ذلك مع دوال المصنع:

```javascript
const calculator = (() => {
  let lastResult;

  const add = (a, b) => {
    lastResult = a + b;
    return lastResult;
  };
  const subtract = (a, b) => {
    lastResult = a - b;
    return lastResult;
  };
  const multiply = (a, b) => {
    lastResult = a * b;
    return lastResult;
  };
  const divide = (a, b) => {
    lastResult = a / b;
    return lastResult;
  };
  const getLastResult = () => lastResult;

  return { add, subtract, multiply, divide, getLastResult };
})();

console.log(calculator.add(3, 5)); // 8
console.log(calculator.subtract(6, 2)); // 4
console.log(calculator.getLastResult()); // 4
console.log(calculator.multiply(14, 5534)); // 77476
```

هنا لدينا آلة حاسبة بأربع دوال حسابية أساسية ودالة لقراءة نتيجة أحدث عملية حسابية. نريد كائن آلة حاسبة واحدًا فقط لكننا ما زلنا نستخدم دالة مصنع! لماذا لا نستخدم كائنًا حرفيًا مباشرةً؟

كل خصائص الكائن عامة سواء أحببنا ذلك أم لا. فلو صنعنا كائن آلة حاسبة حرفيًا فقط، لكانت لدينا خاصية `.lastResult` عامة، مما يعني أنها تتيح إمكانية إعادة إسنادها مباشرةً (مثل `calculator.lastResult = 111100105110`). ونحن نريد إبقاء `lastResult` خاصة وكشف قيمتها للقراءة فقط. وينبغي أن تحدث إعادة الإسناد داخليًا فقط وفق شروطنا. والطريقة الوحيدة التي نستطيع بها إخفاء المتغير `lastResult` حقًا عن كل ما لا يحتاج إليه فعلًا هي وضعه داخل دالة، بعيدًا عن النطاق الخارجي، ثم إنشاء الكائن في النطاق نفسه وإعادته. دالة مصنع... نحتاج إلى استدعائها مرة واحدة فقط!

وهنا نصادف كلمة **التغليف** (encapsulation): تجميع البيانات أو الشيفرة أو شيء ما في وحدة واحدة، مع وصول انتقائي إلى الأشياء داخل تلك الوحدة نفسها. ومع أن الكلمة تبدو عامة، فهذا ما يحدث حين نغلّف (أو نضمّن) شيفرتنا في وحدات. فنحن لا نكشف كل شيء لجسم برنامجنا نفسه، بل فقط ما يلزم لتتفاعل الأشياء الأخرى مع ما بداخل "الوحدة".

#### لماذا IIFE؟ {#why-the-iife}

لكن لماذا لا نكتب دالة المصنع ثم نستدعيها مرة واحدة؟ لماذا نكلّف أنفسنا عناء IIFE؟ حسنًا، من دون IIFE سيتعين علينا إعطاء الدالة اسمًا حتى نستدعيها بعد ذلك. والآن بعد أن صار لها اسم، فقد شغلت اسمًا في ذلك النطاق، كما أن ذلك يعني أنها قابلة لإعادة الاستخدام في ذلك النطاق. وقد لا يكون ذلك مرغوبًا - فقد نريد عمدًا استدعاءها مرة واحدة فقط. وبتغليف المصنع في IIFE نحقق تدفق الشيفرة نفسه، إلا أننا لم نعد بحاجة إلى تسمية الدالة، مما يعني أيضًا أنه لا يمكن الإشارة إليها لاحقًا. فنحن نحزم الشيفرة التي تنشئ آلة حاسبة في ما هو فعليًا وحدة، ثم لا نكشف إلا ما يلزم استخدامه لاحقًا في الشيفرة: الكائن `calculator`.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اقرأ [مقالة Wes Bos عن النطاق (scope)](https://wesbos.com/javascript/03-the-tricky-bits/scope) (بالإنجليزية).
1. اقرأ [مقالة Wes Bos عن الإغلاقات (closures)](https://wesbos.com/javascript/03-the-tricky-bits/closures) (بالإنجليزية).
1. اقرأ [دليل MDN عن الإغلاقات](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Closures) (بالإنجليزية) (تجاهل وحدات ES6 الآن؛ سنتحدث عنها في درس مستقبلي).

</div>
