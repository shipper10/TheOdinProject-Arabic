### مقدمة {#introduction}

في الدرس السابق، فككنا تطبيق Express أساسيًا ورحلة الطلب عبره. لكننا في تطبيق حقيقي سنرغب في معالجة أنواع كثيرة مختلفة من الطلبات لأغراض مختلفة.

المسارات (routes) في جوهرها تطابق فعل HTTP للطلب (مثل GET أو POST) ومسار URL مع المجموعة المناسبة من دوال الوسيط (middleware) - أي المتحكمات (controllers). وسنستكشف المتحكمات والوسيط بمزيد من التفصيل في الدرس التالي. أما الآن، فلنغص في كيفية استخدام المسارات.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- صِف كيف تُعرَّف المسارات.
- اشرح معاملات المسار (route parameters) ومعاملات الاستعلام (query parameters).
- أعدّ موجِّهات (routers) جديدة على مسار.

### تشريح المسار {#the-anatomy-of-a-route}

لنعد إلى مسارنا الوحيد من تطبيق Express الأساسي السابق.

```javascript
app.get("/", (req, res) => res.send("Hello, world!"));
```

`app.get("/" ...` تخبرنا أن هذا المسار سيطابق أي طلبات GET تمر عبر موجّه `app` (وهو خادمنا كله!) إلى المسار `/`. أما لو كان لدينا ما يلي:

```javascript
app.post("/messages", (req, res) => res.send("This is where you can see any messages."));
```

فهذا سيخبرنا أن المسار يطابق أي طلبات POST إلى المسار `/messages` في `app` لدينا. ولو أرسلتَ طلب GET إلى المسار `/messages`، فلن يطابق هذا المسار. ولكل فعل HTTP دالة مسار خاصة به في Express، ويمكنك أيضًا استخدام [app.all()](https://expressjs.com/en/5x/api/application/#appall) (بالإنجليزية) لجعل المسار يطابق جميع الأفعال.

<div class="lesson-note" markdown="1">

#### أفعال HTTP {#http-verbs}

[هناك أفعال HTTP كثيرة](https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods) (بالإنجليزية)، لكننا سنستخدم في الغالب الآن GET (تُستخدم لجلب البيانات من الخادم فقط) وPOST (تُستخدم لإرسال البيانات إلى الخادم، مثل النماذج). ولاحقًا، حين نغطي واجهات REST API، ستصادف غالبًا أيضًا أفعالًا مثل PUT وDELETE.

</div>

### المسارات (Paths) {#paths}

الوسيط الأول الذي نمرره إلى المسار هو المسار المطلوب مطابقته، ويمكن أن يكون سلسلة نصية أو تعبيرًا نمطيًا (regular expression). فـ `/messages` يطابق ذلك تمامًا، بينما `/messages/all` لا يطابق إلا إذا كان المسار `/messages/all` (وليس `/messages` ولا `/messages/new`).

ومع المسارات النصية، يمكننا أيضًا استخدام `{}` لجعل الأحرف اختيارية. فمثلًا:

```javascript
// Matches both /message and /messages
"/message{s}"

// Matches both / and /messages
"/{messages}"

// Matches both /foo/baz and /foo/bar/baz
"/foo{/bar}/baz"
```

وباستخدام `*` («splat» أو «حرف بدل» wildcard)، يمكننا مطابقة أي عدد من أي أحرف. [يجب دائمًا أن يتبع الـ splat في مسارات Express اسمٌ](https://expressjs.com/en/5x/guide/routing/#wildcards) (بالإنجليزية).

ومن حالات الاستخدام الشائعة للـ splat أن يكون مسارًا شاملًا لكل المسارات الأخرى غير المطابقة، مثلًا لمعالجة خطأ 404 المخصصة.

```javascript
// Matches / and /odin as well as /sdds8fjsdifhj98sdfh
"/{*splat}"
```

<div class="lesson-note lesson-note--warning" markdown="1">

#### الترتيب مهم! {#order-matters}

ستُعدّ مساراتك في خادمك بالترتيب الذي عُرّفت به.

```javascript
app.get("/{*splat}", (req, res) => {
  res.send("/{*splat} is a great way to catch all otherwise unmatched paths, e.g. for custom 404 error handling.");
});
app.get("/messages", (req, res) => {
  res.send("This route will not be reached because the previous route's path matches first.");
});
```

لكي يطابق طلب `GET /messages` لدينا المسار `/messages`، سنحتاج إلى عكس ترتيب تعريف مساراتنا. وبفعل ذلك سنمنعه من الوصول إلى المسار `/{*splat}`، لأنه سيطابق المسار `/messages` أولًا.

</div>

#### معاملات المسار {#route-parameters}

ماذا لو أردنا أن يكون لدينا مسار لجميع الرسائل لأي اسم مستخدم، مثلًا `/odin/messages` أو `/thor/messages`، أو حتى `/theodinproject79687378/messages`؟ تمامًا كما في React Router، يمكننا استخدام `route parameters` (معاملات المسار)، ويمكن أن يحتوي المسار على عدد ما نحتاجه من هذه المعاملات.

للدلالة على معامل مسار، نبدأ المقطع بـ `:` يليه اسم المعامل (الذي لا يمكن أن يتكون إلا من أحرف وأرقام حساسة لحالة الأحرف، أو `_`). وأيًّا كان الاسم الذي نطلقه على معامل المسار، سيملأ Express تلقائيًا كائن `req.params` في أي من دوال الوسيط التالية بالقيمة التي مرّرها المسار إلى المعامل، مستخدمًا اسم المعامل مفتاحًا لها.

```javascript
/**
 * GET /odin/messages will have this log
 * { username: "odin" }
 *
 * GET /theodinproject79687378/messages would instead log
 * { username: "theodinproject79687378" }
 */
app.get("/:username/messages", (req, res) => {
  console.log(req.params);
  res.end();
});

/**
 * GET /odin/messages/79687378 will have this log
 * { username: "odin", messageId: "79687378" }
 */
app.get("/:username/messages/:messageId", (req, res) => {
  console.log(req.params);
  res.end();
});
```

الآن يمكننا بسهولة استخراج القيم من مسار الطلب لاستخدامها داخل سلسلة الوسيط لدينا!

#### معاملات الاستعلام {#query-parameters}

معاملات الاستعلام جزء فريد واختياري من عنوان URL يظهر في نهايته. تدل علامة `?` على بداية معاملات الاستعلام، وكل استعلام زوج مفتاح وقيمة بالصيغة `key=value`، ويُفصل بين الاستعلامات بالرمز `&`. وهي مميزة لأنها لا تُعدّ في الواقع جزءًا من المسار نفسه، بل هي أشبه بوسائط يمكننا تمريرها إلى مسار معين.

فمثلًا، `/odin/messages?sort=date&direction=ascending` سيظل يطابق المسار ذا الصيغة `/:username/messages`، لكن يمكننا الوصول إلى زوجَي المفتاح والقيمة `sort=date` و`direction=ascending` داخل سلسلة الوسيط.

يحلل Express تلقائيًا أي معاملات استعلام في الطلب ويملأ كائن `req.query` بأي أزواج مفتاح وقيمة يجدها. وإذا تكررت أي مفاتيح، فسيضع Express جميع قيم ذلك المفتاح في مصفوفة.

```javascript
/**
 * GET /odin/messages?sort=date&direction=ascending will log
 * Params: { username: "odin" }
 * Query: { sort: "date", direction: "ascending" }
 *
 * GET /odin/messages?sort=date&sort=likes&direction=ascending will log
 * Params: { username: "odin" }
 * Query: { sort: ["date", "likes"], direction: "ascending" }
 */
app.get("/:username/messages", (req, res) => {
  console.log("Params:", req.params);
  console.log("Query:", req.query);
  res.end();
});
```

ربما رأيتَ هذا بالفعل في مواقع مثل YouTube. فكل فيديو على YouTube له رمز، ولمشاهدة ذلك الفيديو تنتقل إلى `https://www.youtube.com/watch`، مع تمرير رمز الفيديو معاملَ استعلام بالمفتاح `v`. بل يمكنك حتى تحديد الثانية التي ينبغي أن يبدأ عندها الفيديو بالمفتاح `t`. فإضافة `?v=xm3YgoEiEDc&t=424s` ستكون [طلب `/watch` من YouTube للفيديو `xm3YgoEiEDc` بدءًا من الثانية `424`](https://www.youtube.com/watch?v=xm3YgoEiEDc&t=424s) (بالإنجليزية).

### الموجِّهات (Routers) {#routers}

حتى الآن لم نستخدم مسارات كثيرة، وكل المسارات التي عرضناها كانت مرتبطة بـ `app`، أي خادمنا نفسه. وفي تطبيق حقيقي فيه مسارات كثيرة، سنرغب على الأرجح في تنظيم مساراتنا في مجموعات واستخراج كل مجموعة إلى ملفها الخاص. وبعد ذلك يمكننا أيضًا كتابة أشياء تؤثر في المسارات الموجودة في ذلك الملف فقط دون غيرها بسهولة أكبر.

لنفترض أننا نبني تطبيق مكتبة ونريد صفحات تتعامل مع الكتب وصفحات تتعامل مع المؤلفين. وهذا فوق الصفحة الرئيسية وأي صفحات متنوعة أخرى مثل «about» أو «contact».

قد نريد أن يعالج خادمنا المسارات التالية:

```text
GET /
GET /about
GET /contact
POST /contact

GET /books
GET /books/:bookId
GET /books/:bookId/reserve
POST /books/:bookId/reserve

GET /authors
GET /authors/:authorId
```

سيكون جميلًا لو استطعنا استخراج مجموعات المسارات إلى ملفاتها الخاصة، ويمكننا فعل ذلك باستخدام الموجِّهات! وبالعودة إلى تطبيق Express الأساسي السابق، لنضف بعض الموجِّهات لمعالجة كل مجموعة من مجموعات مساراتنا.

سنحتاج أولًا إلى موجِّه، يمكننا وضعه في مجلد جديد اسمه `routes`. فمثلًا، `routes/authorRouter.js`:

```javascript
// routes/authorRouter.js
const { Router } = require("express");

const authorRouter = Router();

authorRouter.get("/", (req, res) => res.send("All authors"));
authorRouter.get("/:authorId", (req, res) => {
  const { authorId } = req.params;
  res.send(`Author ID: ${authorId}`);
});

module.exports = authorRouter;
```

في ما سبق، نفكّك كائن Express (destructure) للحصول على دالة Router ونستخدمها لإنشاء `authorRouter` لدينا. ويمكننا استخدام دالتَي `.get` أو `.post` نفسيهما على هذا الموجِّه بدلًا من كائن الخادم كله، أي أنه يمكننا كتابة مسارات ووسيط محصورة في نطاق هذا الموجِّه (وسنتعمق في ذلك في الدرس التالي). وبما أننا سنجعل هذا الموجِّه قابلًا للاستخدام فقط للمسارات التي تبدأ بـ `/authors`، فلا حاجة إلى أن تتضمنها مساراتنا هنا. بل هي *تمتد* من المسار الأب (فلا نريد أن يطابق مسارنا `/authors/authors/:authorId`).

أنشئ الموجِّهين الآخرين لمجموعتي المسارات الأخريين - `routes/bookRouter.js` و`routes/indexRouter.js`! ولا يحتاج الوسيط فيهما إلى فعل الكثير، فقط أرسل شيئًا فريدًا لكل مسار حتى تعرف أي مسار يجري مطابقته.

وبعد أن تنشئ الموجِّهين الآخرين، لنضفهما إلى خادمنا في `app.js`:

```javascript
// app.js
const express = require("express");
const app = express();
const authorRouter = require("./routes/authorRouter");
const bookRouter = require("./routes/bookRouter");
const indexRouter = require("./routes/indexRouter");

app.use("/authors", authorRouter);
app.use("/books", bookRouter);
app.use("/", indexRouter);

const PORT = 3000;
app.listen(PORT, (error) => {
  if (error) {
    throw error;
  }
  console.log(`My first Express app - listening on port ${PORT}!`);
});
```

نحدد أن أي طلبات تبدأ مساراتها بـ `/authors` ستُمرَّر عبر `authorRouter` لمطابقة المسارات. وإذا بدأ طلبنا بـ `/books`، فسيتخطى مسارات المؤلفين هذه ثم يتحقق من المسارات في `bookRouter` بدلًا من ذلك. وأي طلبات أخرى لا تبدأ بأي منهما ستمر عبر `indexRouter`.

ولاختبار هذه المسارات، استخدم [Postman](https://www.postman.com/downloads/) (بالإنجليزية) الذي سيتيح لك إرسال طلبات `GET` و`POST` دون المتصفح (فلا يمكننا إرسال طلبات `POST` من شريط عنوان المتصفح).

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اقرأ [مرجع Express التمهيدي عن التوجيه (Routing)](https://expressjs.com/en/guide/routing.html) (بالإنجليزية) للحصول على نظرة عامة على مواضيع هذا الدرس. وتذكّر الرجوع إلى [توثيق Express](https://expressjs.com/en/api.html) (بالإنجليزية) لمزيد من المعلومات عن دوال محددة.

</div>

### مصادر إضافية {#additional-resources}

يحتوي هذا القسم على روابط مفيدة لمحتوى ذي صلة. وهو غير إلزامي، فاعتبره مكمّلًا.

- يقدّم هذا الفيديو عن [مسارات Express](https://youtu.be/0Hu27PoloYw?si=LZ8wQkOTP-e50Zvi) (بالإنجليزية) نظرة شاملة على مسارات Express.
