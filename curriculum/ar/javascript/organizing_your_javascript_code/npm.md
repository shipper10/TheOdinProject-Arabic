### مقدمة {#introduction}

في الدرس السابق، تعلمنا عن وحدات ES6 والصيغة المستخدمة لاستيراد الأشياء وتصديرها بين الوحدات. وكلما بنينا تطبيقات أكبر وأعقد، قد لا نريد كتابة *كل شيء* بأنفسنا. فقد نرغب في استيراد شيفرة من جهات خارجية (third party) لتتولى بعض الأمور عنا، وقد تتراوح من دوال مساعدة كتبها آخرون إلى أطر عمل (frameworks) كاملة نبني تطبيقنا داخلها. ولكي نعثر على هذه الحزم الخارجية ونستوردها بسهولة، نحتاج إلى مساعدة مدير حزم (package manager) مثل npm!

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- فهم ما هو npm.
- فهم الغرض من الملف `package.json`.

### npm {#npm}

**npm** (بحروف صغيرة!) هو مدير حزم - أي مستودع ضخم للإضافات (plugins) والمكتبات والأدوات الأخرى، ويوفر لنا أداة سطر أوامر يمكننا استخدامها لتثبيت هذه الأدوات (التي نسميها "حزمًا" packages) في تطبيقاتنا. وبعدها تكون شيفرة كل الحزم المثبتة لدينا محليًا، ويمكننا استيرادها في ملفاتنا. بل يمكننا حتى نشر شيفرتنا الخاصة على npm!

ربما تتذكر تثبيت npm في مقرر الأساسيات من أجل تثبيت إطار اختبار Jest لإنجاز تمارين JavaScript. ومن المفارقات أن [npm لا يعني "Node Package Manager"](https://www.npmjs.com/package/npm#is-npm-an-acronym-for-node-package-manager) (بالإنجليزية)، مع أنك سترى الإشارة إليه بهذا الاسم كثيرًا.

وإذا كنتَ في مسار Full Stack Ruby on Rails، فقد تعرّفتَ أصلًا على Yarn، وهو مدير حزم آخر لـJavaScript. أما في هذا المقرر فسنستخدم npm.

مع ازدياد تعقيد تطبيقاتنا والحاجة إلى المزيد والمزيد من الملفات (سواء أكانت ملفاتنا أم ملفات من حزم ثبّتناها واستوردناها)، قد يصبح التعامل مع كثير من هذه الاعتماديات (dependencies) مزعجًا إلى حد ما، خصوصًا عند تحديث الحزم. وقد يزداد الأمر إزعاجًا إذا أخذنا في الحسبان أننا قد ننتهي بإرسال *كثير* من ملفات JavaScript ليحمّلها المتصفح. وفي الدرس التالي سنقدّم أدوات التجميع (bundlers)، وهي أدوات تتيح لنا كتابة عدة ملفات يكون العمل معها أفضل لنا، ثم تجميعها معًا في ملفات أقل وأصغر هي التي ستُرسل في النهاية إلى المتصفح.

### package.json {#packagejson}

يدور npm حول ملف يسمى `package.json`. وهو ملف JSON يحتوي على معلومات عن مشروعنا، مثل اسمه أو أي اعتماديات وأرقام إصداراتها. ويستطيع npm قراءة هذا الملف وفعل أشياء مثل تثبيت كل الاعتماديات المدرجة بالإصدارات الصحيحة، وتشغيل الأوامر التي ضبطتَها بوصفها سكربت npm (سنتناول سكربتات npm في درس لاحق).

فمثلًا، هذا هو ملف `package.json` الخاص بمستودع منهج The Odin Project الذي يضم كل ملفات الدروس (بما فيها هذا الدرس الذي تدرسه الآن):

```json
{
  "name": "curriculum",
  "version": "1.0.0",
  "description": "[The Odin Project](https://www.theodinproject.com/) (TOP) is an open-source curriculum for learning full-stack web development. Our curriculum is divided into distinct courses, each covering the subject language in depth. Each course contains a listing of lessons interspersed with multiple projects. These projects give users the opportunity to practice what they are learning, thereby reinforcing and solidifying the theoretical knowledge learned in the lessons. Completed projects may then be included in the user's portfolio.",
  "scripts": {
    "lint": "markdownlint-cli2",
    "fix": "markdownlint-cli2 --fix"
  },
  "license": "CC BY-NC-SA 4.0",
  "devDependencies": {
    "markdownlint-cli2": "^0.12.1"
  }
}
```

هناك الكثير هنا ولا نحتاج إلى فهمه كله بعد. والمقصود أنك لو نسخت مستودع المنهج (clone) وشغّلتَ `npm install`، فسيقرأ npm ملف `package.json` هذا ويرى أنه يحتاج إلى تثبيت الحزمة `markdownlint-cli2`. وبعد تثبيت هذه الحزمة، ستتمكن من تشغيل أي من السكربتين اللذين يستخدمان تلك الحزمة. ومستودع المنهج نفسه لا يحتوي فعليًا على شيفرة الحزمة `markdownlint-cli2`، إذ يستطيع أي شخص ينسخ المستودع تشغيل `npm install` ليجلب npm الشيفرة له.

وفي مشاريعنا الخاصة، حين نستخدم npm لتثبيت حزم جديدة (أو إلغاء تثبيت أي منها!)، سيحدّث تلقائيًا ملف `package.json` لدينا بأي تفاصيل جديدة. وسنرى ذلك عمليًا في الدرس التالي حين نقدّم تجميع الوحدات باستخدام حزمة تسمى Webpack.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اقرأ قليلًا أكثر عن npm والحزم والاعتماديات:
   1. [تثبيت الحزم باستخدام npm](https://docs.npmjs.com/downloading-and-installing-packages-locally) (بالإنجليزية).
   1. اقرأ عن [ملف `package.json`](https://docs.npmjs.com/creating-a-package-json-file) (بالإنجليزية)، وهو الملف الذي يخزّن كثيرًا من معلومات تطبيقنا.
   1. تسمى أي حزم نثبّتها "اعتماديات" (dependencies)، لكن إذا كانت بعض الحزم تُستخدم فقط أثناء عملية التطوير ولا تلزم شيفرتها للتطبيق الذي يراه المستخدم (مثل إطار الاختبار Jest)، فنسميها [اعتماديات التطوير (development dependencies)](https://dev.to/mshertzberg/demystifying-devdependencies-and-dependencies-5ege) (بالإنجليزية).
1. إليك [درسًا تاريخيًا صغيرًا رائعًا عن JavaScript وإدارة الحزم عبر ملفات متعددة](https://peterxjang.com/blog/modern-javascript-explained-for-dinosaurs.html) (بالإنجليزية). اقرأ فقط حتى "Using a JavaScript module bundler (webpack)"، لأننا سنتناول أدوات التجميع وwebpack في الدرس التالي.

</div>
