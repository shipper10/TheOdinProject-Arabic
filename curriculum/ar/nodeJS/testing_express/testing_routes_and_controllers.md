### مقدمة {#introduction}

اختبار الوحدات (Unit Testing) مهم لأسباب كثيرة لا نحتاج على الأرجح إلى تغطيتها الآن. فإذا كنتَ قد درست منهج JavaScript الأساسي لدينا فقد صادفتَ اختبار الوحدات بالفعل، وليس الغرض من *هذا* الدرس تعليمك فلسفة كتابة الاختبارات أو آلياتها، بل كيف تنطبق على تطبيقات Express وواجهاتها البرمجية.

وإذا لم تنهِ [منهج JavaScript للواجهة الأمامية](https://www.theodinproject.com/paths/full-stack-javascript/courses/javascript) لدينا، فعُد وألقِ نظرة على تلك الدروس قبل المتابعة.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- استخدام الوحدة `supertest` لاختبار مسارات/متحكمات Express.
- وصف كيف يتعامل SuperTest مع تطبيق Express الخاص بنا.
- شرح الوظائف التي توفرها `superagent` لـ SuperTest.
- وصف الغرض من المعامل `done`.
- شرح وظيفة الدالة `.expect()` وفهمها فهمًا راسخًا.
- الإلمام بتوثيق `supertest` ودوالها.

### اختبار المسارات باستخدام supertest {#routes-testing-with-supertest}

أهم متطلب أساسي لاختبار أي شيء في شيفرتك هو أن يكون في وحدة مُصدَّرة (exported module). وهذا ينطبق على الوسائط المخصصة وعلى مساراتك/متحكماتك على حد سواء، لذا فأول ما عليك فعله هو فصل هذه الأشياء في وحدات خاصة بها إن لم تكن كذلك بالفعل.

وفي حالة المسارات، تعرف بالفعل كيف تفعل ذلك باستخدام Express.Router. وفيما يلي مثال بسيط جدًا.

```javascript
//// app.js
const express = require("express");
const app = express();

app.use(express.urlencoded({ extended: false }));

const indexRouter = require("./index");
app.use("/", indexRouter);

app.listen(3000, (error) => {
  if (error) {
    throw error;
  }
  console.log("running");
});
```

```javascript
//// index.js
const express = require("express");
const index = express.Router();

const array = [];

index.get("/", (req, res) => {
  res.json({ name: "frodo" });
});

index.get("/test", (req, res) => res.json({ array }));

index.post("/test", (req, res) => {
  array.push(req.body.item);
  res.send('success!');
});

module.exports = index;
```

يعرّف هذان الملفان، `app.js` و`index.js`، مسارين أو أكثر ثم يُعدّان تطبيق Express ويشغّلانه. ولسنا بحاجة في الوقت الحالي إلى اختبار `app.js` لأنه لا يحتوي إلا على شيفرة تبدأ تطبيق Express وتشغّله! فهو لا يتضمن أي منطق خاص بنا، لذا لا نحتاج إلى اختباره. أما `index.js` فهو *يتضمن* بعض الأشياء التي نريد اختبارها.

ولتسهيل اختبار هذه المسارات فعليًا سنستخدم مكتبة تسمى [SuperTest](https://github.com/visionmedia/supertest) (بالإنجليزية)، ولألفة صيغة الاختبار سنستخدمها مع Jest في أمثلة هذا الدرس. فثبّت `npm install jest supertest --save-dev`، ولحين اكتمال التثبيت خذ بضع دقائق لتصفح ملف README في مستودع SuperTest على Git (الرابط أعلاه).

هذا ملف الاختبار لدينا:

```javascript
const index = require("../index");

const request = require("supertest");
const express = require("express");
const app = express();

app.use(express.urlencoded({ extended: false }));
app.use("/", index);

test("index route works", done => {
  request(app)
    .get("/")
    .expect("Content-Type", /json/)
    .expect({ name: "frodo" })
    .expect(200, done);
});

test("testing route works", done => {
  request(app)
    .post("/test")
    .type("form")
    .send({ item: "hey" })
    .then(() => {
      request(app)
        .get("/test")
        .expect({ array: ["hey"] }, done);
    });
});
```

لنمرّ عليه قطعة قطعة.

في البداية علينا استيراد الوحدة التي نختبرها، وهي هنا الملف `index.js` المذكور أعلاه.

```javascript
const index = require("../index");
```

بعد ذلك نضمّن `supertest` و`express` معًا. نُعدّ تطبيق Express جديدًا ثم نستخدم موجّه index الذي استوردناه سابقًا. والسبب في أننا نُجري هذا الإعداد هنا هو أننا لا نمسّ ملف `app.js` الأصلي فعليًا. والسبب الرئيس لفعل ذلك بهذه الطريقة هو تجنب استدعاء الأمر `app.listen` وبدء خادمنا، لكنه مفيد أيضًا لأنه يتيح لنا في التطبيقات الأكبر تخطي بعض خطوات الإعداد الاختيارية وتضمين ما نحتاجه فقط لأغراض الاختبار. وفي مجموعة اختبارات أكبر، قد يكون من المفيد فصل هذا الجزء في ملف خاص به يُستورد في كل ملف اختبار.

```javascript
const request = require("supertest");
const express = require("express");
const app = express();

app.use(express.urlencoded({ extended: false }));
app.use("/", index);
```

الاختبارات نفسها مباشرة نسبيًا بفضل مكتبة SuperTest! تذكّر أننا استوردنا supertest بصفتها الدالة `request` التي نستخدمها كما هو موضح أدناه. نستدعيها على تطبيق Express الذي أنشأناه للتو، ونمرر إليها مسارنا، ثم نستخدمها للتأكد من أن الاستجابات تطابق الأنواع والمحتوى الذي نتوقعه.

لاحظ المعامل `done` الذي يُمرَّر إلى دالة رد نداء الاختبار. تستخدمه معظم مكتبات الاختبار للإشارة إلى اكتمال الاختبار في حالة العمليات غير المتزامنة. وهنا يتيح لنا SuperTest تمريره إلى آخر `.expect` ويستدعيه نيابةً عنا. شكرًا يا SuperTest!

```javascript
test("index route works", done => {
  request(app)
    .get("/")
    .expect("Content-Type", /json/)
    .expect({ name: "frodo" })
    .expect(200, done);
});
```

اختبارنا الثاني مشابه جدًا للأول، لكنه يختبر الدالة `post`. يمكنك (وينبغي لك) قراءة جميع الدوال الممكنة في ملف README الخاص بـ SuperTest، لذا لن نخوض في تفاصيل كل خطوة هنا. أما الجزء الأخير فهو مهم لنا. فبحلول هذه المرحلة من مسيرتك مع JavaScript ينبغي أن تكون على دراية بالوعود (Promises)، لذا ينبغي أن تكون صيغة `.then()` مألوفة. ففي هذه الحالة ننتظر انتهاء طلب POST ثم نستدعي طلب GET عند حل ذلك الوعد، للتحقق من أن العنصر قد أُضيف إلى المصفوفة.

```javascript
test("testing route works", done => {
  request(app)
    .post("/test")
    .type("form")
    .send({ item: "hey" })
    .then(() => {
      request(app)
        .get("/test")
        .expect({ array: ["hey"] }, done);
    });
});
```

لو كنا نستخدم قاعدة بيانات حقيقية هنا، فسنرغب في فعل شيء مشابه باستخدام قاعدة بيانات اختبار أو قاعدة بيانات وهمية (mock). وسنتحدث عن إعداد شيء كهذا في درس منفصل. ويكفي أن نقول الآن إنك لا تريد تشغيل شيفرة الاختبار على قاعدة بيانات الإنتاج!

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. تأكد من قراءة [توثيق SuperTest](https://github.com/forwardemail/supertest) (بالإنجليزية).
1. يعتمد SuperTest في الواقع على مشروع آخر ذي صلة يسمى SuperAgent. فأي دالة يمكنك استدعاؤها في SuperAgent يمكنك استدعاؤها أيضًا من SuperTest، لذا ستحتاج إلى إلقاء نظرة على [توثيق SuperAgent](https://forwardemail.github.io/superagent/) (بالإنجليزية) أيضًا.

</div>
