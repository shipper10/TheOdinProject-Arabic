### مقدمة {#introduction}

في هذا الدرس سنتعمق في النماذج (forms) وكيفية إدارتها باستخدام Express. وسنستكشف طرائق تأمين تطبيقات Node.js / Express لديك باستخدام `express-validator` للتحقق من الصحة والتعقيم (sanitization). إن فهم معالجة النماذج بصورة سليمة أمر بالغ الأهمية للحفاظ على سلامة البيانات وحماية تطبيقات الويب لديك من المخاطر الأمنية.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- فهم عناصر نماذج HTML وإجراءاتها.
- استخدام `express-validator` للتحقق من الصحة والتعقيم.
- أفضل الممارسات في تصميم النماذج وسلامة البيانات.

### نظرة عامة على نماذج HTML {#html-forms-overview}

أولًا، تذكير موجز بـ HTML الفعلية.

لننشئ نموذج HTML بسيطًا، فيه حقل نصي واحد لجمع الاسم الكامل، وعنصر label المرتبط به.

ستبدو بنية HTML كما يلي تقريبًا:

```html
<form action="/create" method="POST">
  <label for="fullName">Full Name:</label>
  <input placeholder="John Doe" type="text" name="fullName" id="fullName">
  <button type="submit">Submit</button>
</form>
```

لدينا عنصر نموذج HTML نفسه، مع action يشير إلى مورد ما على خادمنا، وmethod محددة. لاحظ أن method تقابل فعل HTTP، وهو عادةً إما `GET` أو `POST`.

يتكون النموذج من حقل نصي مع label مرتبطة به وزر إرسال.

تؤدي سمة `name` الخاصة بحقل الإدخال دورًا رئيسيًا، لأنها تحدد كيف سيُعرَّف حقلنا في بيانات النموذج المرسلة إلى خادمنا. وهذا مهم بصورة خاصة عند معالجة إرسال النماذج في الواجهة الخلفية.

ثم يتيح الزر `type="submit"` للمستخدم رفع البيانات المُدخلة إلى الخادم.

تحدد سمات `form` كيفية التواصل مع الخادم:

- `action`: المورد/عنوان URL الذي تُرسَل إليه البيانات للمعالجة عند إرسال النموذج. وإذا لم تُضبط أو كانت سلسلة فارغة، فسيُرسَل النموذج إلى عنوان URL للصفحة الحالية
- `method`: تحدد فعل HTTP المراد استخدامه (`POST` أو `GET`).

يُعدّ `POST` أكثر أمانًا عمومًا لأنه يُبقي المعلومات الحساسة خارج عنوان URL، مما يعني أنها لن تظهر في سجلات الخادم، وهو الخيار القياسي لإنشاء البيانات أو تحديثها على جانب الخادم. أما `GET` فهو للنماذج التي لا تعدّل البيانات، مثل نماذج البحث، أو عندما تريد أن يكون إرسال النموذج قابلًا للإضافة إلى المفضلة أو المشاركة عبر عنوان URL. وتُرسَل بيانات النموذج هنا على هيئة سلسلة استعلام (query string) ضمن عنوان URL للطلب.

#### عملية معالجة النموذج {#form-handling-process}

سيشير `action` الخاص بالنموذج إلى نقطة نهاية (endpoint) ما على خادمنا، مما يتيح لمتحكمنا معالجة الطلب. ثم يتواصل المتحكم مع قاعدة البيانات لمعالجة البيانات.

بعد ذلك ننشئ عرضًا جديدًا أو محدَّثًا باستجابة المتحكم ونعيد توجيه العميل. ويُعرف هذا بنمط التصميم [Post/Redirect/Get (PRG)](https://en.wikipedia.org/wiki/Post/Redirect/Get) (بالإنجليزية) الذي يساعد في منع طلبات `POST` المكررة.

### التحقق من الصحة والتعقيم {#validation-and-sanitization}

قبل إرسال البيانات من نموذج إلى خادمنا، ينبغي أن نفكر في خطوتين مهمتين:

- *التحقق من الصحة* (Validation) يضمن أن مُدخل المستخدم يستوفي المعايير المحددة (مثل الحقول المطلوبة والصيغة الصحيحة).
- *التعقيم* (Sanitization) ينظّف مُدخل المستخدم لمنع معالجة بيانات خبيثة، بإزالة الأحرف التي قد تكون خبيثة أو ترميزها.

لا يتعين علينا دائمًا تعقيم البيانات فور استلامها - ففي بعض الأحيان يكون من المنطقي تعقيمها قبل استخدامها مباشرة بدلًا من ذلك.

سنستخدم مكتبة اسمها `express-validator` لتساعدنا في كليهما. ومع أنها تجعل هاتين العمليتين أبسط كثيرًا، فمن المهم فهم المفاهيم الكامنة وراء هاتين العمليتين.

<div class="lesson-note" markdown="1">

#### تعريف التعقيم {#sanitization-definition}

سترى أحيانًا مصطلح «التعقيم» (sanitization) مستخدمًا بمعنى أضيق بكثير، يقتصر على إزالة الأحرف من البيانات الواردة، لتمييزه عن «الترميز» (encoding) الذي هو استبدال أحرف معينة. وأحيانًا يُستخدم بصورة أوسع للإشارة إلى العملية بأكملها المتمثلة في تغيير البيانات الواردة بأي شكل، وتشمل إزالة الأحرف وترميزها معًا. وهكذا سنستخدم المصطلح في محتوانا الخاص في هذا الدرس.

</div>

#### تثبيت express-validator {#installing-express-validator}

نبدأ كالمعتاد بتثبيت الحزمة الصحيحة في المجلد *الجذر* لمشروعنا.

```bash
npm install express-validator
```

وللبدء في استخدام الحزمة، نحتاج أولًا إلى استيرادها بـ `require` في مشروعنا

```javascript
const { body, validationResult } = require("express-validator");
```

تأتي `express-validator` مع دوال كثيرة لكل عملية نماذج يمكنك التفكير فيها تقريبًا، لكننا في هذا الدرس سنلتزم بـ `body()` و`validationResult()`.

### فهم دالة body() {#understanding-the-body-function}

تتيح لك دالة `body()` تحديد الحقول في جسم الطلب التي ينبغي التحقق من صحتها وتعقيمها، وكذلك كيفية معالجتها.

```javascript
[
  body("birthdate", "Must be a valid date.")
    .optional({ values: "falsy" })
    .isISO8601() // Enforce a YYYY-MM-DD format.
];
```

يحدد هذا المثال حقل `birthdate` اختياريًا، لكنه يفرض مع ذلك صيغة التاريخ ISO8601 على المُدخلات. وذلك لأن `{ values: "falsy" }` تعني أن القيم التي ليست `undefined` أو `null` أو `false` أو `0` أو السلاسل الفارغة `""` ستظل يُتحقق منها.

### تسلسل عمليات التحقق {#chaining-validations}

يمكنك أيضًا ربط عدة دوال تحقق تسلسليًا (chaining)، مع رسائل خطأ فريدة إذا فشلت الفحوص.

```javascript
[
  body("name")
    .trim()
    .notEmpty()
    .withMessage("Name can not be empty.")
    .isAlpha()
    .withMessage("Name must only contain alphabet letters."),  
];
```

يضمن هذا أن `name` ليس موجودًا ومقتطعًا (trimmed) فحسب، بل لا يحتوي إلا على أحرف أبجدية.

### تهريب مُدخلات المستخدم {#escaping-user-input}

قد ينجح هذا مع المخرجات التي نعرف أنها لن تحتوي على أحرف خاصة، مثل الأسماء أو الأعمار، لكن علينا أيضًا أن نراعي الحالات التي تسمح بتلك الأحرف. فمثلًا، عند كتابة وصف «نبذة عني»، ماذا سيحدث إذا قرر العميل حقن شيفرة JavaScript بدلًا من ذلك؟

```ejs
<div>
  About Me: <%- description %>!
</div>

// The client then inputs the following as their page's About Me:
<script>alert("Hacked!");</script>
```

وعندما لا يكون المُخرَج مهرَّبًا (unescaped)، سيُصيَّر هذا إلى HTML هكذا:

```html
<div>
  About Me: <script>alert("Hacked!");</script>!
</div>
```

ولمنع [هجوم البرمجة النصية عبر المواقع (XSS)](https://en.wikipedia.org/wiki/Cross-site_scripting) (بالإنجليزية) هذا، يمكننا *تهريب* المُخرَج (escape) (وقد ترى هذا يُسمى أيضًا *الترميز* encoding). يستبدل HTML المهرَّبة الأحرف الخاصة، مثل `<`، بكيانات HTML المقابلة لها، وهي في هذه الحالة `&lt;`. وفي EJS، يمكننا تهريب المُخرَج باستخدام `<%= %>`.

```ejs
<div>
  About Me: <%= username %>!
</div>

// The escaped output is now rendered harmless:
// About Me: &lt;script&gt;alert(&quot;Hacked!&quot;);&lt;/script&gt;!
```

فلماذا لا نهرّب البيانات عند استلامها بإضافة .escape() إلى نهاية سلسلة التحقق body() لدينا بدلًا من ذلك؟ «الأحرف الخطرة» لا تكون خطرة إلا عند نقطة الاستخدام، وفي سياقات معينة فقط. فما هو «خطر» على HTML قد لا يكون خطرًا على SQL والعكس صحيح، ولن تشكل مخاطر حتى تُستخدم في تلك السياقات.

وأيضًا، إذا كانت لدينا بيانات فيها كيانات HTML بعد تهريبها، ثم استخدمنا مخرجات مهرَّبة مع (`<%= %>`)، فلن تتحول `&lt;` إلى `<` بل ستُخرَج حرفيًا بوصفها النص `&lt;`. وسيكون علينا إما إلغاء تهريبها ثم إعادة تهريبها عبر مخرجات مهرَّبة، أو ينتهي بنا الأمر إلى استخدام مخرجات غير مهرَّبة (`<%- %>`)، وهي، مثل استخدام `.innerHTML`، غير مرغوبة كما هو موضح أعلاه.

### نتائج التحقق {#validation-results}

بمجرد تطبيق قواعد التحقق، يمكنك استخدام `validationResult` لمعالجة أي أخطاء تحقق:

```javascript
const controller = (req, res, next) => {
  const errors = validationResult(req);
  if (!errors.isEmpty()) {
    return res.status(400).render("index", {
      errors: errors.array(),
    });
  }

  // do stuff if successful
  res.redirect("/success");
};
```

يتحقق هذا الإعداد من أي فحوص تحقق فاشلة، وإذا وُجدت أي منها (مصفوفة الأخطاء ليست فارغة)، يرسل الخادم [رمز الحالة 400](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/400) (بالإنجليزية)، مع أي أخطاء قد تكون موجودة، إلى عرض `index` لدينا. وإلا فإننا نُعاد توجيهنا إلى المسار `/success` في موجِّهنا.

### النماذج ومسارات Express {#forms-and-express-routes}

آخر ما ينبغي تغطيته هو كيفية معالجة المسارات في Express. فبعد كل شيء، يحتاج نموذجنا إلى مكان يرسل إليه البيانات.

```javascript
exports.userUpdateGet = (req, res, next) => {};
exports.userUpdatePost = (req, res, next) => {};
```

داخل موجِّهنا، يمكننا بعد ذلك تعيين مسارات تقابل دوال المتحكم:

```javascript
const { Router } = require("express");
const usersRouter = Router();
const usersController = require("../controllers/usersController");

// User update routes
usersRouter.get("/:id/update", usersController.userUpdateGet);
usersRouter.post("/:id/update", usersController.userUpdatePost);

module.exports = usersRouter;
```

وفي نموذجنا، سيبدو action كما يلي تقريبًا:

```ejs
<!-- Example using EJS with POST to submit an update to our Express server. -->
<form action="/users/<%= user.userId %>/update" method="POST"></form>
```

`/users/:id/update` هو *نقطة نهاية* أنشأناها على خادم Express لدينا.

### جمع كل شيء معًا {#putting-it-together}

لننشئ تطبيق Express سريعًا لإيضاح كيف يرسل العملاء البيانات إلى الخوادم عبر النماذج.

أعدّ تطبيق Express جديدًا مع قوالب EJS:

```bash
npm init -y
npm install express ejs express-validator
```

أنشئ مجلدات لـ `routes` و`views` و`controllers` و`storages`، وملف `app.js`:

```javascript
// app.js
const express = require("express");
const app = express();
const path = require("node:path");
const usersRouter = require("./routes/usersRouter");

app.set("views", path.join(__dirname, "views"));
app.set("view engine", "ejs");
app.use(express.urlencoded({ extended: true }));
app.use("/", usersRouter);

const PORT = process.env.PORT || 3000;
app.listen(PORT, (error) => {
  if (error) {
    throw error;
  }
  console.log(`Express app listening on port ${PORT}!`);
});
```

ستستخدم معظم النماذج البسيطة ترويسة HTTP التالية `Content-Type: application/x-www-form-urlencoded` عند إرسال البيانات إلى الخادم. لكن Express لا يستطيع تحليل تلك البيانات أصلًا. ويمكننا استخدام دالة الوسيط `express.urlencoded()` لتتولى ذلك عنا وتضبط بيانات النموذج تلقائيًا في الحقل `req.body`. وعندما تكون `extended` هي `false`، لن يقبل خادمنا سوى `string` أو مصفوفة من البيانات، لذلك نضبطها على `true` لمزيد من المرونة. لاحظ أنه إذا لم يطابق `Content-Type` القيمة `application/x-www-form-urlencoded`، فسيعرض خادمك البيانات كائنًا فارغًا `{}`.

لننشئ موجِّهًا جديدًا اسمه `usersRouter.js` في مجلد routes:

```javascript
// routes/usersRouter.js
const { Router } = require("express");
const usersController = require("../controllers/usersController");
const usersRouter = Router();

usersRouter.get("/", usersController.usersListGet);
usersRouter.get("/create", usersController.usersCreateGet);
usersRouter.post("/create", usersController.usersCreatePost);

module.exports = usersRouter;
```

بعد ذلك سننشئ عرضين:

- `index.ejs` سيسرد جميع المستخدمين الذين أنشأناهم.
- `createUser.ejs` سيعرض نموذج إنشاء المستخدم لدينا.

```ejs
<!-- views/index.ejs -->
<!DOCTYPE html>
<html>
<head>
  <title><%= title %></title>
</head>
<body>
  <h1><%= title %></h1>
  <ul>
    <% if (locals.users) { %>
      <% users.forEach(user => { %>
        <li>
          ID: <%= user.id %>, Name: <%= user.firstName %> <%= user.lastName %>
        </li>
      <% }); %>
    <% } %>
  </ul>
  <a href="/create">Create a user</a>
</body>
</html>
```

```ejs
<!-- views/createUser.ejs -->
<!DOCTYPE html>
<html>
  <head>
    <title><%= title %></title>
  </head>
<body>
  <h1><%= title %></h1>
  <form action="/create" method="POST">
    <label for="firstName">First Name: </label>
    <input type="text" name="firstName" id="firstName" required>
    <label for="lastName">Last Name: </label>
    <input type="text" name="lastName" id="lastName" required>
    <button type="submit">Submit</button>
  </form>
  <a href="/">Back to home</a>
</body>
</html>
```

سيكون منطق هذا الموجِّه داخل متحكمنا:

```javascript
// controllers/usersController.js
const usersStorage = require("../storages/usersStorage");

exports.usersListGet = (req, res) => {
  res.render("index", {
    title: "User list",
    users: usersStorage.getUsers(),
  });
};

exports.usersCreateGet = (req, res) => {
  res.render("createUser", {
    title: "Create user",
  });
};

exports.usersCreatePost = (req, res) => {
  const { firstName, lastName } = req.body;
  usersStorage.addUser({ firstName, lastName });
  res.redirect("/");
};
```

وسنستخدم صنف تخزين (storage class) لحفظ المستخدمين الذين ننشئهم. وفي السيناريوهات الواقعية، ستستخدم على الأرجح قاعدة بيانات لهذا الغرض، وهو ما ستستكشفه أكثر في الدروس القادمة. وهذا الصنف لأغراض العرض التوضيحي فقط قبل أن نصل إلى ذلك.

```javascript
// storages/usersStorage.js
// This class lets us simulate interacting with a database.
class UsersStorage {
  constructor() {
    this.storage = {};
    this.id = 0;
  }

  addUser({ firstName, lastName }) {
    const id = this.id;
    this.storage[id] = { id, firstName, lastName };
    this.id++;
  }

  getUsers() {
    return Object.values(this.storage);
  }

  getUser(id) {
    return this.storage[id];
  }

  updateUser(id, { firstName, lastName }) {
    this.storage[id] = { id, firstName, lastName };
  }

  deleteUser(id) {
    delete this.storage[id];
  }
}
// Rather than exporting the class, we can export an instance of the class by instantiating it.
// This ensures only one instance of this class can exist, also known as the "singleton" pattern.
module.exports = new UsersStorage();
```

يمكننا اختبار خادمنا بـ: `node --watch app.js`.

سترى أننا نستطيع إضافة مستخدمين جدد على `http://localhost:3000/create`، وكذلك سرد جميع المستخدمين الموجودين على `http://localhost:3000/`.

لنضف بعض الدوال إلى `usersController.js` للتحقق من صحة نموذجنا وتعقيمه للحصول على نوع البيانات الذي نريده.

```javascript
// This just shows the new stuff we're adding to the existing contents
const { body, validationResult, matchedData } = require("express-validator");

const alphaErr = "must only contain letters.";
const lengthErr = "must be between 1 and 10 characters.";

const validateUser = [
  body("firstName").trim()
    .isAlpha().withMessage(`First name ${alphaErr}`)
    .isLength({ min: 1, max: 10 }).withMessage(`First name ${lengthErr}`),
  body("lastName").trim()
    .isAlpha().withMessage(`Last name ${alphaErr}`)
    .isLength({ min: 1, max: 10 }).withMessage(`Last name ${lengthErr}`),
];

// We can pass an entire array of middleware validations to our controller.
exports.usersCreatePost = [
  validateUser,
  (req, res) => {
    const errors = validationResult(req);
    if (!errors.isEmpty()) {
      return res.status(400).render("createUser", {
        title: "Create user",
        errors: errors.array(),
      });
    }
    const { firstName, lastName } = matchedData(req);
    usersStorage.addUser({ firstName, lastName });
    res.redirect("/");
  }
];
```

نسترجع جميع البيانات التي جرى التحقق منها عبر دالة [`matchedData()`](https://express-validator.github.io/docs/api/matched-data) (بالإنجليزية) لنضمن أن كل البيانات التي نحصل عليها تتضمن أي تعقيم جرى (مثل البيانات المقتطعة).

والآن نحتاج إلى تحديث عرض `createUser.ejs` لدينا ليصيّر هذه الأخطاء. لننشئ قالبًا جزئيًا (partial) جديدًا. داخل مجلد `views`، أنشئ مجلدًا جديدًا اسمه `partials` وداخله أنشئ `errors.ejs`:

```ejs
<!-- views/partials/errors.ejs -->
<% if (locals.errors) {%>
  <ul>
    <% errors.forEach(function(error) { %>
      <li><%= error.msg %></li>
    <% }); %>
  </ul>
<% } %>
```

وسندرج القالب الجزئي فوق نموذجنا مباشرة في `createUser.ejs`.

```ejs
<%- include("partials/errors.ejs") %>
```

إذا مُلئ النموذج ملأً غير صحيح، فسترى أن الصفحة تحتوي على جميع الأخطاء.

الآن وقد صرنا نستطيع إنشاء المستخدمين، نحتاج أيضًا إلى طريقة لتعديلهم. لننشئ نموذجًا يتيح لنا تحديد معرّف (ID) والقيم التي نريد تحديثها بإنشاء عرض جديد: `updateUser.ejs`.

```ejs
<!-- views/updateUser.ejs -->
<!DOCTYPE html>
<html>
  <head>
    <title><%= title %></title>
  </head>
<body>
  <h1><%= title %></h1>
  <%- include("partials/errors.ejs") %>
  <form action="/<%= user.id %>/update" method="POST">
    <input type="text" name="firstName" value="<%= user.firstName %>" required>
    <input type="text" name="lastName" value="<%= user.lastName %>" required>
    <button type="submit">Update User</button>
  </form>
  <a href="/">Back to home</a>
</body>
</html>
```

سنعدّل `index.ejs` ليتضمن زر «Update» جديدًا بجانب كل مستخدم لإجراء طلب `GET` إلى المسار:

```ejs
<li>
  ID: <%= user.id %>, Name: <%= user.firstName %> <%= user.lastName %>
  <a href="/<%= user.id %>/update">Update</a>
</li>
```

تمامًا كما أضفنا مسارًا لإنشاء المستخدمين، سنضيف مسارات لتحديثهم:

```javascript
usersRouter.get("/:id/update", usersController.usersUpdateGet);
usersRouter.post("/:id/update", usersController.usersUpdatePost);
```

ثم سنضيف منطق الطلبات إلى متحكمنا:

```javascript
exports.usersUpdateGet = (req, res) => {
  const user = usersStorage.getUser(req.params.id);
  res.render("updateUser", {
    title: "Update user",
    user: user,
  });
};

exports.usersUpdatePost = [
  validateUser,
  (req, res) => {
    const user = usersStorage.getUser(req.params.id);
    const errors = validationResult(req);
    if (!errors.isEmpty()) {
      return res.status(400).render("updateUser", {
        title: "Update user",
        user: user,
        errors: errors.array(),
      });
    }
    const { firstName, lastName } = matchedData(req);
    usersStorage.updateUser(req.params.id, { firstName, lastName });
    res.redirect("/");
  }
];
```

سترى أنك صرتَ قادرًا على تحديث المستخدمين، وهذا يشبه كثيرًا طريقة إنشائنا للمستخدمين.

وأخيرًا، لنضف طريقة لحذف المستخدمين أيضًا بالبدء بنموذج آخر داخل عرض `index.ejs` لدينا:

```ejs
<!-- In views/index.ejs -->
<ul>
  <% if (locals.users) { %>
    <% users.forEach(function(user) { %>
      <li>
        ID: <%= user.id %>, Name: <%= user.firstName %> <%= user.lastName %>
        <a href="/<%= user.id %>/update">Update</a>
        <!-- This time we're sending a POST request to our route, so we need a form. -->
        <form action="/<%= user.id %>/delete" method="POST" style="display:inline;">
          <button type="submit" onclick="return confirm('Are you sure you want to delete this user?');">Delete</button>
        </form>
      </li>
    <% }); %>
  <% } %>
</ul>
```

ثم نضيف منطق معالجة الطلب إلى متحكمنا:

```javascript
exports.usersDeletePost = (req, res) => {
  usersStorage.deleteUser(req.params.id);
  res.redirect("/");
};
```

لا تنسَ إضافة المسار الجديد إلى موجِّهك!

```javascript
usersRouter.post("/:id/delete", usersController.usersDeletePost);
```

ستلاحظ أننا لم نحتج إلى مسار `GET` هنا لأننا نعيد التوجيه أصلًا إلى `/`.

كان بإمكاننا التعمق أكثر في العمل الآمن مع النماذج، لكننا سنتوقف هنا. وقد ترى الآن مدى فائدة `express-validator`، وكيف يمكنك فعل أي شيء تريده تقريبًا بكائن `req.body`.

ولإعطائك نظرة عامة على شكل هذا التدفق بأكمله بصريًا، إليك مثالًا بإذن من MDN:

![مخطط يوضح كيفية تفاعل النموذج مع الخادم باستخدام طلبات GET وPOST.](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/Express_Nodejs/forms/web_server_form_handling.png)

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

#### أضف تفاصيل المستخدم {#add-user-details}

وسّع نموذج `User` الذي أنشأناه ليتضمن مزيدًا من التفاصيل. نفّذ الحقول وعمليات التحقق التالية في نموذجك:

- البريد الإلكتروني (مطلوب، ويجب أن يكون منسقًا تنسيقًا صحيحًا)
- العمر (اختياري، ويجب أن يكون عددًا بين 18 و120)
- النبذة (اختيارية، بحد أقصى 200 حرف)

ولا تنسَ تحديث العرض لإظهار هذه الحقول الجديدة!

#### نفّذ البحث {#implement-searching}

ماذا لو أردنا البحث عن مستخدم معين في قائمة من آلاف المستخدمين؟ سنحتاج إلى مسار وعرض جديدين يتيحان للعملاء البحث في قائمة مستخدمينا.

1. أضف نموذجًا بفعل `GET` (في `createUser.ejs` أو عرض آخر) يقبل `name` أو `email` (أو كليهما!)
1. أنشئ مسارًا جديدًا `/search` يقبل طلب `GET`.
1. أضف منطق البحث إلى متحكمك الذي يبحث في قائمتك عن مستخدم مطابق. لن تتوافر بيانات النموذج المرسلة عبر طلب `GET` من خلال `req.body`. وستحتاج إلى استخدام `req.query` بدلًا من ذلك.
   - ينبغي أن يعالج طلب `GET` الخاص بك البحث عن المستخدم ثم يصيّر نتيجة البحث.
1. اعرض نتائج البحث في عرض جديد: `search.ejs`.

#### قراءة إضافية {#further-reading}

- تتوسع هذه المقالة في [معنى التعقيم والتهريب، وكيف يمكن أن يساعدا في زيادة تأمين تطبيقات الويب لديك](https://blog.presidentbeef.com/blog/2020/01/14/injection-prevention-sanitizing-vs-escaping/) (بالإنجليزية).
- يحتوي [express-validator](https://express-validator.github.io/docs/) (بالإنجليزية) على التوثيق الكامل لـ `validator`، وأهم أقسامه:
  - [Getting Started with express-validator](https://express-validator.github.io/docs/guides/getting-started) (بالإنجليزية)
  - [Validation Chains](https://express-validator.github.io/docs/guides/validation-chain) (بالإنجليزية)

</div>

### مصادر إضافية {#additional-resources}

يحتوي هذا القسم على روابط مفيدة لمحتوى ذي صلة. وهو غير إلزامي، فاعتبره مكمّلًا.

- لدى Web Dev Simplified [درس تعليمي عن إرسال النماذج وتحليل بياناتها في Express](https://youtu.be/SccSCuHhOw0?si=2dZ5Y4dvxyh7jpcy) (بالإنجليزية) إن أردتَ تذكيرًا.
- في توثيق express-validator شرح جيد عن [تنفيذ مدقِّق مخصص في Express](https://express-validator.github.io/docs/guides/customizing#implementing-a-custom-validator) (بالإنجليزية).
