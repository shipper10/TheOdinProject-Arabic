### مقدمة {#introduction}

هل سئمتَ من كتابة استعلامات SQL الخام في مشاريعك؟ في هذا الدرس سنتحدث عن مُعيِّنات الكائنات العلائقية (Object Relational Mappers، واختصارها ORM). المُعيِّنات أدوات تتيح لك معالجة البيانات في قاعدة بياناتك وتُستخدم على نطاق واسع في صناعة البرمجيات. وسنتعمق في أحد المُعيِّنات الشائعة في بيئة Node.js: [Prisma ORM](https://www.prisma.io/orm) (بالإنجليزية).

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- ما هي مُعيِّنات ORM ولماذا تُستخدم.
- التعريف بـ Prisma ORM.
- وصف ميزات Prisma ORM.

### تحديات كتابة SQL الخام {#challenges-with-raw-sqlin}

مع المشروعين اللذين أنجزتهما سابقًا، ربما واجهتَ إرهاق استعلامات SQL الخام. لنناقش بإيجاز بعض هذه التحديات.

#### شيفرة أكثر بكثير {#so-much-more-code}

هل تحتاج إلى عبارة `SELECT`؟ رائع، اكتب استعلامًا. هل تحتاج إلى عبارة `SELECT` لجدول مختلف؟ اكتب استعلامًا آخر. أو إذا كانت حواسك البرمجية تنبّهك، يمكنك إنشاء دالة مساعدة لـ `SELECT`. لكنك الآن تحتاج إلى عبارة `SELECT` لأعمدة محددة؟ سيتعين عليك تعديل الدالة المساعدة. وماذا عن المرشحات والفرز؟ فهمتَ الفكرة.

كرّر ما سبق لاستعلامات الإدراج وجميع تنويعاتها. أو يمكنك أن تسلك اتجاهًا مختلفًا. أنشئ وحدات لكل كيان. فمثلًا، ستحتوي وحدة الكتب على:

```javascript
class Book {
  async getBooks(filters) {}
  async getBookById(id) {}
  async createBook(data) {}
  async updateBook(id, data) {}
  async deleteBook(id) {}
  async getBookAuthors(id) {}
  async getBookGenres(id) {}
  // and so on
}
```

أو يمكنك المزج بين النهجين. أنشئ صنف `Database` وورّث منه في أصناف كياناتك. أو إن كنتَ تفضّل التركيب (composition)، وتريد التعامل مع الدوال النقية فقط.

والآن كرّر هذا مرارًا لكل كيان، عبر مشاريع متعددة. فهمتَ الفكرة. ويمكن القول إن كتابة مزيد من الشيفرة ليست سيئة بالضرورة، فأنت تتعلم وتتدرب، وهي كذلك فعلًا. وهي كافية للمشاريع الفردية، بل نقترح أن تستكشف الأفكار أعلاه. لكن حين تعمل ضمن فرق ومع برمجيات واسعة النطاق، يصبح من الضروري وجود طريقة معيارية للتفاعل مع قاعدة البيانات، سواء بمكتبة خارجية أو بحل محلي الصنع. وستدرك كم يساعدك مُعيِّن ORM حقًا على التركيز على كتابة الشيفرة الحيوية للعمل.

<div class="lesson-note lesson-note--tip" markdown="1">

#### أعد هيكلة مشاريعك السابقة {#refactor-your-previous-projects}

إذا لم تطبّق أيًّا من الأنماط أعلاه في مشاريعك السابقة، فنوصي بشدة بالعودة وإعادة هيكلتها. وقد ينتهي بك الأمر بمُعيِّن ORM مصغّر جدًا لمشروعك. وسيساعدك هذا على تقدير كيف سيجعل المُعيِّن الحقيقي حياتك أسهل بصورة أفضل قليلًا.

</div>

#### التنقل في قاعدة الشيفرة {#navigating-the-codebase}

حين تتم جميع تفاعلات قاعدة البيانات بـ SQL الخام، لا يوجد في قاعدة الشيفرة أي مكان يمكنك منه فهم جداول قاعدة البيانات وعلاقاتها وأنواع بيانات أعمدتها. وقد يتعين عليك تسجيل الدخول إلى قاعدة بياناتك لتفهم ما تفعله قاعدة الشيفرة. ولبلوغ فهم تقني للمشروع، تعتمد الآن على قاعدة الشيفرة وعلى الوصول إلى قاعدة البيانات معًا.

تحل معظم المُعيِّنات هذه المشكلة بجلب تعريفات قاعدة البيانات إلى قاعدة الشيفرة. ويسمى هذا «المخطط» (schema). وهذا يتيح لك إلقاء نظرة سريعة على مخطط جدول وفهم ما فيه من أعمدة وما إلى ذلك.

#### تعديل بيانات الإنتاج {#altering-production-data}

تتغير قواعد البيانات حتمًا مع تطور متطلبات المشروع. فقد يتعين عليك إضافة عمود جديد أو ملء جدول جديد ببيانات موجودة. وفي المصطلحات التقنية يسمى هذا ترحيلًا (migration). وبدون مُعيِّن ORM أو مكتبة مشابهة، ستكتب هذه الترحيلات يدويًا، وهو أمر عرضة للأخطاء ومرهق. أما مُعيِّنات ORM فتوحّد الترحيلات عبر سجلات تغيير (changelogs)، ولها عمليات للتعامل مع التعارضات. صحيح أنك لن تجري ترحيلات كثيرة في مشاريع المنهج، لكنك حين تعمل بصورة احترافية قد تفعل ذلك كل يوم أو يومين.

### التعريف بـ Prisma ORM {#introducing-prisma-orm}

تحل مُعيِّنات ORM تقريبًا جميع نقاط الألم المذكورة أعلاه، لكن الأمر ليس ورديًا بالكامل. فقد يكون هناك منحنى تعلم لفهم تفاصيل المُعيِّن كاملة، وبعضها لا يدعم حتى جميع ميزات SQL دعمًا كاملًا. ومع هذه العيوب، قد يكون استخدام ORM مجديًا للغاية.

في منظومة Node.js هناك *الكثير* من مُعيِّنات ORM للاختيار بينها، ولم يستقر المجتمع بعدُ على خيار رئيسي. وقد قررنا تغطية [Prisma ORM](https://www.prisma.io/orm) (بالإنجليزية) في المنهج بسبب شعبيته ودعم مجتمعه.

لدى Prisma ORM جميع الميزات التي نحتاجها لإكمال هذا المنهج وأكثر. ويتكون Prisma ORM من عدة مكتبات، لذا يمكننا استخدام npm لتثبيت أيٍّ منها يحتاجه تطبيقنا. وسنبدأ بمناقشة بعض ميزاته، ثم نربط بأدلة Prisma ORM الرسمية لمساعدتك على البدء.

### مخطط Prisma (Prisma Schema) {#prisma-schema}

مخطط Prisma ملف ستعرّف فيه نماذجك (models). فمثلًا، لننظر في جدول الرسائل في تطبيق دردشة:

```text
model Message {
   id        Int      @id @default(autoincrement())
   content   String   @db.VarChar(255) 
   createdAt DateTime @default(now())
   author    User     @relation(fields: [authorId], references: [id])
   authorId  Int     
}

model User {
   // user's fields
}
```

هناك مجموعة من الأشياء الجديدة هنا. تُكتب ملفات مخطط Prisma بلغة مخطط Prisma (Prisma Schema Language). ويمكنك أن ترى أنه لا توجد فقط تعريفات أعمدة الجدول، بل أيضًا علاقة بجدول آخر معرَّفة داخل نموذج `Message`. وستتعلم المزيد عن هذا في قراءات المهمة.

يقع ملف المخطط هذا في قاعدة شيفرتك ويُتتبَّع بنظام التحكم في الإصدارات. ويمكنك أن تخمّن الآن مدى فائدة ذلك.

### عميل Prisma (Prisma Client) {#prisma-client}

العميل مكتبة منفصلة ستستخدمها للتفاعل مع قاعدة بياناتك. وعميل Prisma مميز قليلًا لأنه مخصص لمخططك. أمم... ماذا؟

```javascript
// instantiate the client
import { PrismaClient } from '@prisma/client';
const prisma = new PrismaClient();

// when creating a new message
await prisma.message.create({
   data: {
      content: 'Hello, world!',
      authorId: 1
   }
})

// when fetching all messages
const messages = await prisma.message.findMany();
```

لاحظ كائن `prisma.message`؟ كيف عرف عميل Prisma أن هناك نموذج `message`؟ بمجرد أن تنشئ ملف المخطط أو تحدّثه، كل ما عليك فعله هو تشغيل

```bash
npx prisma generate
```

في سطر الأوامر، وسيولّد Prisma ORM العميل لك. ويستطيع العميل معالجة جميع أنواع الاستعلامات: الربط (joins) والمرشحات والفرز والترقيم (pagination) وغيرها.

وقد تكون لديك استعلام معقد لا تستطيع ببساطة إتقانه عبر عميل Prisma، أو قد تشعر براحة أكبر في كتابة استعلام خام، ويمكنك فعل ذلك أيضًا. فعميل Prisma يدعم الاستعلامات الخام كذلك.

### ترحيلات Prisma (Prisma Migrate) {#prisma-migrate}

Prisma migrate أداة تساعدك على إجراء ترحيلات قاعدة البيانات. لن تستخدمها كثيرًا في المنهج، لكن من الجيد أن تكون على علم بها. فحين تقرر تغيير المخطط بأي شكل، تشغّل ترحيل Prisma لتطبيق تغييرات المخطط على قاعدة البيانات. وتُتتبَّع هذه التغييرات في مجلد `migrations` في قاعدة شيفرتك.

<div class="lesson-note lesson-note--warning" markdown="1">

#### قيود Prisma ORM {#prisma-orm-limitations}

في [درس استخدام PostgreSQL](https://www.theodinproject.com/lessons/nodejs-using-postgresql)، تعلمنا عن أعمدة الهوية (Identity columns). توصي PostgreSQL باستخدام أعمدة الهوية لأنها تتوافق مع معيار SQL. أما Prisma ORM فلا يدعم هذه الأعمدة، وسينشئ بدلًا منها [أنواعًا تسلسلية (Serial Types)](https://www.postgresql.org/docs/16/datatype-numeric.html#DATATYPE-SERIAL) (بالإنجليزية) خاصة بـ PostgreSQL. ومن المرجح ألا يؤثر هذا في مشاريعك، لكن قد يكون من المهم إبقاؤه في ذهنك. اطّلع على هذه الإجابة على Stackoverflow لوصف موجز عن [الفرق بين Serial وIdentity](https://stackoverflow.com/a/55300741/1882858) (بالإنجليزية).

</div>

<div class="lesson-note lesson-note--tip" markdown="1">

#### إضافة Prisma الرسمية في Visual Studio Code {#official-prisma-extension-on-visual-studio-code}

إذا كنتَ تستخدم VS Code، فقد ترغب في تثبيت [إضافة Prisma الرسمية لـ VS Code](https://marketplace.visualstudio.com/items?itemName=Prisma.prisma) (بالإنجليزية) للحصول على ميزات مثل تلوين الصيغة (syntax highlighting) والإكمال التلقائي (IntelliSense) وفحص المخطط (linting) وتنقل أسهل بين النماذج. وهي تجعل العمل مع ملفات مخطط Prisma أكثر متعة بكثير.

</div>

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اتبع [البدء السريع مع Prisma v7 ORM وPostgreSQL](https://www.prisma.io/docs/v7/prisma-orm/quickstart/postgresql) (بالإنجليزية)، الذي يغطي الترحيلات والمخطط وعميل Prisma.

   <div class="lesson-note" markdown="1">

   #### جعل Prisma يعمل مع JavaScript {#getting-prisma-to-work-with-javascript}

   قررت Prisma مؤخرًا مواصلة دعم Typescript فقط. وهذا يعني أننا سنحتاج إلى تعديل دليل البدء السريع الخاص بهم ليعمل مع JavaScript.

   أثناء متابعتك لدليل Prisma للبدء السريع، عدّل خطوات الدليل كما هو موضح أدناه.

   **الخطوة 1:** تخطَّ هذه الأوامر:

   ```bash
   npm init
   npm install typescript tsx @types/node --save-dev
   npx tsc --init
   ```

   **الخطوة 2:** لا تحتاج إلى تثبيت `@types/pg`. وإذا ظهر لك تحذير بشأن "install scripts not yet covered by allowScripts"، فيمكنك تجاهله بأمان لأن Prisma سينفّذ الإجراءات اللازمة في خطوة لاحقة على أي حال.

   **الخطوة 3:** نحن لا نستخدم Typescript، لذلك سنتخطى هذه الخطوة تمامًا.

   **الخطوة 4:** نريد استخدام مولّد `prisma-client-js` بدلًا من الافتراضي، لذا أضف `--generator-provider prisma-client-js` إلى أمر تهيئة Prisma. ونحن لا نريد أيضًا تثبيت أي ميزات ذكاء اصطناعي من فهرس Prisma Skills افتراضيًا، لذا أضف `--no-skills` للانسحاب منها:

   ```bash
   npx prisma init --datasource-provider postgresql --output ../generated/prisma --generator-provider prisma-client-js --no-skills
   ```

   وسنعيد تسمية `prisma7.config.ts` إلى `prisma7.config.js` أيضًا.

   **الخطوتان 5 و6:** لا تغييرات ضرورية.

   **الخطوة 7:** بدلًا من `lib/prisma.ts`، أنشئ `lib/prisma.js`. ويجب أيضًا إضافة امتداد الملف `.js` عند استيراد `PrismaClient` في ذلك الملف:

   ```javascript
   import { PrismaClient } from '../generated/prisma/client.js';
   ```

   **الخطوة 8:** ينبغي تسمية الملف المنشأ `script.js`، وعند استيراد `prisma` في ذلك الملف، أضف امتداد الملف `.js`، بحيث يكون السطر الأول:

   ```javascript
   import { prisma } from './lib/prisma.js';
   ```

   ولتشغيل السكربت، شغّل `node script.js`.

   **الخطوة 9:** لا تغييرات ضرورية.

1. اقرأ المقالات التالية من توثيق Prisma. حاول البرمجة مع الأمثلة. لا تقلق إن لم تترسخ الأمور بعد، فسنتدرب على Prisma *كثيرًا* في المشاريع القادمة.
   - [What is Prisma ORM?](https://www.prisma.io/docs/orm/v7) (بالإنجليزية)
   - [Prisma schema overview](https://www.prisma.io/docs/orm/v7/prisma-schema/overview) (بالإنجليزية)
   - [Data models](https://www.prisma.io/docs/orm/v7/prisma-schema/data-model/models) (بالإنجليزية)
   - [Relations](https://www.prisma.io/docs/orm/v7/prisma-schema/data-model/relations) (بالإنجليزية)
   - [Prisma client CRUD](https://www.prisma.io/docs/orm/v7/prisma-client/queries/crud) (بالإنجليزية)
   - [Raw SQL](https://www.prisma.io/docs/orm/v7/prisma-client/using-raw-sql) (بالإنجليزية)
   - [Prisma migrate getting started](https://www.prisma.io/docs/orm/v7/prisma-migrate/getting-started) (بالإنجليزية)
   - [Prisma migrate mental model](https://www.prisma.io/docs/orm/v7/prisma-migrate/understanding-prisma-migrate/mental-model) (بالإنجليزية)
   - [Data migrations](https://www.prisma.io/docs/guides/v7/database/data-migration) (بالإنجليزية)

</div>

### مصادر إضافية {#additional-resources}

يحتوي هذا القسم على روابط مفيدة لمحتوى ذي صلة. وهو غير إلزامي، فاعتبره مكمّلًا.

- [Prisma Crash Course](https://www.youtube.com/watch?v=CYH04BJzamo) (بالإنجليزية) من Traversy Media.
