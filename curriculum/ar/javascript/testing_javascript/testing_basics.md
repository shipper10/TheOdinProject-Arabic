### مقدمة {#introduction}

التطوير المبني على الاختبارات (Test Driven Development)، أو TDD اختصارًا، أمر *كبير* الأهمية في مشهد التطوير الحديث. وهو مفهوم قدّمناه منذ زمن في قسم الأساسيات مع تمارين JavaScript. والفكرة الرئيسية أنك تبدأ العمل على شيفرتك بكتابة اختبارات آلية *قبل* كتابة الشيفرة التي تُختبر. وللعمل بهذه الطريقة فوائد كثيرة، سنتناولها كلها في المصادر أدناه.

هناك العديد من أنظمة تشغيل الاختبارات المتاحة في JavaScript: [Mocha](https://mochajs.org/) و[Jasmine](https://jasmine.github.io/) و[Tape](https://github.com/substack/tape) و[Jest](https://jestjs.io/) على سبيل المثال لا الحصر. ولحسن الحظ، فإن صيغة كل منها متشابهة جدًا. فلكل منها مجموعته الخاصة من الميزات الخاصة، لكن الصيغة الأساسية شبه متطابقة، ولذلك لا يهم في النهاية أيها تستخدم. بل إن اختيار المكتبة التي نستخدمها في هذا المنهج كان صعبًا إلى حد كبير!

سيتمحور هذا الدرس حول **Jest**. فقد وجدنا أن لديه من أفضل المصادر في شرح اختبار JavaScript، إضافة إلى توثيق رائع. وفي النهاية، كتابة الاختبارات أقل ارتباطًا بالصيغة وأكثر ارتباطًا بفلسفة TDD. وأهم المسائل هي معرفة **لماذا** نكتب الاختبارات و**ماذا** نختبر لا كيف.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- اشرح أساسيات TDD.
- ابدأ العمل مع Jest.
- اكتب اختبارات أساسية.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اقرأ عن [العملية الأساسية وفوائد TDD](https://web.archive.org/web/20211123190134/http://godswillokwara.com/index.php/2016/09/09/the-importance-of-test-driven-development/) (بالإنجليزية).
1. شاهد على الأقل أول 3 فيديوهات من [سلسلة فيديوهات Unit Testing in JavaScript](https://www.youtube.com/playlist?list=PL0zVEGEvSaeF_zoW9o66wa_UCNE3a7BEr) (بالإنجليزية).
1. تابع [الدرس التعليمي Getting Started في Jest](https://jestjs.io/docs/getting-started) (بالإنجليزية) حتى تصل إلى قسم «Additional Configuration». يوفّر Jest أيضًا متغيرات عامة مثل `test` و`expect`، لكن إذا كنتَ تستخدم ESLint فستحتاج إلى استيرادها صراحةً في ملفات الاختبار لديك لتجنب أخطاء الفحص (linting) (راجع قسم «Using ESLint» في الدرس نفسه).

   <div class="lesson-note lesson-note--tip" markdown="1">

   #### استخدام عبارات الاستيراد import من ES6 مع Jest {#using-es6-import-statements-with-jest}

   افتراضيًا، لن يتعرف الإصدار الحالي من Jest على ESM، ولهذا سترى أدلتهم تستخدم صيغة CJS (مثل `module.exports`). ولكي تتمكن من استخدام ESM مع Jest، ستحتاج إلى فعل ما يلي:

   1. ثبّت `@babel/preset-env` (وقت كتابة هذا الدرس، يتطلب Jest الإصدار Babel v7 وليس متوافقًا بعد مع الإصدار الأحدث v8):

      ```bash
      npm install --save-dev @babel/preset-env@^7
      ```

   1. أنشئ ملف `babel.config.js` في جذر المشروع بالمحتويات التالية:

      ```javascript
      export default {
        presets: [["@babel/preset-env", { targets: { node: "current" } }]],
      };
      ```

   سيتيح لك هذا كتابة صيغة `import`/`export` الخاصة بـ ESM بدلًا من `require`/`module.exports`؛ ولا تحتاج إلى تغيير أي شيء آخر في الدليل ويمكن تشغيل Jest كالمعتاد. وخلف الكواليس، سيحوّل Babel شيفرة ESM إلى CJS قبل تشغيل Jest (ولن يكتب فوق ملفاتك الفعلية لأن كل هذا يحدث في الذاكرة).

   </div>

1. اقرأ ونفّذ ما في وثيقة [Using Matchers](https://jestjs.io/docs/using-matchers) (بالإنجليزية) على موقع Jest الرئيسي. وهي توضح بعض الدوال المفيدة الأخرى التي يمكنك استخدامها في اختباراتك.
1. تشرح هذه المقالة المزيد عن [لماذا وكيف وقيمة TDD](https://web.archive.org/web/20260824053151/https://jrsinclair.com/articles/2016/one-weird-trick-that-will-change-the-way-you-code-forever-javascript-tdd/) (بالإنجليزية)، وتتضمن أيضًا أمثلة رائعة عن كيفية تطبيقه.

</div>
