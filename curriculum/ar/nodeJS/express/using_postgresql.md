### مقدمة {#introduction}

الآن وقد صار PostgreSQL يعمل على جهازنا، حان وقت العمل معه.

وللاختصار، سنشير إلى قاعدة البيانات (database) بالرمز db من الآن فصاعدًا.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- إعداد قاعدة بيانات جديدة في صدفة PostgreSQL.
- الإعداد والاستعلام باستخدام node-postgres.
- استخدام سكربت لملء قاعدة البيانات.

### إعداد تطبيق Express {#setting-up-an-express-app}

<div class="lesson-note lesson-note--critical" markdown="1">

#### متطلب مسبق للدرس {#lesson-prerequisite}

تأكد من أنك أكملت [مقرر SQL](https://www.theodinproject.com/paths/full-stack-javascript/courses/databases).

يفترض هذا الدرس وجميع الدروس اللاحقة أنك تفهم صيغة SQL ومفاهيمها.

</div>

لنبدأ بإنشاء تطبيق Express. سيكون له ميزة واحدة فقط - إضافة أسماء المستخدمين التي يقدمها المستخدم إلى قاعدة البيانات. وإليك المسارات المتوقعة ووظائفها:

- `GET /` - لتسجيل أسماء المستخدمين المتاحة في قاعدة البيانات في الطرفية. أما الآن، فضع فقط `console.log("usernames will be logged here - wip")` بسيطة.
- `GET /new` - لعرض نموذج HTML للمستخدم فيه حقل نصي واحد لاسم المستخدم. وسيُرسَل إلى المسار التالي.
- `POST /new` - سيحفظ بيانات اسم المستخدم الواردة في قاعدة البيانات. أما الآن، فسجّل فقط `console.log("username to be saved: ", req.body.username)`.

انتقل إلى القسم التالي حين تعمل الوظائف أعلاه. وأبقِ الشيفرة ذات الصلة ضمن نطاق مجلدَي `routes` و`controllers`. وبما أن هناك عرضًا واحدًا فقط (`GET /new`) للتعامل معه، فالأمر متروك لك في استخدام `ejs` أو الاكتفاء بـ HTML العادية.

### إعداد قاعدة البيانات {#setting-up-the-db}

ادخل إلى صدفة PostgreSQL بتشغيل `psql` في طرفيتك. يمكنك عرض قواعد البيانات الحالية باستخدام الأمر `\l`. لننشئ قاعدة بيانات جديدة بتشغيل عبارة SQL التالية:

```sql
CREATE DATABASE top_users;
```

شغّل `\l` مرة أخرى لترى هل أُنشئت قاعدة البيانات. والآن لنتصل بقاعدة البيانات:

```sql
\c top_users
```

تحقق من أن موجّه `psql` ينبغي أن يكون:

```sql
top_users=#
```

الآن أنشئ جدولًا وأعمدته لتخزين بيانات `username`:

```sql
CREATE TABLE usernames (
   id INTEGER PRIMARY KEY GENERATED ALWAYS AS IDENTITY,
   username VARCHAR ( 255 ) 
);
```

تحقق من إنشاء الجدول بتشغيل `\d`. ينبغي أن ترى الجدولين التاليين في المُخرَج (تخطّينا بعض تفاصيل المُخرَج للاختصار):

```bash
|       Name       |   Type   |
+ -----------------+----------+
| usernames        | table    |
| usernames_id_seq | sequence |
```

<div class="lesson-note" markdown="1">

#### عمود الهوية (Identity column) {#identity-column}

انتظر لحظة، ما هذا الشيء `usernames_id_seq`؟

العبارة `GENERATED ALWAYS AS IDENTITY` هي السبب. فقد عرّفت العمود `id` بوصفه [عمود هوية](https://www.postgresql.org/docs/current/sql-createtable.html#SQL-CREATETABLE-PARMS-GENERATED-IDENTITY) (بالإنجليزية). وصارت PostgreSQL الآن تولّد قيمة لهذا العمود تلقائيًا. وهي تبدأ افتراضيًا من 1 وتزداد بمقدار 1 لكل صف جديد. وبالإضافة إلى ذلك، تنشئ PostgreSQL ضمنيًا `usernames_id_seq`، وهو كائن تسلسل (sequence) يتتبع القيمة التالية التي ستُستخدم.

</div>

رائع، لدينا الآن قاعدة بيانات وجدول... جدول وحيد. ليس لوقت طويل:

```sql
INSERT INTO usernames (username)
VALUES ('Mao'), ('nevz'), ('Lofty');
```

تحقق:

```sql
SELECT * FROM usernames;
```

### استخدام node-postgres في Express {#using-node-postgres-in-express}

يمكننا العمل مع PostgreSQL في تطبيق Express لدينا عبر [`node-postgres`](https://github.com/brianc/node-postgres) (بالإنجليزية) (أو `pg` اختصارًا). وهي مكتبة سنستخدمها للتعامل مع قاعدة بيانات PostgreSQL. ثبّتها بـ:

```bash
npm install pg
```

يمكننا بعد ذلك تهيئتها في تطبيقنا بمعلومات الاتصال اللازمة. أنشئ مجلد `db`، وملفًا جديدًا `db/pool.js` يحتوي على:

```javascript
const { Pool } = require("pg");

// All of the following properties should be read from environment variables
// We're hardcoding them here for simplicity
module.exports = new Pool({
  host: "localhost", // or wherever the db is hosted
  user: "<role_name>",
  database: "top_users",
  password: "<role_password>",
  port: 5432 // The default port
});
```

تذكّر أن عليك تغيير `<role_name>` و`<role_password>` (لقد ضبطناهما سابقًا في الدرس السابق)!

وهناك بديل لتعريف معلومات الاتصال هو [Connection URI](https://node-postgres.com/features/connecting#connection-uri) (بالإنجليزية). وستستخدم على الأرجح معرّفات الاتصال (connection URIs) عند الاتصال بخدمة قاعدة بيانات مستضافة. وإليك كيف سيبدو بناءً على الخصائص أعلاه:

```javascript
const { Pool } = require("pg");

// Again, this should be read from an environment variable
module.exports = new Pool({
  connectionString: "postgresql://<role_name>:<role_password>@localhost:5432/top_users"
});
```

اختر الطريقة التي تريد استخدامها ولنتابع.

<div class="lesson-note" markdown="1">

#### طريقتان للاتصال بـ pg {#two-ways-of-connecting-with-pg}

لدى `pg` طريقتان للاتصال بقاعدة بيانات: عميل (client) ومجمّع (pool).

العميل اتصال فردي بقاعدة البيانات، تديره يدويًا. تفتح اتصالًا، وتجري استعلامك، ثم تغلقه. وهذا مقبول للاستعلامات الفردية، لكنه قد يصبح مكلفًا إذا كنت تتعامل مع استعلامات كثيرة. ألن تُخفَّف هذه المشكلة لو استطعنا بطريقة ما الاحتفاظ بعميل؟ بلى!

ها هو المجمّع (pool). وكما يوحي الاسم، هو مجمّع من العملاء. يحتفظ المجمّع بالاتصالات. وحين تستعلم، سيفتح اتصالًا جديدًا برمجيًا ما لم يكن هناك اتصال احتياطي موجود. مثالي لخوادم الويب.

</div>

### الاستعلام باستخدام pg {#querying-with-pg}

بعد تهيئة `Pool` لدينا، يمكننا استخدام دالة `query`. أنشئ ملفًا جديدًا `db/queries.js`. وعند مراجعة متطلبات مشروعنا، ندرك أننا نحتاج إلى تفاعلين مع قاعدة البيانات: جلب جميع أسماء المستخدمين وإدراج اسم مستخدم جديد. لنعرّف هاتين الدالتين:

```javascript
const pool = require("./pool");

async function getAllUsernames() {
  const { rows } = await pool.query("SELECT * FROM usernames");
  return rows;
}

async function insertUsername(username) {
  await pool.query("INSERT INTO usernames (username) VALUES ($1)", [username]);
}

module.exports = {
  getAllUsernames,
  insertUsername
};
```

<div class="lesson-note" markdown="1">

#### الاستعلام المُعلَّم (Parameterization) {#parameterization}

ما قصة `$1` في استعلام الإدراج؟

بدلًا من ذلك، يمكن أن يبدو الاستعلام هكذا:

```javascript
await pool.query("INSERT INTO usernames (username) VALUES ('" + username + "')");
```

نحن نمرر القيمة التي أدخلها المستخدم، أي `username`، مباشرة إلى استعلامنا. ويمكن لمستخدم خبيث أن يدخل شيئًا مثل `sike'); DROP TABLE usernames; --` ويعيث فسادًا. شيء مخيف. ويسمى هذا [حقن SQL](https://en.wikipedia.org/wiki/SQL_injection) (بالإنجليزية).

توفر `pg` [الاستعلام المعلَّم](https://node-postgres.com/features/queries#parameterized-query) (بالإنجليزية) لمنع ذلك. فبدلًا من تمرير مُدخل المستخدم مباشرة، نمرره في مصفوفة بوصفها الوسيط الثاني. وتتولى `pg` الباقي.

</div>

استدعِ الدالتين أعلاه في المتحكمات المعنية (قد تكون أسماء دوالك مختلفة وغير ذلك. المهم أن تفهم كيف تُستدعى دوال قاعدة البيانات):

```javascript
const db = require("../db/queries");

async function getUsernames(req, res) {
  const usernames = await db.getAllUsernames();
  console.log("Usernames: ", usernames);
  res.send("Usernames: " + usernames.map(user => user.username).join(", "));
}

async function createUsernameGet(req, res) {
  // render the form
}

async function createUsernamePost(req, res) {
  const { username } = req.body;
  await db.insertUsername(username);
  res.redirect("/");
}

module.exports = {
  getUsernames,
  createUsernameGet,
  createUsernamePost
};
```

جرّب تطبيقك، ونأمل أن يعمل كما هو متوقع.

### ملء قاعدة البيانات عبر سكربت {#populate-the-db-via-a-script}

ربما لاحظتَ مدى إرهاق إنشاء جدول وملئه بالبيانات. لحسن الحظ، لدينا قوة الشيفرة (code) وNode بجانبنا، فلنؤتمت ذلك عبر سكربت. أنشئ ملفًا جديدًا `db/populatedb.js`.

```javascript
#! /usr/bin/env node

const { Client } = require("pg");

const SQL = `
CREATE TABLE IF NOT EXISTS usernames (
  id INTEGER PRIMARY KEY GENERATED ALWAYS AS IDENTITY,
  username VARCHAR ( 255 )
);

INSERT INTO usernames (username) 
VALUES
  ('Bryan'),
  ('Odin'),
  ('Damon');
`;

async function main() {
  console.log("seeding...");
  const client = new Client({
    connectionString: "postgresql://<role_name>:<role_password>@localhost:5432/top_users",
  });
  await client.connect();
  await client.query(SQL);
  await client.end();
  console.log("done");
}

main();
```

سجّل الدخول إلى صدفة PostgreSQL، واتصل بقاعدة بيانات `top_users`، وأسقط جدول `usernames`:

```sql
DROP TABLE usernames;
```

يمكنك بعد ذلك تشغيل هذا السكربت عبر `node db/populatedb.js`، أو إضافته بوصفه [سكربتًا في package.json](https://stackoverflow.com/a/36433748) (بالإنجليزية).

لاحظ أن السكربت مصمَّم ليُشغَّل مرة واحدة فقط.

#### قواعد البيانات المحلية مقابل قواعد الإنتاج {#local-vs-production-dbs}

رائع! لقد تعلمتَ للتو كيف تُعدّ قاعدة بيانات محلية وتستخدمها مع PostgreSQL. قواعد البيانات المحلية مثالية للتطوير لأنها توفر تفاعلات أسرع وتعديلات أسهل ولا تتطلب اتصالًا بالإنترنت. وهذا يجعلها مفيدة بصورة خاصة عند بناء النماذج الأولية أو اختبار ميزات جديدة.

وعندما تكون مستعدًا لجعل مشروعك عامًا، ستحتاج إلى الانتقال إلى قاعدة بيانات إنتاج مستضافة على خادم خارجي مستقل عن جهازك المحلي. وتتيح قاعدة بيانات الإنتاج إمكانية الوصول عالميًا والقابلية للتوسع وأمانًا أكثر متانة. ومعظم مزودي الاستضافة المقدَّمين في [درس النشر](https://www.theodinproject.com/lessons/node-path-nodejs-deployment) يقدمون أيضًا خدمات قواعد البيانات. والآن وقد عرفنا الفرق، لنرَ كيف يمكننا ملء قاعدة بيانات إنتاج.

#### ملء قواعد بيانات الإنتاج {#populating-production-dbs}

لقد ثبّتنا معلومات اتصال قاعدة بياناتنا المحلية في السكربت. ولذلك لا يملأ السكربت إلا قاعدة بياناتنا المحلية. نحتاج إلى طريقة لملء قاعدة بيانات الإنتاج لدينا أيضًا. ومن الطرائق لفعل ذلك استخدام متغيرات البيئة، مع أن هذا يؤدي إلى متاعب غير ضرورية. لماذا؟ لأنه الآن لا يمكن للسكربت ملء قاعدة بيانات الإنتاج إلا على خادم الإنتاج، أي سنحتاج إلى الوصول إلى سطر أوامر خادم الإنتاج لتشغيل السكربت. أو يمكننا أن نعدّل ملف البيئة خلسةً ليشير إلى قاعدة بيانات الإنتاج ونشغّل السكربت على جهازنا، ثم نعيده كما كان.

ينبغي أن نهدف إلى جعل سكربتنا مستقلًا قدر الإمكان عن قاعدة شيفرتنا.

نهج أقل إزعاجًا بكثير هو تقديم معلومات الاتصال وسيطًا للسكربت. وبهذه الطريقة يمكننا تشغيل السكربت لقاعدة البيانات المحلية وقاعدة الإنتاج على جهازنا. ويمكنك الوصول إلى الوسائط عبر [process.argv](https://nodejs.org/docs/latest/api/process.html#processargv) (بالإنجليزية).

```bash
# populating local db 
node db/populatedb.js <local-db-url>

# populating production db
# run it from your machine once after deployment of your app & db
node db/populatedb.js <production-db-url>
```

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. تصفّح سريعًا [توثيق pg](https://node-postgres.com/) (بالإنجليزية). المكتبة نفسها خفيفة، وكذلك توثيقها. لا تحتاج إلى قراءة كل شيء، استخدمه أساسًا مرجعًا.
1. حدّث المشروع أعلاه الذي كنا نعمل عليه.
    1. نفّذ متغيرات البيئة لمعلومات اتصال قاعدة البيانات.
    1. أضف وظيفة بحث عبر معاملات الاستعلام في مسار index. فمثلًا، ينبغي أن يعيد `GET /?search=sup` جميع أسماء المستخدمين التي تحتوي على `sup`. لا تنفّذ هذا في JavaScript، فينبغي إجراء البحث في SQL.
    1. أضف مسارًا جديدًا `GET /delete`. ينبغي أن يعرض صفحة فيها نموذج يطلب من المستخدم تأكيد رغبته في حذف جميع أسماء المستخدمين من قاعدة البيانات. وينبغي أن يرسل إرسال النموذج طلب `POST /delete` يحذف جميع أسماء المستخدمين.
1. في مشروع لوحة الرسائل المصغّرة السابق، نفّذنا رسائل عابرة باستخدام مصفوفة، أي أن الرسائل كانت تُعاد ضبطها عند إعادة تشغيل الخادم. نريد استمرارية للبيانات. عُد إلى هذا المشروع ونفّذه بقاعدة بيانات PostgreSQL و`pg`.
   - انشر قاعدة بيانات جديدة على خدمة استضافة تختارها، واحصل على معلومات اتصالها.
   - أنشئ جدول `messages`، واملأه بالبيانات إن شئت. وينبغي أن يتم ذلك عبر سكربت.
   - أضف متغيرات البيئة اللازمة، وأنشئ مجمّعًا (pool)، ونفّذ دوال قاعدة البيانات المطلوبة.
   - وبينما أنت في ذلك، أضف أيضًا تحققًا مناسبًا من صحة مُدخلات المستخدم على جانب الخادم.

</div>
