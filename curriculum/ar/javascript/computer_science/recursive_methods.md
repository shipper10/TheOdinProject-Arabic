### مقدمة {#introduction}

التعاود (Recursion) هو فكرة أن تستدعي الدالة نفسها. هذا كل ما في الأمر. ويُستخدم لأخذ مشكلة كبيرة وبدء تفكيكها إلى أجزاء أصغر فأصغر ("فرّق تسُد" - Divide and Conquer) ومواصلة تغذية حلولها إلى الدالة الأصلية حتى يتحقق نوع من الجواب وتنفك السلسلة كلها.

من [مقالة ويكيبيديا عن خوارزميات فرّق تسُد](http://en.wikipedia.org/wiki/Divide_and_conquer_algorithm) (بالإنجليزية):

> In computer science, divide and conquer (D&C) is an important algorithm design paradigm based on multi-branched recursion. A divide and conquer algorithm works by recursively breaking down a problem into two or more sub-problems of the same (or related) type, until these become simple enough to be solved directly. The solutions to the sub-problems are then combined to give a solution to the original problem.

وهناك أيضًا طريقة صحيحة وأخرى خاطئة لاستخدام التعاود. فالحقيقة أن أي مشكلة تستطيع حلها بالتعاود يمكنك أيضًا حلها باستخدام المكرِّرات (iterators) التي تعرفها وتحبها. فإذا وجدتَ نفسك تقول "لماذا لم أستخدم حلقة `while` هنا؟" فعلى الأرجح كان ينبغي لك ذلك. ولن ينتهي بك الأمر غالبًا إلى استخدام حل تعاودي لمشكلة ما، لكن ينبغي أن تكوّن إحساسًا بالحالات التي قد يكون فيها فكرة جيدة. وبعض المشكلات أيضًا تتفكك إلى أجزاء كثيرة جدًا وترهق ذاكرة حاسوبك تمامًا. فهناك توازن.

في هذا الدرس القصير ستتاح لك فرصة تعلّم المزيد عن متى وكيف تستخدم التعاود، ثم في المشروع التالي ستتاح لك فرصة تطبيق بعض ذلك (لأنه على الأرجح لن يترسخ فعلًا إلى أن تتاح لك فرصة تجربته).

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- فهم لماذا التعاود تقنية مفيدة لحل المشكلات الكبيرة.
- إدراك حدود استخدام الحلول التعاودية.
- تحديد أنواع المشكلات التي يكون حلها أفضل باستخدام الحلقات بدلًا من التعاود.
- تعلّم ما المقصود بمفهوم "العمق التعاودي" (recursive depth).
- فهم ما هو "تجاوز المكدس" (stack overflow) (المفهوم، لا الموقع).
- تعلّم لماذا يرتبط تجاوز المكدس بالمشكلات التعاودية.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اقرأ هذه [مقدمة عن التعاود](https://javascript.info/recursion) (بالإنجليزية). ولا يلزمك إكمال التمارين في نهاية المقالة.
1. شاهد هذا [الشرح للتعاود من Web Dev Simplified](https://www.youtube.com/watch?v=6oDQaB2one8) (بالإنجليزية).
1. شاهد [5 Simple Steps for Solving Any Recursive Problem](https://www.youtube.com/watch?v=ngCos392W4w) (بالإنجليزية).
1. شاهد هذا [الفيديو عن التعاود](https://www.youtube.com/watch?v=mz6tAJMVmfM) (بالإنجليزية) من CS50.
1. اقرأ [قسم "Implementation Issues" في مقالة الويكي](http://en.wikipedia.org/wiki/Divide_and_conquer_algorithm#Implementation_issues) (بالإنجليزية) لتحصل على نظرة عامة على بعض حدود التعاود.
1. اذهب إلى [مجلد `computer_science/recursion/` في مستودع تمارين JavaScript الخاص بـThe Odin Project](https://github.com/TheOdinProject/javascript-exercises/tree/main/computer_science/recursion) (بالإنجليزية) وأكمل كل تمرين بالترتيب. وتأكد من مراجعة ملف README لكل تمرين قبل إنجازه. وإن لزم الأمر، فارجع إلى ملف README الخاص بالمستودع للحصول على تعليمات عامة عن النسخ (fork) والاستنساخ (clone) واستخدام التمارين.

   <div class="lesson-note lesson-note--tip" markdown="1">

   #### استخدم مصحح الأخطاء! {#use-a-debugger}

   قد يكون تتبع ما يجري في دالة تعاودية طبقةً بعد طبقة صعبًا إلى حد ما، فلا تعرّض نفسك لذلك! وإذا لم تكن قد استفدتَ من مصحح الأخطاء (debugger) عند حل بعض المشكلات (وستكون قد فاتك الكثير إن لم تفعل!)، فهذا وقت مناسب كأي وقت آخر للتعرف عليه لأنه قد يجعل تتبع تدفق الشيفرة أسهل بكثير.

   </div>

</div>
