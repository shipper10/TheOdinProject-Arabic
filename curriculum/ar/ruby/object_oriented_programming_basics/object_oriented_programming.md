### مقدمة {#introduction}

لقد أنهيت لبنات Ruby الأساسية، رائع! والآن حان وقت الدخول إلى الجزء الممتع... كيف نجمع هذه اللبنات بأكثر الطرق كفاءةً وأناقةً لإنتاج البرامج التي نود كتابتها؟

المفاهيم التي ستتعلمها هنا أقل ارتباطًا في الغالب بـ Ruby نفسها وأوسع انطباقًا على أي لغة كائنية التوجه. وذلك لأن المفاهيم الأساسية هي كذلك فعلًا... أساسية. لا تكرر نفسك. قسّم شيفرتك إلى وحدات (modules). اجعل فئاتك ودوالك تفعل شيئًا واحدًا فقط. اعرض أقل ما يمكنك من واجهاتك للعالم. لا تجعل الدوال أو الفئات تعتمد بشدة بعضها على بعض. ستحتاج هذه الأمور إلى بعض الوقت والتدرب لتطبيقها بفاعلية، لكنك ستخطو بالفعل خطوة كبيرة نحو إنشاء شيفرة عالية الجودة بمجرد إنهاء هذا القسم.

هناك مشروعان في قسم أساسيات البرمجة كائنية التوجه (OOP) هذا، لكن هذا لا يعني أنك ستستخدم OOP في هذين المشروعين فقط. فـ Ruby لغة كائنية التوجه، لذا من المهم استخدام OOP في جميع المشاريع المتبقية.

هناك الكثير من القراءة في هذا الدرس، لذا نشجعك على كتابة الشيفرة مع كل مثال. وإذا وجدت مثالًا لا تفهمه، فاطلب المساعدة في القناة `#ruby-help` في [خادم Discord الخاص بنا](https://discord.gg/fbFCkYabZB). ولتستفيد إلى أقصى حد من كل مثال، حاول تطبيق ما تعلمته بإضافة وظائف مماثلة بنفسك.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- ستتعلم عن الفئات (classes).
- ستتعلم عن الدوال (methods).
- ستتعلم عن النطاق (scope).

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اقرأ الكتاب الإلكتروني [Object Oriented Programming with Ruby](https://launchschool.com/books/oo_ruby) (بالإنجليزية) من Launch School.
1. اقرأ هذه المقالات المعززة لـ Erik Trautman:
    - [Ruby Explained: Classes](http://www.eriktrautman.com/posts/ruby-explained-classes) (بالإنجليزية)
    - [Ruby Explained: Inheritance and Scope](http://www.eriktrautman.com/posts/ruby-explained-inheritance-and-scope) (بالإنجليزية)
1. اقرأ مقالة [Object Relationships in Basic Ruby](https://medium.com/@marcellamaki/object-relationships-in-basic-ruby-1af5773fff48) (بالإنجليزية) لترى مثالًا على كيفية تفاعل فئتين.
1. اقرأ [فصل Bastard عن معالجة الأخطاء](http://ruby.bastardsbook.com/chapters/exception-handling/) (بالإنجليزية) لتعزيز فهمك للتعامل مع الأخطاء.
1. أجرِ هذا [الاختبار عن مقدمة البرمجة كائنية التوجه](http://www.codequizzes.com/ruby/beginner/intro-object-oriented-programming) وهذا [الاختبار عن الوحدات والفئات والوراثة](http://www.codequizzes.com/ruby/beginner/modules-classes-inheritance) (بالإنجليزية) من Code Quizzes.

</div>
