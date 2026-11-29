### مقدمة {#introduction}

خلال الدروس القليلة القادمة سنتناول شبكة CSS (CSS Grid) ونجعل تخطيطات الصفحات أسهل بكثير. سنلقي أولًا نظرة سريعة على Flexbox (هل تتذكر Flexbox!؟) ثم نتعلّم عن Grid.

ستريك الدروس التالية كيف تنشئ شبكة، وتضع عناصر الشبكة في مواضعها، وتستخدم بعض الخصائص المتقدمة. ثم سنلقي نظرة أعمق على الفرق بين Flexbox وGrid. وفي النهاية نعمل على بناء مشروع لوحة معلومات (dashboard) باستخدام Grid.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- مقارنة الأساسيات بين Flexbox وGrid.
- وصف موقف يُستخدم فيه Grid بدلًا من Flexbox.

### نظرة إلى الوراء على flex {#a-look-back-at-flex}

تعلّمتَ الكثير عن Flexbox في مقرر الأساسيات (Foundations). وإذا كنتَ تستخدم Flex بين الحين والآخر في أثناء ذلك، فسيكون هذا القسم تذكيرًا سريعًا قبل أن ندخل في Grid. أما إذا كنتَ تائهًا تمامًا في Flex، فقد يفيدك أن ترجع إلى [دروس Flex](https://www.theodinproject.com/lessons/foundations-introduction-to-flexbox) مرة أخرى لتلحق بالركب.

غطّت دروس Flex كيفية وضع العناصر على طول [محوري flex (الرئيس والمتقاطع)](https://www.theodinproject.com/lessons/foundations-axes) وكيفية ضبط [محاذاة flex](https://www.theodinproject.com/lessons/foundations-alignment) لها. كما تعلّمتَ [كيف تجعل عناصر flex تنمو أو تنكمش أو تغيّر حجمها](https://www.theodinproject.com/lessons/foundations-growing-and-shrinking). وهذا هو الجمال الحقيقي في Flexbox، إذ يمكن للعناصر أن «تتمدد» (flex) لتتسع أو تنكمش.

ستتذكر أنه يمكنك محاذاة صف جميل من عناصر flex هكذا:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="XWeJbRy" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/XWeJbRy">
  Single Row | CSS Flexbox</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

أو عمود هكذا:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="MWEYwoX" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/MWEYwoX">
  Single Column | CSS Flexbox</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

وفي التخطيطات أحادية البعد، يوفر Flex أداة مريحة دون الاضطرار إلى الاعتماد على الطفو (floats) أو حيل CSS لمحاذاة عناصرك محاذاة صحيحة.

أما في التخطيطات ثنائية الأبعاد، فقد تعلّمتَ قليلًا عن `flex-wrap` التي تتيح لك أخذ عناصر flex لديك والتفافها إلى السطر التالي. ويمكن فعل ذلك إما بصف يلتف إلى صف آخر، وإما بعمود يلتف إلى عمود آخر.

هل تتذكر كم استمتعتَ بحل تخطيط البطاقات في هذا التمرين؟

[![النتيجة المطلوبة لتمرين flex (flex-exercise-desired-outcome.png)](https://i.postimg.cc/vZ81HMkB/flex-exercise-desired-outcome.png)](https://github.com/TheOdinProject/css-exercises/tree/main/foundations/flex/07-flex-layout-2)

نعلم أنه كان تمرينًا محبِطًا، لكن هذا جزء من الهدف. فبينما يتيح لك Flexbox بناء تخطيط من الصفوف والأعمدة معًا، فإنه ليس سهلًا دائمًا.

لكن إعداد تخطيط ثنائي الأبعاد من البطاقات سيكون أسهل بكثير باستخدام شبكة CSS:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="KKXwpZR" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/KKXwpZR">
  2D Layout | CSS Grid</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

### ما هو grid؟ {#what-is-grid}

رغم أن Grid وحدة (module) أحدث في CSS، فإن أداة التخطيط هذه ظلت قيد التطوير زمنًا طويلًا. وهذه معلومة طريفة: بدأ Dr. Bert Bos، أحد مبتكري CSS المشاركين (ولا صلة له بـ Wes Bos)، العمل على نموذج التخطيط هذا في عام 1996. وقد استُلهمت الفكرة من استخدام التخطيطات الشبيهة بالشبكات في أشكال أخرى من الوسائط مثل الصحف والمجلات. وبعد سنوات من العروض التوضيحية الدقيقة والتطوير، أُدخلت شبكة CSS أخيرًا إلى جميع المتصفحات الرئيسة في عام 2017.

وكما رأينا أعلاه، كثيرًا ما يُشاد بـ Grid لسهولة وضع العناصر في تخطيط ثنائي الأبعاد. لكن يمكن استخدام Grid في التخطيطات أحادية البعد أيضًا. ومن مزايا ذلك للمطورين أنهم إذا بدأوا بصف واحد فقط من العناصر، فيمكنهم إضافة صفوف أخرى لاحقًا.

ستلاحظ كثيرًا من أوجه التشابه بين Flex وGrid. فكلاهما يستخدم حاويات أب فيها عناصر أبناء. ولهما أسماء خصائص متشابهة للمحاذاة والتموضع. لكنك ستصادف أيضًا كثيرًا من الفروق بينهما وكثيرًا من الآراء حول كيفية استخدام كل وحدة. فمثلًا، إذا كنتَ تعاني في جعل عناصر Flex كلها متطابقة الحجم بالتساوي، فيمكن لـ Grid أن يجعل هذا النوع من التخطيط أسهل بكثير.

وعند مراجعة المصادر الأقدم، ضع في اعتبارك أن الفروق بين Flex وGrid قد تتغير أيضًا مع تحديث هاتين الوحدتين. ومن أبرز مميزات شبكة CSS استخدام الخاصية `gap` التي سنتناولها في الدرس التالي. وكانت هذه الخاصية متاحة لـ Grid فقط، لكنها الآن مدعومة مع Flex أيضًا.

ورغم أن بعض الناس ظنوا أن شبكة CSS جاءت لتحل محل Flexbox، فستتعلّم بحلول نهاية هذه الدروس أن Grid مجرد أداة أخرى في الحقيبة. بل إن لكل وحدة من هاتين الوحدتين حالات استخدام خاصة بها، وستجد أيضًا أن من المفيد الجمع بين Flex وGrid. لكننا سنغطي كل ذلك في الدرس الختامي. أما أولًا فستتعلّم كيف تصنع شبكة فعلًا!

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. مفاجأة! لا توجد مهمة! ستتعلّم الكثير في الدروس القادمة فواصل المسير.

</div>
