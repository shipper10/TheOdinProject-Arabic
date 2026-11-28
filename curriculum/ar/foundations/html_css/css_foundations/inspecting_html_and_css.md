### مقدمة {#introduction}

القدرة على فحص HTML وCSS وتصحيح أخطائهما أمر حاسم في تطوير الواجهات الأمامية. سيأخذنا هذا الدرس عبر أدوات مطوّري Chrome (Chrome Dev Tools)، التي تتيح لك رؤية معلومات تفصيلية عن عناصرك وقواعد CSS، إضافة إلى مساعدتك في إيجاد المشكلات في شيفرتك وإصلاحها.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- ستعرف كيف تصل إلى مفتش العناصر (element inspector).
- ستعرف كيف تحدد عناصر معيّنة وتفحصها.
- ستعرف كيف تختبر HTML وCSS في المفتش.

### المفتش (inspector) {#the-inspector}

لفتح المفتش، يمكنك النقر بزر الفأرة الأيمن على أي عنصر في صفحة ويب والنقر على "Inspect" أو الضغط على F12. جرّب ذلك الآن لترى HTML وCSS المستخدمتين في هذه الصفحة.

لا تُصَب بالإرهاق من كل الأدوات التي تراها الآن! في هذا الدرس، نريد التركيز على لوحتي Elements وStyles.

### فحص العناصر {#inspecting-elements}

في لوحة Elements، يمكنك رؤية بنية HTML الكاملة لصفحتك. ويمكنك النقر على أي من العناصر في هذه اللوحة لتحديد ذلك العنصر بعينه. وبدلًا من ذلك، يمكنك النقر على أيقونة «تحديد العنصر» في أعلى اليسار (الموضحة في الصورة أدناه)، ثم تمرير المؤشر فوق أي عنصر في الصفحة.

![أيقونة المفتش (Inspector Icon)](https://cdn.statically.io/gh/TheOdinProject/curriculum/e7ab90e044fba9f8ef9b5915c62221e2822b102b/foundations/html_css/css-foundations/inspecting-html-and-css/imgs/00.jpg)

عند تحديد عنصر، سيعرض تبويب Styles جميع الأنماط المطبّقة حاليًا، إضافة إلى أي أنماط يجري تجاوزها (ويُشار إليها بخط يتوسط النص). فمثلًا، إذا استخدمتَ المفتش للنقر على كلمة "Your" في عنوان "Your Career in Web Development Starts Here" في [الصفحة الرئيسية لـ TOP](https://www.theodinproject.com/home)، فسترى على الجانب الأيمن جميع الأنماط المؤثرة حاليًا في العنصر، كما هو موضح أدناه (لا تقلق بشأن صيغة `var()` فهي غير ذات صلة بهذه النقطة):

![نمط متجاوَز (Overwritten style)](https://cdn.statically.io/gh/TheOdinProject/curriculum/e7ab90e044fba9f8ef9b5915c62221e2822b102b/foundations/html_css/css-foundations/inspecting-html-and-css/imgs/01.jpg)

### اختبار الأنماط في المفتش {#testing-styles-in-the-inspector}

تتيح لك لوحة Styles أيضًا تحرير الأنماط مباشرةً في المتصفح. يمكنك النقر داخل أي محدِّد فردي لإضافة قاعدة جديدة أو النقر على خاصية أو قيمة موجودة لتعديلها. وعند فعل ذلك، تستجيب صفحة الويب بالتغييرات في الوقت الفعلي. ولن يؤثر هذا في الشيفرة المصدرية في محرر النصوص، لكنه مفيد للغاية لاختبار خصائص وقيم مختلفة بسرعة دون الحاجة إلى إعادة تحميل الصفحة مرارًا وتكرارًا.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اطّلع على الأقسام التالية من [الوثائق الرسمية لـ Chrome DevTools](https://developers.google.com/web/tools/chrome-devtools) (بالإنجليزية):

   - [نظرة عامة على Devtools](https://developer.chrome.com/docs/devtools/overview/): لا تنتقل إلى أي صفحات أخرى مرتبطة هنا؛ فقط تعرّف على *ما* الأدوات المتاحة في DevTools، بدلًا من كيفية استخدامها كلها الآن.
   - [فتح Chrome DevTools](https://developer.chrome.com/docs/devtools/open/): مشابه لما تناولناه أعلاه، لكن مع بعض الإضافات الجميلة.
   - [البدء في عرض DOM وتغييره](https://developer.chrome.com/docs/devtools/dom/): تخطَّ أي جزء يستخدم وحدة تحكم JavaScript.
   - [عرض CSS وتغييرها](https://developer.chrome.com/docs/devtools/css): احرص على متابعة أي تعليمات تفاعلية عمليًا!

</div>
