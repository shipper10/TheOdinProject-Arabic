### مقدمة {#introduction}

كما تعلمنا في الدرس التمهيدي، Node.js هو في حقيقته JavaScript فقط. لذلك فإن الفهم الأساسي لـ JavaScript ضروري لفهم Node. ولهذا السبب ننصح بشدة بأخذ [مقرر JavaScript](https://www.theodinproject.com/paths/full-stack-javascript/courses/javascript) المطلوب مسبقًا قبل المتابعة في هذا المقرر.

سيأخذك هذا الدرس عبر دليل تعليمي يعلّمك الوحدات (modules) والدوال الأساسية التي تحتاجها لتبدأ العمل مع Node.js. أما المشروع الذي يأتي في نهاية هذا القسم فسيطلب منك استخدام Node لإنشاء موقع بسيط يتضمن صفحات `Index` و`About` و`Contact Me`. لذا أثناء تعلّم مواضيع هذا الدرس، ابحث عن الأشياء التي قد تساعدك في إكمال المشروع.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- اشرح بعض الاستخدامات الشائعة لـ Node.js.
- أنشئ واستخدم وحدات في Node.js (المضمنة وتلك التي ينشئها المستخدم).
- أعدّ خادم ويب أساسيًا باستخدام Node.js مع وحدة HTTP.
- اقرأ الملفات وأنشئها وحدّثها واحذفها من Node.js.
- استخدم وحدة URL لتحليل عنوان url وتقسيمه إلى أجزاء مقروءة.
- افهم كيفية استخدام NPM.
- أنشئ أحداثك الخاصة وأطلقها واستمع إليها.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

<div class="lesson-note" markdown="1">

#### إشعار مهم {#important-notice}

أزال فريق NodeJS.dev مؤخرًا قدرًا كبيرًا من المحتوى من موقعهم. وكانت عدة صفحات من المحذوفة مرتبطة في هذا الدرس. وإلى أن نجد بديلًا لذلك المحتوى، سنربط مباشرة بملفات markdown في مستودعهم على GitHub. قد يبدو التنسيق غريبًا بعض الشيء، لكن المحتوى ينبغي أن يبقى بالجودة نفسها.

</div>

لنغص في الموضوع ونبدأ النظر في شيفرة Node من جانب الخادم! سننتقل بين الدروس في توثيق [NodeJS.org](https://nodejs.org/en/learn) (بالإنجليزية) الذي ينبغي أن تتابعه.

1. تعلّم [كيفية تشغيل سكربتات Node.js من الطرفية](https://nodejs.org/en/learn/command-line/run-nodejs-scripts-from-the-command-line) (بالإنجليزية).
1. وحدة HTTP
   - تعلّم [كيفية إجراء طلبات HTTP باستخدام Node](https://nodejs.org/learn/getting-started/fetch) (بالإنجليزية).
   - اطّلع على توثيق [وحدة http في Node](https://nodejs.org/api/http.html) (بالإنجليزية). وبخاصة `http.createServer`. يعرض التوثيق معاملات اختيارية يمكنها قبولها قد تستخدمها وقد لا تستخدمها. أما الآن، فكل ما تحتاج إلى معرفته أن دالة `createServer` تنشئ خادم HTTP يقبل معالجات (handlers) ستُنفَّذ في كل مرة يصلنا فيها طلب.
1. نظام الملفات
   - أولًا، ألقِ نظرة على [وحدة fs](https://github.com/nodejs/nodejs.dev/blob/aa4239e87a5adc992fdb709c20aebb5f6da77f86/content/learn/node-js-modules/node-module-fs.en.md) (بالإنجليزية) التي نستخدمها بكثافة للعمل مع الملفات في Node.
   - ثم لنبدأ [كتابة الملفات باستخدام Node](https://nodejs.org/en/learn/manipulating-files/writing-files-with-nodejs) (بالإنجليزية).
   - وأخيرًا، سنتعلم [قراءة الملفات باستخدام Node](https://nodejs.org/en/learn/manipulating-files/reading-files-with-nodejs) (بالإنجليزية).
1. صنف URL
   - اطّلع على هذا [التوثيق عن صنف URL](https://nodejs.org/api/url.html#url_the_whatwg_url_api) (بالإنجليزية). جرّب نماذج الشيفرة لترى كيف تعمل!
1. الأحداث
   - تابع قسم [Event Emitter](https://nodejs.org/en/learn/asynchronous-work/the-nodejs-event-emitter) (بالإنجليزية).
   - اطّلع على [وحدة الأحداث events في Node](https://github.com/nodejs/nodejs.dev/blob/aa4239e87a5adc992fdb709c20aebb5f6da77f86/content/learn/node-js-modules/node-module-events.en.md) (بالإنجليزية).

</div>
