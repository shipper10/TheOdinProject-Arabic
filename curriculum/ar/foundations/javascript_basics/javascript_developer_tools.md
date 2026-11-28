### مقدمة {#introduction}

معرفة كيفية استخدام أدوات المطوّر (Developer Tools) داخل متصفحك مهارة مهمة لأي مطوّر ويب. فأدوات المطوّر مفيدة في تشغيل شيفرة JavaScript، وتعديل أنماط HTML وCSS دون الحاجة إلى إعادة تحميل الصفحة، وعرض بيانات الأداء. كما أنها توفّر عليك الكثير من الوقت. والبدء باستخدامها لا يمكن أن يكون أسهل من ذلك. ينبغي أن تكون على دراية باستخدامها في تصحيح الأخطاء والعمل على HTML وCSS، فلنلقِ نظرة على كيفية استفادتنا منها عند كتابة JavaScript.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- تغيير حجم شاشة موقع ما باستخدام أدوات المطوّر.
- عرض DOM وتغييره.
- تصحيح أخطاء JavaScript (debugging).
- استخدام نقاط التوقف (breakpoints).
- عرض HTML وتعديله في تبويب Elements.
- عرض لوحة الموارد (Resources Panel) لمعرفة السكربتات التي تعمل في موقع ما.
- إضافة حالة زائفة (pseudostate) في CSS إلى فئة (class).
- عرض خصائص CSS بالترتيب الأبجدي.
- عرض نموذج الصندوق (Box Model) لأي عنصر وتعديله في Chrome DevTools.
- عرض الصفحة في وضع الطباعة.
- تفعيل فئات CSS أو تعطيلها.
- محاكاة استعلامات الوسائط (media queries) في وضع الجهاز (Device Mode).

### فتح DevTools {#opening-devtools}

هناك ثلاث طرق لفتح قائمة Chrome DevTools:

1. من `Chrome Menu` > `More Tools` > `Developer Tools`
1. انقر بزر الفأرة الأيمن في أي مكان على صفحة ويب واختر `Inspect`
1. استخدم اختصار لوحة المفاتيح <kbd>F12</kbd> أو <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>C</kbd> (على Mac: <kbd>Opt</kbd> + <kbd>Cmd</kbd> + <kbd>C</kbd>)

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

حدّثت Google بعض الأقسام المطلوبة في الدروس التعليمية أدناه، وتغيّرت بعض العناصر أو لم تعد موجودة، لكن يمكنك مع ذلك المتابعة باستخدام الوظائف والأدوات نفسها التي تغطيها. فمثلًا قد يُطلَب منك فحص زر لم يعد موجودًا في الصفحة، ويمكنك مع ذلك المتابعة وفحص العناصر الموجودة دون أي مشكلة.

1. أكمل هذا [الدرس عن تصحيح الأخطاء في Chrome](https://javascript.info/debugging-chrome) من JavaScript.info (بالإنجليزية).
1. توجّه إلى [وثائق Chrome DevTools](https://developer.chrome.com/docs/devtools/) من Google (بالإنجليزية). تغطي الأقسام الفرعية التالية ما ستستخدم أدوات المطوّر من أجله 95% من الوقت. لا يلزمك حفظها، فالغرض فقط أن تكوّن وعيًا بكيفية تصحيح الأخطاء في المتصفح. ولا تتردد في العودة إليها كلما احتجت إلى البحث عن شيء:
   - CSS
      1. [عرض CSS وتغييرها](https://developer.chrome.com/docs/devtools/css/)
      1. [مرجع ميزات CSS](https://developer.chrome.com/docs/devtools/css/reference/)
   - [البدء في عرض DOM وتغييره](https://developer.chrome.com/docs/devtools/dom/)
   - JavaScript
      1. [أنواع نقاط التوقف المختلفة](https://developer.chrome.com/docs/devtools/javascript/breakpoints/)

1. اطّلع على [نظرة عامة على وحدة تحكم Chrome DevTools](https://developer.chrome.com/docs/devtools/console/) (بالإنجليزية) لتتعرّف على وحدة التحكم (console) وكيفية استخدامها.

</div>
