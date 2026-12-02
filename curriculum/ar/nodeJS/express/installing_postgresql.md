### مقدمة {#introduction}

استمرارية البيانات (data persistence) جزء لا يتجزأ من الغالبية العظمى من تطبيقات الويب. وتتحقق استمرارية البيانات عبر قواعد البيانات. وقدرتك على فهم كيفية هيكلة قاعدة بياناتك الخاصة وبنائها والاستعلام عنها من المهارات المهمة لأي مطور متكامل (full-stack).

فمثلًا، تأمل The Odin Project. أين يُخزَّن اسم المستخدم الخاص بك؟ أين تُخزَّن تقديمات المشاريع؟ أين يُخزَّن محتوى هذا الدرس الذي تقرؤه الآن؟ نعم، في قاعدة بيانات!

لقد اخترنا [PostgreSQL](https://www.postgresql.org/) (بالإنجليزية) قاعدةَ بياناتنا المفضلة للمنهج. وكل معرفة SQL تعلمتها في المقرر السابق ينبغي أن تكون قابلة للنقل إلى PostgreSQL. وسنتعلم أيضًا أشياء جديدة خاصة بـ PostgreSQL. شاهد [فيديو المقدمة الممتع والقصير عن PostgreSQL من Fireship](https://www.youtube.com/watch?v=n2Fluyr3lbc) (بالإنجليزية).

في هذا الدرس سنثبّت PostgreSQL، وفي الدرس التالي سنتعلم كيف نستخدمها في تطبيق Express لدينا.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- صدفة PostgreSQL.
- كيف تثبّت PostgreSQL.

### صدفة PostgreSQL {#postgresql-shell}

<div class="lesson-note lesson-note--critical" markdown="1">

#### أكمل مقرر SQL {#complete-the-sql-course}

تأكد من أنك أكملت [مقرر SQL](https://www.theodinproject.com/paths/full-stack-javascript/courses/databases).

يفترض هذا الدرس وجميع الدروس اللاحقة أنك تفهم صيغة SQL ومفاهيمها.

</div>

صدفة PostgreSQL، المعروفة أيضًا باسم psql، واجهة أمامية قائمة على الطرفية لـ PostgreSQL تتيح للمستخدمين تنفيذ استعلامات SQL تفاعليًا وإدارة قاعدة البيانات.

وهي تأتي عادةً مع تثبيت PostgreSQL ويمكن الوصول إليها عبر سطر الأوامر. ويشمل نطاقها تشغيل الاستعلامات، وإنشاء هياكل قاعدة البيانات وتعديلها، والتفاعل مع قاعدة البيانات في بيئة سطر الأوامر، كما توفر psql عددًا من الأوامر الوصفية (meta-commands) وميزات متنوعة شبيهة بالصدفة لتسهيل كتابة السكربتات وأتمتة طيف واسع من المهام.

وتقع قاعدة البيانات التي تستخدم طرفية psql داخل نظام الملفات أو الجهاز المحلي، لأن PostgreSQL تخزّن قواعد البيانات في ملفات عادية داخل نظام الملفات. وقد يختلف الموقع الافتراضي لمجلد البيانات بين أنظمة التشغيل المختلفة.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. بحسب نظام التشغيل الذي تستخدمه، اتبع دليل تثبيت PostgreSQL المناسب أدناه:
   - [Linux](https://github.com/TheOdinProject/curriculum/tree/main/nodeJS/express/installation_guides/postgresql/linux.md "PostgreSQL installation for Linux")
   - [macOS](https://github.com/TheOdinProject/curriculum/tree/main/nodeJS/express/installation_guides/postgresql/macos.md "PostgreSQL installation for macOS")

</div>
