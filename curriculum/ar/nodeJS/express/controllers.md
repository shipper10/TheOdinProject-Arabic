### مقدمة {#introduction}

عمل المتحكم (controller) هو في الحقيقة أن يكون الوسيط الأعلى. فهو يعرف الأسئلة التي يريد طرحها على النموذج (model)، لكنه يترك للنموذج كل العمل الشاق في حل تلك الأسئلة فعليًا. ويعرف العرض (view) الذي يريد تصييره (render) وإرساله إلى المتصفح، لكنه يترك للعرض نفسه مهمة تجميع كل تلك الشيفرة HTML. ولهذا هو «متحكم»؛ فهو ذكي بما يكفي ليعرف ما ينبغي فعله، ثم يفوّض كل العمل الشاق.

وفي النهاية، المتحكم هو عقل العملية الذي يضمن أن يؤدي كل مكوّن دوره في تقديم النتيجة النهائية، وهو في الواقع مجرد دالة لها مسؤوليات محددة جيدًا ضمن نمط MVC.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- استكشف دوال الاستجابة المختلفة.
- نفّذ وسيط معالجة الأخطاء لالتقاط الأخطاء ومعالجتها بسلاسة.
- صِف حالات الاستخدام الشائعة للوسيط، مثل التحقق من الصحة (validation) والمصادقة (authentication).

### معالجة الاستجابات {#handling-responses}

عندما يتعلق الأمر بإرسال الاستجابات من متحكماتنا، لدينا عدة دوال تحت تصرفنا. لنستكشف بعض الدوال الشائعة الاستخدام وحالات استخدامها.

- [res.send](https://expressjs.com/en/5x/api/response/#ressend) (بالإنجليزية) - دالة عامة الغرض لإرسال استجابة، وهي مرنة في البيانات التي يمكننا إرسالها لأنها ستضبط تلقائيًا ترويسة `Content-Type` بحسب البيانات التي تمررها إليها. فمثلًا، إذا مررنا كائنًا، فستحوّله إلى سلسلة JSON وتضبط ترويسة `Content-Type` على `application/json`.
- [res.json](https://expressjs.com/en/5x/api/response/#resjson) (بالإنجليزية) - وهي طريقة أكثر صراحةً للرد على طلب بـ JSON. فهي تضبط دائمًا ترويسة `Content-Type` على `application/json` وترسل البيانات بصيغة JSON.
- [res.redirect](https://expressjs.com/en/5x/api/response/#resredirect) (بالإنجليزية) - حين نريد إعادة توجيه العميل إلى عنوان URL مختلف، تتيح هذه الدالة تلك الإمكانية.
- [res.render](https://expressjs.com/en/5x/api/response/#resrender) (بالإنجليزية) - تتيح لك `res.render` تصيير قالب عرض وإرسال HTML الناتج استجابةً. وسنغطي هذا في درس لاحق.

وهناك أيضًا دالة مفيدة يمكننا استخدامها لضبط رمز الحالة يدويًا.

- [res.status](https://expressjs.com/en/5x/api/response/#resstatus) (بالإنجليزية) - تضبط رمز حالة الاستجابة **لكنها لا تنهي دورة الطلب والاستجابة بنفسها**. ويمكننا ربط دوال أخرى بها تسلسليًا (مثل `res.status(404).send(...)` لكن لاحظ أنه لا يمكننا فعل `res.send(...).status(404)`). ويمكننا حذفها إذا أردنا استخدام رمز الحالة الافتراضي `200`.

<div class="lesson-note" markdown="1">

#### res.send وres.json {#ressend-and-resjson}

إذا كانت `res.send` تضبط `Content-Type` تلقائيًا بحسب البيانات الممررة، فلماذا نستخدم `res.json` مع ذلك؟ إن `res.json` تفرض JSON وتحوّل القيم غير الكائنية إلى JSON تلقائيًا، أما `res.send` فلا تفعل. و`res.json` مجرد دالة مريحة تستدعي أيضًا `res.send` داخليًا. أما `res.send` فلن تعالج الأشياء بصيغة JSON إلا عند التعامل مع القيم المنطقية (booleans) والكائنات (التي تشمل المصفوفات).

لذا فمن الأنسب للراحة استخدام `res.json` بدلًا من `res.send`، وما دمنا نرسل JSON فمن الأفضل أن نستخدم دالة اسمها حرفيًا «json». إنها التوليفة المثالية!

</div>

علينا أيضًا أن ننتبه إلى أن دوال الاستجابة هذه تنهي دورة الطلب والاستجابة فقط. فهي لا تنهي تنفيذ الدالة. فمثلًا إذا فعلنا هذا:

```javascript
app.use((req, res) => {
  // This works and this ends the request-response cycle
  res.send("Hello");

  // However, it does not exit the function so this will still run
  console.log('will still run!!');

  // This will then throw an error that we cannot send again after sending to the client already
  res.send("Bye");
});
```

### الوسيط (Middleware) {#middleware}

دوال الوسيط مفهوم أساسي في Express وتؤدي دورًا حاسمًا في معالجة الطلبات والاستجابات. فهي تعمل بين الطلب الوارد ومعالج المسار النهائي المقصود.

تأخذ دالة الوسيط عادةً ثلاثة وسائط (مع أن هناك واحدة سنتناولها لاحقًا لها أربعة):

- `req` - كائن الطلب، ويمثل طلب HTTP الوارد.
- `res` - كائن الاستجابة، ويمثل استجابة HTTP التي ستُرسل إلى العميل.
- `next` - الدالة التي تمرر التحكم إلى دالة الوسيط التالية في السلسلة (سنصل إلى هذا لاحقًا). وهو اختياري.

<div class="lesson-note" markdown="1">

#### عُرف التسمية {#naming-convention}

الأسماء مجرد عُرف، ويمكننا تسميتها بما نشاء، مثل `req` -> `request` و`res` -> `response` وغيرها.

</div>

يمكن لدالة الوسيط أداء مهام متنوعة، مثل:

- تعديل كائنَي الطلب أو الاستجابة (فبعض الحزم مثلًا تفعل ذلك، كإضافة خاصية جديدة في كائن الطلب، أو ضبط `res.locals` الذي يُستخدم في القوالب المصيَّرة بـ `res.render`).
- تنفيذ شيفرة إضافية (دوال وسيط للتحقق من صحة الطلب قبل الوصول إلى منطقنا الرئيسي، ودوال وسيط للمصادقة، وهكذا).
- استدعاء دالة الوسيط التالية في السلسلة.
- إنهاء دورة الطلب والاستجابة (أي لا تُستدعى أي دوال وسيط أخرى، حتى لو كان هناك المزيد في السلسلة).

لدى Express منظومة غنية، لذا ستجد على الأرجح حزمة تحل المشكلة التي تواجهها. فمثلًا، توفر بعض الحزم دوال وسيط لمعالجة المصادقة وCORS وتحديد معدل الطلبات (rate limiting) والجلسات (sessions) والتسجيل (logging) والتحقق من الصحة وغيرها! وخلال هذا الدرس (والمقرر)، سنقدّم دوال الوسيط اللازمة لبناء المشاريع في هذا المقرر، لكنك مرحَّب بك في الاستكشاف بنفسك.

#### وسيط مستوى التطبيق {#application-level-middleware}

يرتبط وسيط مستوى التطبيق (Application-level middleware) *بنسخة من Express* باستخدام `app.use` أو باستخدام دوال `app.METHOD` (مثل `app.get` و`app.post`). ينفّذ Express دوال الوسيط هذه لكل طلب وارد يطابق المسار المحدد. وإذا لم نحدد مسارًا، يضبط Express المسار افتراضيًا على `/`، فيطابق كل طلب وارد. وكما في أي دوال وسيط، لن تعمل إذا انتهت دورة الطلب والاستجابة قبل الوصول إليها. وعادةً توضع دوال الوسيط هذه في أعلى شيفرة تطبيقنا لضمان أن تعمل دائمًا أولًا.

يقدم Express عدة دوال وسيط مضمنة أساسية سنستخدمها كثيرًا في تطبيقاتنا. ومنها:

- محللات الجسم (Body parsers) (مثل `express.json` و`express.urlencoded`) - تتيح لنا تحليل جسم الطلب الوارد تحليلًا صحيحًا، لنتمكن من استخدامه عبر `req.body`.
- تقديم الملفات الثابتة (مثل `app.use(express.static('public'))`) - تقدّم دالة الوسيط هذه ملفات ثابتة مثل HTML وCSS وJavaScript والصور. ويمكننا تمرير وسيط لتحديد المجلد الذي تُقدَّم منه الملفات الثابتة.

#### وسيط مستوى الموجِّه {#router-level-middleware}

يعمل وسيط مستوى الموجِّه (Router-level middleware) بصورة مشابهة لوسيط مستوى التطبيق، لكنه يرتبط *بنسخة من موجِّه Express* باستخدام `router.use` أو دوال `router.METHOD` (مثل router.get). ولهذا لا ينفّذ Express دوال الوسيط هذه إلا عندما يطابق الطلب ذلك الموجِّه ويمر عبره.

إليك مثالًا على دالة وسيط أساسية:

```javascript
function myMiddleware(req, res, next) {
  // Perform some operations
  console.log("Middleware function called");

  // Modify the request object
  req.customProperty = "Hello from myMiddleware";

  // Call the next middleware/route handler
  next();
}

app.use(myMiddleware);
```

في هذا المثال، تسجّل دالة الوسيط رسالة، وتضيف خاصية مخصصة إلى كائن الطلب، ثم تستدعي دالة `next()` لتمرير التحكم إلى دالة الوسيط التالية أو معالج المسار. كما نسجّل دالة الوسيط باستخدام `app.use` مما يجعلها وسيط مستوى تطبيق. ويمكن لدوال الوسيط التي تلي `myMiddleware` في هذه السلسلة الآن الوصول إلى `req.customProperty` التي تحتوي على القيمة `"Hello from myMiddleware"`.

من الأمور التي ينبغي ملاحظتها أن Express ينفّذ دوال الوسيط بالترتيب الذي نعرّفها أو نسجّلها به في تطبيقنا. وهذا يعني أن تسلسل تعريف دوال الوسيط لدينا مهم، لأنه يحدد الترتيب الذي ستُستدعى به أثناء دورة الطلب والاستجابة. لذا علينا التأكد والانتباه من أن دوال الوسيط لدينا موضوعة بالترتيب الصحيح. فمثلًا، بعض الحزم لها دوال وسيط تغيّر كائن `Request`، ولذلك ينبغي وضع دوال الوسيط هذه في أعلى تطبيقنا تمامًا لنتمكن من رؤية تغييراتها في جميع دوال الوسيط الموجودة أسفلها.

وهناك أيضًا نوع خاص من دوال الوسيط يعالج الأخطاء، وسنناقشه بعد قليل.

### المتحكمات {#controllers}

كما قلنا سابقًا، المتحكمات مجرد دوال. وهي تُصنَّف أيضًا وسيطًا (على الأقل في عالم Express) تستخدمه معالجات المسارات. لكن من المهم ملاحظة أن المتحكم والوسيط مفهومان متمايزان. فالمتحكمات مكوّن رئيسي في نمط MVC (النموذج-العرض-المتحكم)، وهو منهج تصميم لتنظيم البرمجيات. أما الوسيط فهو ميزة أساسية في Express تتيح لك تشغيل شيفرة أو تعديل الطلبات أو إنهاء الدورة عند نقاط محددة في دورة الطلب والاستجابة. لذا فإننا نستخدم الوسيط في Express لتنفيذ جزء «المتحكم» من نمط MVC.

يدخل المتحكم في الصورة كلما وصل طلب إلى الخادم وطابق مسارٌ فعل HTTP المطلوب ومساره. فيحدد المسار أي متحكم ينبغي أن يعالج الطلب بناءً على سلسلة الوسيط المعرَّفة. ثم يتولى المتحكم المناسب الأمر ويؤدي الإجراءات اللازمة لتلبية الطلب. وقد يشمل ذلك جلب البيانات من النموذج، ومعالجة البيانات، واتخاذ قرارات بناءً على منطق العمل (business logic)، أو تحديث النموذج ببيانات جديدة.

وبمجرد أن ينتهي المتحكم من مهامه، يمرر البيانات المعالجة إلى العرض. ثم يصيّر العرض هذه البيانات بصيغة مناسبة لإرسالها إلى العميل. وعادةً تكون هذه HTML. ولاحقًا، حين نغطي بناء واجهات API، يمكننا أيضًا إرسال استجابات JSON مثل واجهات API التي استخدمناها من قبل، مثل Giphy API.

وتستند أعراف تسمية هذه المتحكمات عادةً إلى المسار الذي ستُرفق به، مثل مسار `GET` -> `getSomething`، ومسار `POST` -> `createSomething`، ومسار `DELETE` -> `deleteSomething`، وهكذا. ومع ذلك لا توجد قاعدة ثابتة لأن Express غير متحيّز. وسيعتمد ذلك دائمًا على أعرافك أو أعراف شخص آخر، وعلى متطلبات الدالة.

ينبغي أن يكون تطبيقك معدًّا في مكانه من الدرس السابق. وقد عرّفنا سابقًا مسارًا لـ `/authors/:authorId`، لكننا هذه المرة سنعرّف متحكمًا لذلك المسار ونربطه ببيانات عينة. ولكي ينتج المثال شيئًا، لننشئ أولًا قاعدة بيانات وهمية (mock) بدالة يمكننا استخدامها لجلب مؤلف بمعرّفه.

أنشئ الملف التالي `db.js` في جذر المشروع، وأضف الشيفرة التالية:

```javascript
// db.js

const authors = [
  { id: 1, name: "Bryan" },
  { id: 2, name: "Christian" },
  { id: 3, name: "Jason" },
];

async function getAuthorById(authorId) {
  return authors.find(author => author.id === authorId);
};

module.exports = { getAuthorById };
```

اسم الملف ومحتواه وموقعه ليست مهمة هنا. فهذه مجرد «قاعدة بيانات» ودالة استعلام وهمية سريعة لنتمكن من استدعائها في متحكم.

ثم للمتحكم، أنشئ الملف التالي `authorController.js` داخل مجلد `controllers`:

```javascript
// controllers/authorController.js

const db = require("../db");

async function getAuthorById(req, res) {
  const { authorId } = req.params;

  const author = await db.getAuthorById(Number(authorId));

  if (!author) {
    res.status(404).send("Author not found");
    return;
  }

  res.send(`Author Name: ${author.name}`);
};

module.exports = { getAuthorById };
```

في هذا المثال، دالة `getAuthorById` هي متحكم يعالج إجراءً محددًا متعلقًا بجلب مؤلف بمعرّفه. وسنستخدم هذا المتحكم باستيراده إلى الملف الذي نعرّف فيه مساراتنا، واستخدامه هكذا:

```javascript
// routes/authorRouter.js

const { Router } = require("express");
const { getAuthorById } = require('../controllers/authorController');

const authorRouter = Router();

// ... other route handlers
authorRouter.get("/:authorId", getAuthorById);
```

لنفصّل ما يحدث في هذا المتحكم:

1. يحتوي مسار الطلب على معامل مسار (`/authors/:authorId`). ويستخرج المتحكم `authorId` من `req.params`.
1. ثم يستدعي دالة استعلام قاعدة البيانات `getAuthorById` لجلب بيانات المؤلف بناءً على `authorId`.
1. إذا لم يجد المتحكم المؤلف، فإنه يرسل استجابة برمز حالة 404 والرسالة `"Author not found"`، باستخدام `res.status(404).send(...)`. ثم يعود من دالة المتحكم لتجنب استدعاء أي منطق آخر في المتحكم، لأن إرسال استجابة لا يوقف تنفيذ الدالة تلقائيًا.
1. إذا وجد المتحكم المؤلف، فإنه يرسل استجابة برمز حالة 200 مع النص الذي يعرض اسم المؤلف باستخدام `res.send(...)`.

بسيط جدًا، أليس كذلك؟

### معالجة الأخطاء {#handling-errors}

عند بناء تطبيقات متينة، من الضروري معالجة الأخطاء بسلاسة داخل تطبيقنا. فتنفيذ معالجة أخطاء سليمة يتيح لك تقديم استجابات أخطاء ذات معنى للعميل ومنع تعطل تطبيقك بصورة غير متوقعة. وكما نعلم، قد تحدث أخطاء أثناء العمليات غير المتزامنة، ونحن لا نعالج ذلك فعليًا في مقاطع الشيفرة السابقة. لنرَ ما يمكننا فعله للتعامل مع هذه الاحتمالات.

#### try/catch {#trycatch}

باستخدام الشيفرة نفسها من قبل، يمكننا معالجة الأخطاء سريعًا بتغليف منطق متحكمنا في كتلة `try/catch`.

```javascript
async function getAuthorById(req, res) {
  const { authorId } = req.params;

  try {
    const author = await db.getAuthorById(Number(authorId));

    if (!author) {
      res.status(404).send("Author not found");
      return;
    }

    res.send(`Author Name: ${author.name}`);
  } catch (error) {
    console.error("Error retrieving author:", error);
    res.status(500).send("Internal Server Error");

    // or we can call next(error) instead of sending a response here
    // Using `next(error)` however will only render an error page in the express' default view and respond with the whole html to the client.
    // So we will need to create a special type of middleware function if we want a different response and we will get to that... next.
  }
};
```

ماذا لو كانت لدينا دوال وسيط غير متزامنة كثيرة وكثير منها يرد بالطريقة نفسها مع اختلاف أشياء مثل رموز الحالة ورسائل الاستجابة؟ بدلًا من `try/catch` في كل دالة وسيط، يلتقط Express تلقائيًا أي أخطاء تُطرح ويستدعي `next(error)`، الذي سيمرر التحكم إلى «دالة وسيط الأخطاء» الخاصة، أي أننا لن نحتاج إلى الالتقاط والمعالجة في المتحكم الأصلي نفسه.

#### وسيط معالج الأخطاء {#error-handler-middleware}

تعالج دالة وسيط معالج الأخطاء جميع الأخطاء في تطبيقنا التي تنحدر من دوال وسيط أخرى. ونريد وضع دالة وسيط الأخطاء هذه في نهاية شيفرة التطبيق تمامًا لضمان أنها آخر دالة وسيط تُنفَّذ وأنها لا تعالج إلا الأخطاء المتدفقة من دوال الوسيط السابقة لها.

أضف الشيفرة التالية في `app.js` في نهاية جميع دوال الوسيط في تطبيقنا:

```javascript
// Every thrown error in the application or the previous middleware function calling `next` with an error as an argument will eventually go to this middleware function
app.use((err, req, res, next) => {
  console.error(err);
  res.status(500).send(err);
});
```

لكن لاحظ أن هذه دالة وسيط تتطلب *أربعة معاملات* يجب أن نوفرها حتى لو لم تُستخدم. فإذا استبعدنا أحد المعاملات مثلًا، فلن يُعرَف على أنها دالة وسيط أخطاء. يمكنك تجربة ذلك بنفسك ;)

هذه حالة غريبة يجب فيها أن يكون كائن الخطأ *هو* المعامل الأول في دالة الردّ.

تعالج دالة الوسيط هذه *الأخطاء المطروحة* في دوال وسيط أخرى أو أي شيء ترسله دالة وسيط سابقة باستخدام دالة `next` (مثل `next(err)`).

فالطريقة التي يميّز بها Express دالة الوسيط هذه هي مرة أخرى إضافة *أربعة معاملات*، دون نقص أي واحد منها. أما دالة وسيط المسار أو دالة الوسيط التي لها *أقل من أربعة معاملات* فستُعدّ دائمًا دالة وسيط طلب بدلًا من دالة وسيط الأخطاء هذه، حتى لو وضعناها أخيرًا.

```javascript
app.use((req, res, next) => {
  throw new Error("OH NO!");
  // or next(new Error("OH NO!"));
});

app.use((err, req, res, next) => {
  console.error(err);
  // You will see an OH NO! in the page, with a status code of 500 that can be seen in the network tab of the dev tools
  res.status(500).send(err.message);
});
```

#### إنشاء أخطاء مخصصة {#creating-custom-errors}

مع الحلول أعلاه، لا تستطيع دالة وسيط الأخطاء حقًا إلا الرد برمز الحالة `500` أيًّا كان الخطأ. لكن ماذا لو أردنا فعلًا إرسال `404`؟ من الطرائق الشائعة لفعل ذلك إنشاء خطئنا المخصص بتوسيع كائن Error.

أنشئ الملف التالي `CustomNotFoundError.js` داخل مجلد `errors`:

```javascript
// errors/CustomNotFoundError.js

class CustomNotFoundError extends Error {
  constructor(message) {
    super(message);
    this.statusCode = 404;
    // So the error is neat when stringified. NotFoundError: message instead of Error: message
    this.name = "NotFoundError";
  }
}

module.exports = CustomNotFoundError;
```

يمكننا بعد ذلك استخدام صنف الخطأ المخصص هذا وإعادة هيكلة النسخة السابقة من `getAuthorById` هكذا:

```javascript
const CustomNotFoundError = require("../errors/CustomNotFoundError");

const getAuthorById = async (req, res) => {
  const { authorId } = req.params;

  const author = await db.getAuthorById(Number(authorId));

  if (!author) {
    throw new CustomNotFoundError("Author not found");
  }

  res.send(`Author Name: ${author.name}`);
};
```

ولأن Express سيلتقط تلقائيًا أي أخطاء تُطرح في دالة الوسيط غير المتزامنة، فلا نحتاج إلى إرسال استجابة خطأ داخل هذه الدالة بل نطرح خطأً فقط. يستدعي Express `next()` مع تمرير الخطأ الملتقَط وسيطًا، مما يمرر التحكم إلى معالج الأخطاء المخصص لدينا!

وسينتهي به الأمر في دالة وسيط الأخطاء التي يمكننا فيها أيضًا التعديل:

```javascript
app.use((err, req, res, next) => {
  console.error(err);
  // We can now specify the `err.statusCode` that exists in our custom error class and if it does not exist it's probably an internal server error
  res.status(err.statusCode || 500).send(err.message);
});
```

هذا نمط مفيد، ويمكننا إنشاء المزيد من أصناف الأخطاء المخصصة لحالات استخدام مختلفة عند الحاجة.

#### ما هي دالة next {#what-is-the-next-function}

استخدمنا دالة `next` عدة مرات الآن. لكن ما هي بالضبط؟ حسنًا، ببساطة، تُستخدم لتمرير التحكم إلى دالة الوسيط التالية في دورة الطلب والاستجابة في التطبيق. ولنعطِ مثالًا:

```javascript
function middleware1(req, res, next) {
  console.log("Middleware 1");
  next(); // Pass control to the next middleware
};

function middleware2(req, res, next) {
  console.log("Middleware 2");
  res.send("Response from Middleware 2");
  // request-response cycle ends here
};

function middleware3(req, res, next) {
  console.log("Middleware 3");
  res.send("Response from Middleware 3");
};

app.use(middleware1);
app.use(middleware2);
app.use(middleware3);
// will log `Middleware 1` -> `Middleware 2` and send a response with the text "Response from Middleware 2"
```

لدينا هنا `middleware1` و`middleware2` و`middleware3`. تستدعي `middleware1` دالة `next`، ولأننا لم نرسل استجابة بعد، نمرر التحكم إلى دالة الوسيط التالية - `middleware2` (كما يدل ترتيب استدعاءات `app.use`). وفي `middleware2` نرسل استجابة تنهي دورة الطلب والاستجابة. ولأنها انتهت، فإن دالة الوسيط الثالثة (`middleware3`) لا تعمل. لكن لو لم نستدعِ دالة `next` في `middleware1` بطريقة ما، فهل تعرف ماذا سيحدث؟ ربما تمرّ على [خادم TOP على Discord](https://discord.gg/fbFCkYabZB) وتخبرنا برأيك!

وكما ناقشنا سابقًا في ما يخص استدعاء دالة `next`، لدينا الوسائط التالية التي يمكننا تمريرها إليها:

1. دون وسيط `next()` - تمرر التحكم إلى دالة الوسيط التالية. بسيط ومباشر جدًا.
1. مع وسيط خطأ `next(new Error(...))` - تمرر التحكم مباشرة إلى دالة وسيط الأخطاء.
1. مع السلسلة `next('route')` - تمرر التحكم إلى معالج المسار التالي ذي المسار المطابق نفسه (إن وُجد). وهذا لا يعمل إلا مع `app.METHOD` أو `router.METHOD`. ومن المحتمل أيضًا أن يماثل استدعاء `next` دون وسيط.
1. مع السلسلة `next('router')` - تتخطى جميع دوال الوسيط المرتبطة بنسخة الموجِّه المحددة وتمرر التحكم عائدًا إلى خارج نسخة الموجِّه. وفي الأساس نخرج من الموجِّه ونعود إلى الموجِّه الأب، مثل `app` (نعم، تطبيق Express أيضًا مجرد موجِّه في الخلفية).

ومن بين الأربعة، سنستخدم على الأرجح الأولين فقط، ما لم تكن لدينا حاجة محددة جدًا تتطلب الاثنين الآخرين.

### تجميع ما تعلمناه {#consolidating-what-weve-learned}

فيما يلي بنية المجلدات التي ستنتهي بها إذا كنتَ تبرمج معنا:

```text
express-app/
├─ errors/
│  ├─ CustomNotFoundError.js
├─ controllers/
│  ├─ authorController.js
├─ routes/
│  ├─ authorRouter.js
│  ├─ ... other routers
├─ app.js
├─ db.js
```

وكتمرين، لا تتردد في إنشاء المزيد من بيانات العينة في ملف `db.js` لدينا ومتحكمات للمسارات الأخرى التي أنشأناها سابقًا.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. ستساعدك هذه المقالة [Express Middlewares, Demystified](https://medium.com/@viral_shah/express-middlewares-demystified-f0c2c37ea6a1) (بالإنجليزية) التي كتبها Viral Shah على فهم كيفية عمل الوسيط بعمق أكبر. وتشجعك المقالة أيضًا على قراءة الشيفرة المصدرية لـ Express، وهو ما يمكنك فعله على الأرجح الآن.

   <div class="lesson-note" markdown="1">

   #### المعالجات غير المتزامنة {#asynchronous-handlers}

   أثناء قراءة المقالة المرفقة أعلاه، قد تلاحظ هذه الفقرة:

   >— لم يُبنَ Express لينتظر (await) المعالجات أو يعالج الوعود المُعادة. ومن ثم، عندما تكون دالة المعالج دالة async، فإنها تعيد وعدًا. وحين نطرح خطأً، فإننا ببساطة نرفض ذلك الوعد. لذا فإن الطريقة الوحيدة لتمرير خطأ هي عبر دالة ‘next(err)’

   اعتبارًا من الإصدار الحالي من Express (v5)، أصبحت معالجات المسارات غير المتزامنة مدعومة أصلًا. يُرجى ملاحظة أن هذه المقالة قديمة في هذا الشأن.

   </div>

1. شاهد هذا [الدرس المرئي القصير عن نمط MVC](https://www.youtube.com/watch?v=Cgvopu9zg8Y) (بالإنجليزية) مدته 10 دقائق. ليس فيه الكثير سوى تجميع ما تعرفه بالفعل.

</div>

### مصادر إضافية {#additional-resources}

يحتوي هذا القسم على روابط مفيدة لمحتوى ذي صلة. وهو غير إلزامي، فاعتبره مكمّلًا.

- [توثيق Express عن استخدام الوسيط](https://expressjs.com/en/guide/using-middleware.html) (بالإنجليزية) قصير ويحتوي على المعلومات نفسها، لكن فيه أمثلة أكثر يمكنك تجربتها.
