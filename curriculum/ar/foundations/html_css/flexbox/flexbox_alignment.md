### مقدمة {#introduction}

كل ما تناولناه حتى الآن في flexbox استخدم القاعدة `flex: 1` على جميع عناصر flex، وهي تجعل العناصر تنمو أو تنكمش بالتساوي لملء كل المساحة المتاحة. لكن هذا ليس التأثير المطلوب في كثير من الأحيان. فـ Flex مفيدة جدًا أيضًا لترتيب العناصر التي لها حجم محدد.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- ستتعلّم كيف تحاذي العناصر داخل حاوية flex رأسيًا وأفقيًا.

### المحاذاة {#alignment}

لنلقِ نظرة على مثال.

<p class="codepen" data-height="400" data-default-tab="html,result" data-slug-hash="MWoyBzR" data-editable="true" data-user="TheOdinProjectExamples" style="height: 400px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/MWoyBzR">
  flex-alignment example</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

ينبغي أن تستطيع الآن توقّع ما يحدث إذا وضعتَ `flex: 1` على `.item`. جرّبه قبل أن نواصل!

إضافة `flex: 1` إلى `.item` تجعل كل عنصر ينمو ليملأ المساحة المتاحة، لكن ماذا لو أردنا أن يبقى العرض نفسه، مع توزيع العناصر بصورة مختلفة داخل الحاوية؟ يمكننا فعل ذلك!

أزل `flex: 1` من `.item` وأضف `justify-content: space-between` إلى `.container`. ينبغي أن يعطيك ذلك شيئًا كهذا:

![المسافة بين العناصر (space between)](https://cdn.statically.io/gh/TheOdinProject/curriculum/495704c6eb6bf33bc927534f231533a82b27b2ac/html_css/v2/foundations/flexbox/imgs/07.png)

تحاذي `justify-content` العناصر على امتداد **المحور الرئيس**. وهناك بعض القيم التي يمكنك استخدامها هنا. ستتعلّم بقيتها في القراءات المطلوبة، لكن جرّب الآن تغييرها إلى `center`، وهي ينبغي أن توسّط الصناديق على امتداد المحور الرئيس.

ولتغيير موضع العناصر على امتداد **المحور المتقاطع** استخدم `align-items`. جرّب جعل الصناديق في منتصف الحاوية بإضافة `align-items: center` إلى `.container`. وتبدو النتيجة المطلوبة هكذا:

![متوسّطة (centered)](https://cdn.statically.io/gh/TheOdinProject/curriculum/495704c6eb6bf33bc927534f231533a82b27b2ac/html_css/v2/foundations/flexbox/imgs/08.png)

ولأن `justify-content` و`align-items` تعتمدان على المحورين الرئيس والمتقاطع لحاويتك، فإن سلوكهما يتغير عندما تغيّر flex-direction لحاوية flex. فمثلًا، عندما تغيّر `flex-direction` إلى `column`، تحاذي `justify-content` رأسيًا وتحاذي `align-items` أفقيًا. أما السلوك الأكثر شيوعًا فهو الافتراضي، أي أن `justify-content` تحاذي العناصر أفقيًا (لأن المحور الرئيس أفقي افتراضيًا)، و`align-items` تحاذيها رأسيًا. ومن أكبر نقاط التعثر التي يواجهها المبتدئون مع flexbox الارتباك عند تغيّر هذا السلوك.

#### الفجوة (Gap) {#gap}

من ميزات flex المفيدة جدًا الخاصية `gap`. فضبط `gap` على حاوية flex يضيف مسافة محددة بين عناصر flex، تشبه إضافة هامش (margin) إلى العناصر نفسها. وإضافة `gap: 8px` إلى المثال المتوسَّط أعلاه تعطي النتيجة أدناه.

<p class="codepen" data-height="300" data-default-tab="html,result" data-slug-hash="qBjZyea" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/qBjZyea">
  flex-alignment example</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

هناك المزيد لتتعلّمه في القراءة أدناه، لكنك عند هذه النقطة تستطيع بالتأكيد أن ترى مدى فائدة flexbox الهائلة. فبالخصائص التي غطّيناها وحدها، يمكنك بالفعل تركيب بعض التخطيطات المبهرة!

خذ وقتك في المرور على القراءة. سيكون فيها بعض المراجعة لما غطّيناه هنا، لكنها تتعمق أكثر وتتطرق إلى أشياء قليلة لم تُذكر بعد. لا تُجهد نفسك كثيرًا بمحاولة حفظ كل تفصيل صغير بعد؛ فقط اكتب الشيفرة مع الأمثلة وابذل جهدك لاستيعاب كل ما هو *ممكن* بـ flexbox. وسيكون عليك الرجوع إلى هذه المصادر مرة أخرى حين تصل إلى تمارين التدريب، لكن هذا مقبول تمامًا. وكلما استخدمتَ هذه الأشياء أكثر رسخت في ذهنك... وستستخدمها *باستمرار*. استمتع!

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. يغطي هذا [الدليل التفاعلي لـ Flexbox (Interactive Guide to Flexbox)](https://www.joshwcomeau.com/css/interactive-guide-to-flexbox/) (بالإنجليزية) الجميل كل ما تحتاج إلى معرفته. وسيساعد على ترسيخ المفاهيم التي تناولناها بالفعل بأمثلة ممتعة ومبتكرة حقًا. اقضِ بعض الوقت هنا، وبعضه ينبغي أن يكون مراجعة عند هذه النقطة، لكن الأسس هنا مهمة!
1. يُعدّ [دليل Flexbox من CSS Tricks](https://css-tricks.com/snippets/css/a-guide-to-flexbox/) (بالإنجليزية) مرجعًا كلاسيكيًا. والصور والأمثلة مفيدة للغاية. من الجيد أن تراجع الأجزاء 1-3 والجزء 5 (لا تقلق بشأن أجزاء استعلامات الوسائط، فسنغطيها لاحقًا في المقرر) ثم تضعه في المفضلة بوصفه ورقة غش رائعة للرجوع إليها مستقبلًا (أبقِه في متناول يدك لتمارين التدريب).
1. أكمل [Flexbox Froggy](https://flexboxfroggy.com/) (بالإنجليزية)، وهي لعبة صغيرة طريفة للتدرّب على تحريك الأشياء باستخدام flexbox.
1. أنجز التمارين في [مجلد `foundations/flex` في مستودع تمارين CSS](https://github.com/TheOdinProject/css-exercises/tree/main/foundations/flex) (تذكّر أن التعليمات في ملف README) بالترتيب:
    - `01-flex-center`
    - `02-flex-header`
    - `03-flex-header-2`
    - `04-flex-information`
    - `05-flex-modal`
    - `06-flex-layout`
    - `07-flex-layout-2`

    ملاحظة: يمكنك إيجاد حلول هذه التمارين في المجلد `solution` داخل كل تمرين.

</div>
