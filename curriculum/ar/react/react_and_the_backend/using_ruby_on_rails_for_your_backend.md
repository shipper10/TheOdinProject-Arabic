### مقدمة {#introduction}

لقد تعلمت الآن الكثير من JavaScript الممتعة، مما يتيح لك جعل مكونات مختلفة من صفحة HTML/CSS تتفاعل مع إجراءات المستخدم و/أو مدخلاته. هذا رائع! وكما رأيت، يمكنك بالفعل جعل تطبيقاتك تفعل أشياء رائعة كثيرة باستخدام JavaScript من جهة العميل فقط. لكنك ربما لاحظت أن هناك قطعة مهمة لا تزال ناقصة من اللغز: فما لم تستخدم [Local Storage](http://coding.smashingmagazine.com/2010/10/11/local-storage-and-how-to-use-it/) (بالإنجليزية)، «ينسى» تطبيقك تفضيلات المستخدم وأي تغييرات أخرى أُجريت بمجرد إعادة تحميل الصفحة.

ورغم أن Local Storage رائع، فإنه ليس مثاليًا: فهو يخزّن البيانات فقط على الحاسوب الذي يدخل منه المستخدم إلى الصفحة. ولا يسمح هذا النهج للتطبيق بأن «يتذكر» أي شيء حين يحاول المستخدم نفسه الدخول إليه مرة أخرى من جهاز مختلف. ولذلك ستحتاج إلى واجهة خلفية (backend) حقيقية.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- فهم الطرق المختلفة لاستخدام React في تطبيق Rails الخاص بنا.
- شرح كيفية تمرير البيانات من تطبيق Rails إلى React.
- تعلّم كيفية دمج React مع Rails والتعامل مع رمز CSRF.

### بناء واجهتك الخلفية الخاصة بـ Ruby on Rails {#building-your-own-backend-with-ruby-on-rails}

بما أنك تعلمت Ruby on Rails بالفعل في [مسار Ruby on Rails للتطوير الكامل (full-stack)](https://www.theodinproject.com/paths/full-stack-ruby-on-rails)، فالخطوة التالية بديهية: ستبني واجهتك الخلفية الخاصة بـ Rails! وتحضيرًا لذلك، أعد قراءة [درس Rails عن بناء API](https://www.theodinproject.com/lessons/ruby-on-rails-apis-and-building-your-own) (بالإنجليزية) لتنعش معلوماتك حول كيفية إعداد واجهة Rails خلفية قادرة على التعامل مع طلبات JSON.

هل انتهيت؟ جيد. والآن حان وقت التدرب على السماح لشيفرة JavaScript في واجهتك الأمامية بالتواصل مع واجهة Rails الخلفية باستخدام AJAX (طلبات HTTP غير متزامنة إلى خادم ويب باستخدام JavaScript دون الحاجة إلى إعادة تحميل الصفحة كاملة). سنغطي بعض أفضل الممارسات لتمرير البيانات من طرف إلى آخر وطرقًا مختلفة لدمج React مع Rails، وما عدا ذلك فالأمر متروك لك: لديك كل ما تحتاجه لتجميع هذه القطع الأخيرة من لغز تطوير الويب.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اقرأ مقالة thoughtbot [«How to integrate React with Rails 7»](https://thoughtbot.com/blog/how-to-integrate-react-rails) (بالإنجليزية) للحصول على نظرة عامة على الإمكانيات المختلفة.

1. اتبع الدرس التطبيقي [«How to Build a fullstack Rails 7 backend with React Frontend»](https://www.digitalocean.com/community/tutorials/how-to-set-up-a-ruby-on-rails-v7-project-with-a-react-frontend-on-ubuntu-20-04) (بالإنجليزية). وهو يوضح كيفية دمج React مع Rails عبر esbuild، وجلب البيانات من طبقة API من خلال طلب AJAX باستخدام Fetch API (تذكّر ما تعلمته في درس JavaScript [«Working with APIs»](https://www.theodinproject.com/lessons/javascript-working-with-apis) (بالإنجليزية))، والتعامل مع رمز CSRF في الطلبات غير GET.

</div>
