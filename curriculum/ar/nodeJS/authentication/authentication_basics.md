### مقدمة {#introduction}

إنشاء المستخدمين والسماح لهم بتسجيل الدخول والخروج من تطبيقات الويب الخاصة بك وظيفة جوهرية، وقد حان الوقت لنتعلمها أخيرًا! الإعداد هنا طويل نسبيًا، لكن لحسن الحظ لا شيء فيه معقد جدًا. وستكون جاهزًا للعمل في وقت قصير! سنستخدم في هذا الدرس [passport.js](https://www.passportjs.org) (بالإنجليزية)، وهو وسيط (middleware) ممتاز يتولى عنا المصادقة والجلسات.

سنبني تطبيق Express بسيطًا جدًا يتيح للمستخدمين التسجيل وتسجيل الدخول وتسجيل الخروج. وسنُبقي كل شيء ما عدا العروض (views) في ملف واحد في الوقت الحالي لتسهيل الشرح، لكن الممارسة الأفضل في المشاريع الواقعية هي فصل المسؤوليات والوظائف في وحدات منفصلة.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- فهم ترتيب استخدام الوسائط اللازمة لـ Passport.js.
- وصف ما هي استراتيجيات Passport.js (Strategies).
- استخدام LocalStrategy لمصادقة المستخدمين.
- شرح الغرض من ملفات تعريف الارتباط (cookies) في المصادقة.
- مراجعة مواد التعلم السابقة (المسارات والقوالب والوسائط وasync/await والوعود).
- استخدام Passport.js لإعداد مصادقة المستخدمين مع Express.
- وصف ما هي bcrypt وما استخدامها.
- وصف ما هي دالة التجزئة (hash) وشرح أهمية تجزئة كلمات المرور.
- وصف دالة `compare` في bcrypt.

### الإعداد {#set-up}

قبل أن نبدأ، أنشئ قاعدة بيانات جديدة داخل `psql`.

لنبدأ بإعداد جدول `users`. فبدلًا من `usernames` سننشئ جدولًا باسم `users`.

```sql
CREATE TABLE users (
   id INTEGER PRIMARY KEY GENERATED ALWAYS AS IDENTITY,
   username VARCHAR ( 255 ),
   password VARCHAR ( 255 )
);
```

بعد ذلك لنعدّ تطبيق Express بسيطًا جدًا. أنشئ مجلدًا جديدًا واستخدم `npm init` لبدء ملف package.json، ثم شغّل الأمر التالي لتثبيت جميع الاعتماديات التي نحتاجها:

```bash
npm install express express-session pg passport passport-local ejs
```

<div class="lesson-note lesson-note--warning" markdown="1">

#### تأمين كلمات المرور {#securing-passwords}

نحن نحفظ مستخدمينا حاليًا بكلمة مرور نصية صريحة فقط. وهذه فكرة سيئة *للغاية* في أي مشروع واقعي. في نهاية هذا الدرس ستتعلم كيف تؤمّن كلمات المرور هذه بشكل صحيح باستخدام bcrypt. لا تتخطَّ هذا الجزء.

</div>

```javascript
/////// app.js

const path = require("node:path");
const { Pool } = require("pg");
const express = require("express");
const session = require("express-session");
const passport = require("passport");
const LocalStrategy = require('passport-local').Strategy;

const pool = new Pool({
  // add your configuration
});

const app = express();
app.set("views", path.join(__dirname, "views"));
app.set("view engine", "ejs");

app.use(session({ secret: "cats", resave: false, saveUninitialized: false }));
app.use(passport.session());
app.use(express.urlencoded({ extended: false }));

app.get("/", (req, res) => res.render("index"));

app.listen(3000, (error) => {
  if (error) {
    throw error;
  }
  console.log("app listening on port 3000!");
});
```

ينبغي أن يبدو معظم هذا مألوفًا لك الآن، ما عدا الوحدتين المستوردتين حديثًا `express-session` و`passport`. نحن في الواقع لن نستخدم `express-session` مباشرةً، فهي اعتمادية يستخدمها `passport.js` في الخلفية. ويمكنك [الاطلاع على ما تفعله حزمة express-session في توثيق Express](https://github.com/expressjs/session) (بالإنجليزية).

محرك العرض لدينا يبحث عن `index.ejs` داخل `views`، فأنشئه:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Home</title>
</head>
<body>
  <h1>hello world!</h1>
</body>
</html>
```

### إنشاء المستخدمين {#creating-users}

أول ما نحتاجه هو نموذج تسجيل حتى نتمكن فعليًا من إنشاء مستخدمين لمصادقتهم! ولغرض الاختصار، سنترك التعقيم (sanitization) والتحقق من الصحة (validation) خارج هذا الدرس. لكن لا تنسَهما حين تصل إلى تلك المرحلة، وستتاح لنا الفرصة لتطبيقهما لاحقًا.

أنشئ قالبًا جديدًا باسم `sign-up-form`، ومسارًا لـ `/sign-up` يشير إليه:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Sign Up</title>
</head>
<body>
  <h1>Sign Up</h1>
  <form action="/sign-up" method="POST">
    <label for="username">Username</label>
    <input id="username" name="username" placeholder="username" type="text" />
    <label for="password">Password</label>
    <input id="password" name="password" type="password" />
    <button type="submit">Sign Up</button>
  </form>
</body>
</html>
```

```javascript
//// app.js

app.get("/sign-up", (req, res) => res.render("sign-up-form"));
```

بعد ذلك، أنشئ `app.post` لنموذج التسجيل حتى نتمكن من إضافة المستخدمين إلى قاعدة بياناتنا (تذكّر ملاحظاتنا عن التعقيم وعن استخدام النص الصريح لحفظ كلمات المرور...).

```javascript
app.post("/sign-up", async (req, res, next) => {
  try {
    await pool.query("INSERT INTO users (username, password) VALUES ($1, $2)", [
      req.body.username,
      req.body.password,
    ]);
    res.redirect("/");
  } catch(err) {
    return next(err);
  }
});
```

لنكرر ما قلناه: هذه ليست طريقة آمنة بوجه خاص لإنشاء المستخدمين في قاعدة بياناتك... لكن ينبغي أن تتمكن الآن من زيارة `/sign-up` وإرسال النموذج. وإذا سار كل شيء على ما يرام فسيعيد توجيهك إلى الصفحة الرئيسية، وستتمكن من رؤية المستخدم الجديد داخل قاعدة بياناتك. افتح قاعدة بياناتك في `psql` ونفّذ استعلامك لترى أول مستخدم لك!

### المصادقة {#authentication}

الآن وقد أصبحت لدينا القدرة على إضافة المستخدمين إلى قاعدة بياناتنا، لنسمح لهم بتسجيل الدخول لرؤية رسالة خاصة في صفحتنا الرئيسية! سنمضي في العملية خطوة خطوة، لكن أولًا خذ دقيقة لإلقاء نظرة على [موقع passport.js](http://www.passportjs.org/) (بالإنجليزية). فالتوثيق هناك يحتوي تقريبًا على كل ما تحتاجه لإعداده. وسترغب في الرجوع إليه حين تعمل على مشروعك.

يستخدم Passport.js ما يسمونه *الاستراتيجيات* (Strategies) لمصادقة المستخدمين. ولديهم أكثر من 500 استراتيجية، لكننا سنركز على أبسطها (وأكثرها شيوعًا)، وهي استراتيجية اسم المستخدم وكلمة المرور، أو ما يسمونه `LocalStrategy` ([توثيق LocalStrategy](http://www.passportjs.org/docs/username-password/) (بالإنجليزية)). لقد ثبتنا الوحدات المناسبة واستوردناها بالفعل، فلنُعدّها!

نحتاج إلى إضافة 3 دوال إلى ملف app.js، ثم إضافة `app.post` لمسارنا `/log-in`.

#### الدالة الأولى: إعداد LocalStrategy {#function-one-setting-up-the-localstrategy}

```javascript
passport.use(
  new LocalStrategy(async (username, password, done) => {
    try {
      const { rows } = await pool.query("SELECT * FROM users WHERE username = $1", [username]);
      const user = rows[0];

      if (!user) {
        return done(null, false, { message: "Incorrect username" });
      }
      if (user.password !== password) {
        return done(null, false, { message: "Incorrect password" });
      }
      return done(null, user);
    } catch(err) {
      return done(err);
    }
  })
);
```

هذه الدالة هي ما سيُستدعى حين نستخدم الدالة `passport.authenticate()` لاحقًا. وهي ببساطة تأخذ اسم مستخدم وكلمة مرور، وتحاول إيجاد المستخدم في قاعدة بياناتنا، ثم تتأكد أن كلمة مرور المستخدم تطابق كلمة المرور المعطاة. فإذا نجح كل ذلك (يوجد مستخدم في قاعدة البيانات وكلمتا المرور متطابقتان) فإنها تصادق مستخدمنا وتمضي! لن نستدعي هذه الدالة مباشرةً، لذا لن تحتاج إلى تزويدها بالدالة `done`. وتعمل هذه الدالة بشكل شبيه بالوسيط، وسيُستدعى لنا حين نطلب من passport إجراء المصادقة لاحقًا.

### الدالتان الثانية والثالثة: الجلسات والتسلسل (serialization) {#functions-two-and-three-sessions-and-serialization}

للتأكد من أن المستخدم مسجَّل الدخول، وللسماح له بـ *البقاء* مسجَّلًا أثناء تنقله في تطبيقنا، يستدعي passport داخليًا دالة من `express-session` تستخدم بعض البيانات لإنشاء ملف تعريف ارتباط يسمى `connect.sid` يُخزَّن في متصفح المستخدم. وتحدد هاتان الدالتان التاليتان أي قطعة من المعلومات يبحث عنها passport حين ينشئ ملف تعريف الارتباط ثم يفك ترميزه. والسبب في أنهم يطلبون منا تعريف هاتين الدالتين هو أن نتأكد أن أي قطعة بيانات يبحث عنها موجودة فعلًا في قاعدة بياناتنا! تأخذ `passport.serializeUser` دالة رد نداء تحتوي المعلومات التي نريد تخزينها في بيانات الجلسة. أما `passport.deserializeUser` فتُستدعى عند استرجاع جلسة، حيث تستخرج البيانات التي «سلسلناها» فيها، ثم تُلحق في النهاية شيئًا بالخاصية `.user` في كائن الطلب (`req.user`) لاستخدامه في بقية الطلب.

لأغراضنا، ستعمل الدالتان المذكورتان في توثيق passport على نحو جيد:

```javascript
passport.serializeUser((user, done) => {
  done(null, user.id);
});

passport.deserializeUser(async (id, done) => {
  try {
    const { rows } = await pool.query("SELECT * FROM users WHERE id = $1", [id]);
    const user = rows[0];

    done(null, user);
  } catch(err) {
    done(err);
  }
});
```

عند إنشاء جلسة، ستتلقى `passport.serializeUser` كائن المستخدم الذي وُجد من تسجيل دخول ناجح، وتخزّن خاصية id الخاصة به في بيانات الجلسة. وعند أي طلب آخر، إذا وجدت جلسة مطابقة لذلك الطلب، فستسترجع `passport.deserializeUser` قيمة id التي خزّناها في بيانات الجلسة. ثم نستخدم هذا المعرّف لاستعلام قاعدة بياناتنا عن المستخدم المحدد، ثم يُلحق `done(null, user)` كائن المستخدم ذاك بـ `req.user`. وهكذا يصبح كائن المستخدم متاحًا لنا في بقية الطلب عبر `req.user`.

مرة أخرى، لن نستدعي هذه الدوال بأنفسنا، بل نحتاج فقط إلى تعريفها، فهي تُستخدم في الخلفية من قبل passport.

### نموذج تسجيل الدخول {#log-in-form}

لنضف نموذج تسجيل الدخول مباشرةً إلى قالب index. سيبدو النموذج مثل نموذج التسجيل تمامًا، لكن بدلًا من إرسال `POST` إلى `/sign-up` سنضيف `action` إليه ليرسل `POST` إلى `/log-in`. أضف ما يلي إلى قالب index:

```html
<h1>please log in</h1>
<form action="/log-in" method="POST">
  <label for="username">Username</label>
  <input id="username" name="username" placeholder="username" type="text" />
  <label for="password">Password</label>
  <input id="password" name="password" type="password" />
  <button type="submit">Log In</button>
</form>
```

... والآن الجزء السحري! أضف هذا المسار إلى ملف `app.js`:

```javascript
app.post(
  "/log-in",
  passport.authenticate("local", {
    successRedirect: "/",
    failureRedirect: "/",
    failureMessage: true,
  })
);
```

كما ترى، كل ما علينا فعله هو استدعاء `passport.authenticate()`. يؤدي هذا الوسيط عدة وظائف خلف الكواليس. فهو، من بين أمور أخرى، يفحص جسم الطلب بحثًا عن معاملات باسم `username` و`password`، ثم يشغّل دالة `LocalStrategy` التي عرّفناها سابقًا ليرى هل اسم المستخدم وكلمة المرور موجودان في قاعدة البيانات. ثم ينشئ ملف تعريف ارتباط للجلسة يُخزَّن في متصفح المستخدم ويُستخدم في كل الطلبات المستقبلية لمعرفة هل ذلك المستخدم مسجَّل الدخول أم لا. ويمكنه كذلك إعادة توجيهك إلى مسارات مختلفة بحسب نجاح تسجيل الدخول أو فشله. وللوصول إلى أي رسائل خطأ عرّفناها سابقًا، يمكننا تمرير قيمة منطقية إلى `failureMessage` ثم الوصول إليها لاحقًا في الوسائط اللاحقة عبر المصفوفة `req.session.messages`.

لو كانت لدينا صفحة تسجيل دخول منفصلة فقد نرغب في العودة إليها إذا فشل تسجيل الدخول، أو قد نرغب في نقل المستخدم إلى لوحة المستخدم الخاصة به إذا نجح. ولأننا نُبقي كل شيء في الصفحة الرئيسية، نريد العودة إلى `/` في الحالتين.

إذا ملأتَ النموذج وأرسلتَه الآن، فينبغي من الناحية التقنية أن يعمل كل شيء، لكنك لن ترى فعليًا أي اختلاف في الصفحة... فلنصلح ذلك.

يفحص وسيط passport هل هناك مستخدم مسجَّل الدخول (بفحص ملفات تعريف الارتباط الواردة مع كائن `req`)، وإذا وُجد فإنه يضيف ذلك المستخدم إلى كائن الطلب نيابةً عنا. لذا، كل ما نحتاجه هو فحص `req.user` لتغيير عرضنا بحسب تسجيل دخول المستخدم من عدمه.

عدّل `app.get("/")` ليرسل كائن المستخدم إلى عرضنا هكذا:

```javascript
app.get("/", (req, res) => {
  res.render("index", { user: req.user });
});
```

ثم عدّل عرضك ليستفيد من ذلك الكائن هكذا:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Log In</title>
</head>
<body>
  <% if (locals.user) {%>
    <h1>WELCOME BACK <%= user.username %></h1>
    <a href="/log-out">LOG OUT</a>
  <% } else { %>
    <h1>please log in</h1>
    <form action="/log-in" method="POST">
      <label for="username">Username</label>
      <input id="username" name="username" placeholder="username" type="text" />
      <label for="password">Password</label>
      <input id="password" name="password" type="password" />
      <button type="submit">Log In</button>
    </form>
  <%}%>
</body>
</html>
```

إذن، تفحص هذه الشيفرة هل هناك مستخدم معرَّف... فإن وُجد عرضت رسالة ترحيب، وإن لم يوجد عرضت نموذج تسجيل الدخول. رائع!

وكخطوة أخيرة... لنجعل رابط تسجيل الخروج يعمل فعلًا. كما ترى فهو يرسلنا إلى `/log-out`، لذا كل ما علينا هو إضافة مسار له في app.js. ومن حسن الحظ أن وسيط passport يضيف دالة تسجيل خروج إلى كائن `req`، فيصبح تسجيل الخروج بهذه السهولة:

```javascript
app.get("/log-out", (req, res, next) => {
  req.logout((err) => {
    if (err) {
      return next(err);
    }
    res.redirect("/");
  });
});
```

ينبغي أن تتمكن الآن من زيارة `/sign-up` لإنشاء مستخدم جديد، ثم تسجيل الدخول باسم المستخدم وكلمة مروره، ثم تسجيل الخروج بالنقر على زر الخروج!

<div class="lesson-note lesson-note--tip" markdown="1">

#### نصيحة سريعة {#a-quick-tip}

في Express يمكنك تعيين متغيرات محلية متنوعة والوصول إليها في تطبيقك بأكمله (حتى في العروض) عبر الكائن `locals`. ويمكننا استخدام هذه المعرفة لكتابة وسيط مخصص يبسّط كيفية الوصول إلى المستخدم الحالي في عروضنا.

الوسائط دوال تأخذ الكائنين `req` و`res` وتعالجهما وتمررهما إلى بقية التطبيق.

```javascript
app.use((req, res, next) => {
  res.locals.currentUser = req.user;
  next();
});
```

إذا أدرجتَ هذه الشيفرة في مكان ما بين موضع إنشاء وسيط passport وقبل عرض واجهاتك، فسيكون المتغير `currentUser` متاحًا لك في جميع عروضك، ولن تضطر إلى تمريره يدويًا إلى جميع المتحكمات (controllers) التي تحتاجه.

</div>

### تأمين كلمات المرور باستخدام bcrypt {#securing-passwords-with-bcrypt}

والآن لنعد ونتعلم كيف نخزّن كلمات مرور المستخدمين بأمان، بحيث إذا حدث أي خطأ أو وصل أحدهم إلى قاعدة بياناتنا، تبقى كلمات مرور مستخدمينا آمنة. وهذا مهم *للغاية*، حتى في أبسط التطبيقات.

أولًا نفّذ `npm install bcryptjs`. توجد وحدة أخرى تسمى `bcrypt` تفعل الشيء نفسه، لكنها مكتوبة بـ C++ وتثبيتها مزعج أحيانًا. ووحدة `bcrypt` المكتوبة بـ C++ أسرع من الناحية التقنية، لذا قد يستحق الأمر تشغيلها في المستقبل، لكن حاليًا تعمل الوحدتان بالطريقة نفسها فيمكننا استخدام `bcryptjs`.

بعد تثبيتها عليك استيرادها في أعلى app.js، ثم سنستخدمها في الموضع الذي نحفظ فيه كلمات المرور في قاعدة البيانات، وفي الموضع الذي نقارنها فيه داخل LocalStrategy.

#### تخزين كلمات المرور المجزّأة {#storing-hashed-passwords}

ناتج تجزئة كلمة المرور هو ما ينتج عن تمرير كلمة مرور المستخدم عبر دالة تجزئة أحادية الاتجاه، تحوّل المدخلات متغيرة الحجم إلى مخرجات شبه عشوائية ثابتة الحجم.

عدّل `app.post("/sign-up")` لاستخدام الدالة bcrypt.hash التي تعمل هكذا:

```javascript
//Don't forget to import bcrypt!
const bcrypt = require("bcryptjs");

//...

app.post("/sign-up", async (req, res, next) => {
 try {
  const hashedPassword = await bcrypt.hash(req.body.password, 10);
  await pool.query("INSERT INTO users (username, password) VALUES ($1, $2)", [req.body.username, hashedPassword]);
  res.redirect("/");
 } catch (error) {
    console.error(error);
    next(error);
   }
});
```

الوسيط الثاني هو طول «الملح» (salt) المستخدم في دالة التجزئة. وتمليح كلمة المرور يعني إضافة أحرف عشوائية إضافية إليها، ثم تُمرَّر كلمة المرور مع الأحرف العشوائية الإضافية إلى دالة التجزئة. ويُستخدم التمليح لجعل ناتج تجزئة كلمة المرور فريدًا حتى للمستخدمين الذين يستخدمون كلمة المرور نفسها، ولحمايتها من [جداول قوس قزح (rainbow tables)](https://en.wikipedia.org/wiki/Rainbow_table) (بالإنجليزية) و[هجمات القاموس](https://en.wikipedia.org/wiki/Dictionary_attack) (بالإنجليزية).

يُخزَّن الملح عادةً في قاعدة البيانات إلى جانب القيمة المجزّأة. لكن في حالتنا لا حاجة إلى تخزين الملح منفصلًا لأن خوارزمية التجزئة في `bcryptjs` تدمج الملح تلقائيًا داخل التجزئة نفسها.

دالة التجزئة بطيئة نوعًا ما، لذا ينبغي أن يكون كل ما يخص تخزين قاعدة البيانات داخل دالة رد النداء. تحقق من أن هذا يعمل بتسجيل مستخدم جديد بكلمة مرور، ثم انظر في مدخلات قاعدة بياناتك لترى كيف تُخزَّن. وإذا فعلتَ ذلك صحيحًا، فستكون كلمة مرورك قد تحولت إلى سلسلة عشوائية طويلة جدًا.

من المهم الإشارة إلى أن *كيفية* عمل التجزئة، خصوصًا في سياق كلمات المرور، خارج نطاق هذا الدرس.

#### مقارنة كلمات المرور المجزّأة {#comparing-hashed-passwords}

سنستخدم الدالة `bcrypt.compare()` للتحقق من صحة كلمة المرور المدخلة. تقارن الدالة كلمة المرور النصية الصريحة في كائن الطلب بكلمة المرور المجزّأة.

داخل دالة `LocalStrategy` نحتاج إلى استبدال التعبير `user.password !== password` بالدالة `bcrypt.compare()`.

```javascript
const match = await bcrypt.compare(password, user.password);
if (!match) {
  // passwords do not match!
  return done(null, false, { message: "Incorrect password" })
}
```

ينبغي أن تتمكن الآن من تسجيل الدخول بالمستخدم الجديد الذي أنشأته (الذي كلمة مروره مجزّأة). للأسف، لن يعمل المستخدمون الذين حُفظوا قبل أن تضيف bcrypt، لكن هذا ثمن زهيد مقابل الأمان! (وسبب وجيه لتضمين bcrypt منذ البداية في مشروعك القادم)

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. شاهد الفيديوهات التالية:
   1. [What is User Authentication?](https://www.youtube.com/watch?v=z7872Nki5FY) (بالإنجليزية)
   1. [HTTP Headers and Cookies](https://www.youtube.com/watch?v=DxeSGUM16_4) (بالإنجليزية)
   1. [Your complete guide to understanding the express-session library](https://www.youtube.com/watch?v=J1qXK66k1y4) (بالإنجليزية)
   1. [Passport Local Configuration](https://www.youtube.com/watch?v=xMEOT9J0IvI) (بالإنجليزية)
   1. [Passport Local Strategy Usage](https://www.youtube.com/watch?v=fGrSmBk9v-4) (بالإنجليزية)

   لاحظ أن هذه الفيديوهات تستخدم MongoDB و`connect-mongo`، لكن يمكنك تحويلها لاستخدام PostgreSQL و[`connect-pg-simple`](https://www.npmjs.com/package/connect-pg-simple) (بالإنجليزية) على التوالي.
1. في [Passport: The Hidden Manual](https://github.com/jwalton/passport-api-docs) (بالإنجليزية) يمكنك الاطلاع على شروحات أشمل لبعض دوال Passport الرئيسية، لتكوّن فهمًا أعمق لما تؤديه كل دالة.

</div>

### مصادر إضافية {#additional-resources}

يحتوي هذا القسم على روابط مفيدة لمحتوى ذي صلة. وهو غير إلزامي، فاعتبره مكمّلًا.

- يقدم هذا الفيديو نظرة عامة واسعة على [بعض الطرق المختلفة لتخزين كلمات المرور في قواعد البيانات والمخاطر المحتملة](https://www.youtube.com/watch?v=8ZtInClXe1Q) (بالإنجليزية).
- إذا أردتَ التعمق أكثر في تجزئة كلمات المرور، فاقرأ مقالة ويكيبيديا التالية لـ [تتعلم المزيد عن كيفية عمل دوال التجزئة التشفيرية](https://en.wikipedia.org/wiki/Cryptographic_hash_function) (بالإنجليزية).
