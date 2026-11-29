### مقدمة {#introduction}

يُفترض أنك الآن مرتاح مع محدِّدات CSS الأساسية ولا تجد صعوبة في الإمساك بالأشياء بحسب نوعها أو فئتها أو معرّفها (ID). لكن لتكون «جرّاح CSS» حقيقيًا، تحتاج أحيانًا إلى أدوات أكثر تخصصًا. في هذا الدرس سنتناول محدِّدات CSS المتقدمة ونريك كيف تستهدف العناصر بدقة أكبر.

يمكن أن تكون هذه المحدِّدات مفيدة خصوصًا حين لا تستطيع (أو لا تريد) تغيير ترميز HTML الخاص بك.

هناك *كثير جدًا* من المحدِّدات المتقدمة، ولذلك فإن استعراضها كلها خارج نطاق هذا الدرس. لكننا سنمرّ على بعض أكثرها فائدة وشيوعًا، ونزوّدك بالمفاهيم والمفردات لتتعلّم المزيد بمفردك.

وكما هو الحال دائمًا، لا تتردد في فتح محرر الشيفرة وإجراء تجاربك الخاصة مع هذه المحدِّدات، فالممارسة تصنع الإتقان!

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- فهم كيفية استخدام محدِّدات الأب والأشقاء.
- التمييز بين الأصناف الزائفة (pseudo classes) والعناصر الزائفة (pseudo elements).
- التعرّف على بعض أكثر الأصناف الزائفة والعناصر الزائفة فائدة وشيوعًا.
- التعرّف على الطرائق المختلفة لتحديد سمة أو أجزاء منها.

### روابط الابن والشقيق (Child and sibling combinators) {#child-and-sibling-combinators}

لنلقِ نظرة على مزيد من الطرائق التي يمكننا بها الوصول إلى عناصر مختلفة *دون* الإشارة إلى فئاتها. إليك ثلاثة محدِّدات جديدة لذلك.

- `>` - رابط الابن (child combinator)
- `+` - رابط الشقيق التالي (next-sibling combinator)
- `~` - رابط الشقيق العام (general sibling combinator)

سنتناول بعض الأمثلة العملية باستخدام هذا الترميز النموذجي.

```html
<main class="parent">
  <div class="child group1">
    <div class="grand-child group1"></div>
  </div>
  <div class="child group2">
    <div class="grand-child group2"></div>
  </div>
  <div class="child group3">
    <div class="grand-child group3"></div>
  </div>
</main>
```

يُفترض أنك الآن مرتاح تمامًا في كتابة قواعد باستخدام رابط الفرع (descendant combinator) الذي تعلّمتَه في [مقدمة إلى CSS](https://www.theodinproject.com/lessons/foundations-intro-to-css). فمثلًا، إذا أردنا تحديد جميع عناصر div من نوع `child` و`grand-child` داخل `main`، فيمكننا أن نكتب:

```css
main div {
  /* Our cool CSS */
}
```

لكن ماذا لو أردنا أن نكون أكثر تحديدًا ونحدد عناصر div من نوع `child` *فقط* أو `grand-child` فقط؟ هنا يأتي دور رابط الابن `>`. فعلى خلاف رابط الفرع، لن يحدد إلا الأبناء المباشرين.

```css
/* The divs with the class "child" will get selected by this */
main > div {
  /* Our cool CSS */
}

/* The divs with the class "grand-child" will get selected by this */
main > div > div {
  /* More cool CSS */
}
```

وبعبارة أخرى، يحدد محدِّد الابن عنصرًا يقع أسفل بمستوى إزاحة (indentation) واحد. ولتحديد عنصر يقع بجوار هدفنا (يليه مباشرةً)، أو على مستوى الإزاحة نفسه، يمكننا استخدام رابط الشقيق التالي `+`.

```css
/* Only the div with the classes "child group2" will get selected by this */
.group1 + div {
  /* Our cool CSS */
}

/* Only the div with the classes "child group3" will get selected by this */
.group1 + div + div {
  /* More cool CSS */
}
```

وأخيرًا، إذا أردنا تحديد جميع الأشقاء الذين يلون عنصرًا ما وليس الأول فقط، فيمكننا استخدام رابط الشقيق العام `~`.

```css
/* All of .group1's div siblings - in this case the 2nd and 3rd .child divs, will get selected by this */
.group1 ~ div {
  /* Our cool CSS */
}
```

وكرابط الفرع تمامًا، ليس لهذه المحدِّدات أي قواعد خاصة للخصوصية (specificity)، إذ تتكوّن درجة خصوصيتها ببساطة من أجزائها المكوّنة.

توفر هذه [المقالة من MDN عن الروابط (combinators)](https://developer.mozilla.org/en-US/docs/Learn/CSS/Building_blocks/Selectors/Combinators) (بالإنجليزية) نظرة عامة جيدة إن أردتَ معرفة المزيد عنها.

### المحدِّدات الزائفة (Pseudo-selectors) {#pseudo-selectors}

قبل الخوض في المحدِّدات الزائفة، إليك ملاحظة سريعة عن الفرق بين [الأصناف الزائفة والعناصر الزائفة](https://developer.mozilla.org/en-US/docs/Learn/CSS/Building_blocks/Selectors/Pseudo-classes_and_pseudo-elements) (بالإنجليزية). فمحدِّدات الصنف الزائف (pseudo-class) تبدأ بنقطتين رأسيتين مفردتين وهي طريقة مختلفة لاستهداف عناصر موجودة أصلًا في HTML. أما العناصر الزائفة (pseudo-elements) فتبدأ بنقطتين رأسيتين مزدوجتين وتُستخدم لاستهداف عناصر *لا* توجد عادةً في الترميز. وإن لم يتضح هذا فورًا فلا تقلق، فسنستكشف بعض الأمثلة أدناه.

### الأصناف الزائفة (Pseudo-classes) {#pseudo-classes}

تتيح لنا الأصناف الزائفة طرائق مختلفة لاستهداف العناصر في HTML الخاص بنا. وهناك عدد كبير منها، وهي تأتي بأنواع مختلفة. فبعضها مبني على موضع العنصر أو بنيته داخل HTML. وبعضها الآخر مبني على حالة عنصر معيّن، أو على كيفية تفاعل المستخدم معه حاليًا. وهي أكثر من أن نغطيها بالتفصيل هنا، لكننا سنلقي نظرة على بعض أكثرها فائدة. وللأصناف الزائفة الخصوصية نفسها التي للأصناف العادية (0, 0, 1, 0). وكالأصناف العادية تمامًا، يمكن ربط معظمها معًا في سلسلة.

<div class="lesson-note lesson-note--tip" markdown="1">

#### حساب تدوين خصوصية CSS {#calculating-css-specificity-notation}

العبارة (0,0,1,0) أعلاه هي تدوين لحساب الخصوصية. ولمعرفة المزيد عن طريقة عمله، ألقِ نظرة على قسم "Calculating CSS Specificity Value" من هذه [المقالة عن خصوصية CSS](https://css-tricks.com/specifics-on-css-specificity/#aa-calculating-css-specificity-value) (بالإنجليزية).

</div>

وكما هو الحال دائمًا، لا تنسَ الاطلاع على [توثيق MDN عن الأصناف الزائفة](https://developer.mozilla.org/en-US/docs/Web/CSS/Pseudo-classes) (بالإنجليزية) لترى الصورة الكاملة لما هو متاح.

#### الأصناف الزائفة الديناميكية وأفعال المستخدم {#dynamic-and-user-action-pseudo-classes}

يمكن لهذه الأنواع المفيدة من الأصناف الزائفة أن تجعل صفحتك تبدو أكثر ديناميكية وتفاعلية بكثير.

تنطبق [`:focus`](https://css-tricks.com/almanac/pseudo-selectors/f/focus/) على عنصر يحدده المستخدم حاليًا، سواء بتحديده بمؤشره أو باستخدام لوحة المفاتيح.

وتؤثر [`:hover`](https://css-tricks.com/almanac/pseudo-selectors/h/hover/) في أي شيء يقع تحت مؤشر فأرة المستخدم. ويمكن استخدامها لمنح الأزرار والروابط مزيدًا من الحيوية للإشارة إلى أنها قابلة للتفاعل، أو لتشغيل قائمة منسدلة.

وتنطبق [`:active`](https://css-tricks.com/almanac/pseudo-selectors/a/active/) على العناصر التي يُنقر عليها حاليًا، وهي مفيدة خصوصًا لإعطاء المستخدم تغذية راجعة بأن فعله كان له أثر. وهي ممتازة لمنح أزرارك وعناصرك التفاعلية الأخرى استجابة «ملموسة» أكثر.

هل تساءلتَ يومًا لماذا تكون الروابط زرقاء ثم تتحول إلى أرجوانية عند النقر عليها في HTML غير المنسّق؟ ذلك لأن المتصفحات تطبّق هذا التنسيق افتراضيًا. ولتطبيق تنسيقك المخصص الخاص للروابط، استفد من الصنفين الزائفين [`:link`](https://css-tricks.com/almanac/pseudo-selectors/l/link/) و[`:visited`](https://css-tricks.com/almanac/pseudo-selectors/v/visited/). وقد تبدو نسخة مبسطة من تنسيق المتصفح الافتراضي كما يلي:

```css
  /* This rule will apply to all links */
  a {
    text-decoration: underline;
  }

  /* This will apply to unvisited links */
  a:link {
    color: blue;
  }

  /* And you guessed it, this applies to all links the user has clicked on */
  a:visited {
    color: purple;
  }
```

#### الأصناف الزائفة البنيوية (Structural pseudo-classes) {#structural-pseudo-classes}

الأصناف الزائفة البنيوية طريقة قوية لتحديد العناصر بناءً على موضعها داخل DOM.

[`:root`](https://css-tricks.com/almanac/pseudo-selectors/r/root/) صنف خاص يمثل المستوى الأعلى في مستندك، أي العنصر الوحيد الذي ليس له آباء. وعمومًا، عند العمل مع الويب يكافئ هذا العنصر `html`، لكن هناك [بعض الفروق الدقيقة بين `:root` و`html`](https://stackoverflow.com/questions/15899615/whats-the-difference-between-css3s-root-pseudo-class-and-html) (بالإنجليزية).

وعمومًا، `:root` هو المكان الذي ستضع فيه قواعد CSS «العامة» التي تريدها متاحة في كل مكان، مثل الخصائص المخصصة ومتغيرات CSS، أو قواعد مثل `box-sizing: border-box;`.

ستطابق [`:first-child`](https://css-tricks.com/almanac/pseudo-selectors/f/first-child/) و[`:last-child`](https://css-tricks.com/almanac/pseudo-selectors/l/last-child/) العناصر التي هي أول شقيق أو آخره.

وبالمثل، ستطابق [`:empty`](https://css-tricks.com/almanac/pseudo-selectors/e/empty/) العناصر التي ليس لها أبناء إطلاقًا، وستطابق [`:only-child`](https://css-tricks.com/almanac/pseudo-selectors/o/only-child/) العناصر التي ليس لها أي أشقاء.

ولنهج أكثر ديناميكية يمكننا استخدام [`:nth-child`](https://css-tricks.com/almanac/pseudo-selectors/n/nth-child/). وهذا صنف زائف مرن له عدة استخدامات مختلفة.

```css
  .myList:nth-child(5) {/* Selects the 5th element with class myList */}

  .myList:nth-child(3n) { /* Selects every 3rd element with class myList */}

  .myList:nth-child(3n + 3) { /* Selects every 3rd element with class myList, beginning with the 3rd */}

  .myList:nth-child(even) {/* Selects every even element with class myList */}
```

### العناصر الزائفة (Pseudo-elements) {#pseudo-elements}

بينما تمنحنا الأصناف الزائفة طريقة بديلة للتفاعل مع عناصر HTML لدينا بناءً على حالتها أو بنيتها، فإن العناصر الزائفة أكثر تجريدًا. فهي تتيح لنا التأثير في أجزاء من HTML ليست عناصر أصلًا. وللعناصر الخاصة هذه الخصوصية نفسها التي للعناصر العادية (0, 0, 0, 1). وهناك عدد من العناصر الزائفة المفيدة التي يمكن توظيفها بأي عدد من الطرائق الإبداعية.

تتيح لك [`::marker`](https://css-tricks.com/almanac/pseudo-selectors/m/marker/) تخصيص تنسيق نقاط أو أرقام عناصر `<li>` لديك.

وتتيح لك [`::first-letter`](https://css-tricks.com/almanac/pseudo-selectors/f/first-letter/) و[`::first-line`](https://css-tricks.com/almanac/pseudo-selectors/f/first-line/) (كما خمّنت!) إعطاء تنسيق خاص لأول حرف أو أول سطر من نص ما.

وتتيح لك [`::selection`](https://css-tricks.com/almanac/pseudo-selectors/s/selection/) تغيير التظليل عندما يحدد المستخدم نصًا في الصفحة.

وتتيح لنا [`::before` و`::after`](https://css-tricks.com/almanac/pseudo-selectors/b/after-and-before/) إضافة عناصر إضافية إلى الصفحة بواسطة CSS بدلًا من HTML. ومن حالات الاستخدام الشائعة استخدامها لتزيين النص بطرائق مختلفة.

```html
<style>
  .emojify::before {
    content: '😎 😄 🤓';
}

  .emojify::after {
    content: '🤓 😄 😎';
}
</style>

<body>
  <div> Let's <span class="emojify">emojify</span>this span!</div>
</body>
```

سيعطينا استخدام هذه العناصر الزائفة بهذه الطريقة هذه النتيجة:

Let's 😎 😄 🤓 emojify 🤓 😄 😎 this span!

 وهناك الكثير غيرها! تصفّح سريعًا [توثيق العناصر الزائفة](https://developer.mozilla.org/en-US/docs/Web/CSS/Pseudo-elements) (بالإنجليزية) لترى قائمة كاملة بما هو ممكن.

### محدِّدات السمات (Attribute selectors) {#attribute-selectors}

آخر أداة سنضيفها إلى الصندوق هي محدِّدات السمات. تذكّر أن السمة هي أي شيء في وسم الفتح لعنصر HTML، مثل `src='picture.jpg'` أو `href="www.theodinproject.com"`.

وبما أننا نكتب قيمنا الخاصة للسمات، فنحن بحاجة إلى نظام أكثر مرونة بعض الشيء لنتمكن من استهداف قيم محددة.

ولمحدِّدات السمات الخصوصية نفسها التي للأصناف والأصناف الزائفة (0, 0, 1, 0).

لنلقِ نظرة على بعض الأمثلة للاستخدام الأساسي.

- `[attribute]` - يحدد هذا المحدِّد العام أي شيء توجد فيه السمة المعطاة. ولا تهم قيمتها.
- `selector[attribute]` - يمكننا اختياريًا الجمع بين محدِّدات السمات وأنواع أخرى من المحدِّدات، مثل محدِّدات الفئة أو العنصر.
- `[attribute="value"]` - وللتحديد الدقيق جدًا، يمكننا استخدام `=` لمطابقة سمة معينة بقيمة معينة.

```css
  [src] {
    /* This will target any element that has a src attribute. */
  }

  img[src] {
    /* This will only target img elements that have a src attribute. */
  }

  img[src="puppy.jpg"] {
    /* This will target img elements with a src attribute that is exactly "puppy.jpg" */
  }
```

نحتاج أحيانًا إلى أن نكون أعم في طريقة وصولنا إلى هذه السمات. فمثلًا، ربما لا يهمنا إلا عناصر `img` التي تنتهي قيمة سمة `src` فيها بـ `.jpg`. وفي حالات كهذه لدينا بعض محدِّدات السمات التي تتيح لنا مطابقة جزء من قيمة السمة. وإذا صادفتَ يومًا [التعابير النمطية (regular expressions)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Regular_Expressions) (بالإنجليزية) فإن هذه السمات تستخدم صيغة مشابهة.

- `[attribute^="value"]` - تطابق `^=` السلاسل النصية من البداية.
- `[attribute$="value"]` - تطابق `$=` السلاسل النصية من النهاية.
- `[attribute*="value"]` - يطابق المحدِّد البديل (wildcard) `*=` في أي موضع داخل السلسلة النصية.

```css
[class^='aus'] {
  /* Classes are attributes too!
    This will target any class that begins with 'aus':
    class='austria'
    class='australia'
  */
}

[src$='.jpg'] {
  /* This will target any src attribute that ends in '.jpg':
  src='puppy.jpg'
  src='kitten.jpg'
  */
}

[for*='ill'] {
  /* This will target any for attribute that has 'ill' anywhere inside it:
  for="bill"
  for="jill"
  for="silly"
  for="ill"
  */
}
```

ولمعرفة ما الأشياء الأخرى التي يمكنك تحقيقها بمحدِّدات السمات، مثل البحث مع تجاهل حالة الأحرف، أو السلاسل الجزئية المفصولة بواصلات، تصفّح [توثيق MDN عن محدِّدات السمات](https://developer.mozilla.org/en-US/docs/Web/CSS/Attribute_selectors) (بالإنجليزية).

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. أكمل [CSS Diner](https://flukeout.github.io/) (بالإنجليزية). ينبغي أن تكون ملمًّا بمعظم المحتوى في التمارين الأولى القليلة، لكن التدريب والمراجعة لا يضرّان أبدًا! ولا تنسَ قراءة الأمثلة والشروح على اليمين.
1. اقرأ [مقالة Shay Howe عن المحدِّدات المعقدة (Complex Selectors)](https://learn.shayhowe.com/advanced-html-css/complex-selectors/) (بالإنجليزية). فهي تغطي معظم محتوى هذا الدرس بقدر أكبر من التفصيل. وكما ورد في مقالتهم، فإنهم يستخدمون أحيانًا نقطتين رأسيتين مفردتين بدلًا من مزدوجتين في العناصر الزائفة. يرجى أن تضع في اعتبارك أن النقطتين الرأسيتين المزدوجتين هما المعيار الآن.
1. أنجز [تقييم المحدِّدات (Selectors Assessment)](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Basic_selectors/Selectors_Tasks) (بالإنجليزية) هذا من MDN. فهو سيساعدك على تطبيق معرفتك المكتسبة حديثًا بالمحدِّدات!

</div>
