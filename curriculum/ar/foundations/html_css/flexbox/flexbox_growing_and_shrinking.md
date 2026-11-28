### مقدمة {#introduction}

لنتأمل عن كثب ما حدث فعلًا عندما وضعتَ `flex: 1` على عناصر flex تلك في الدرس السابق.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- ستتعلّم الخصائص الثلاث التي يعرّفها الاختصار `flex`، وكيف تستخدمها فرديًا.

### الاختصار flex {#the-flex-shorthand}

التصريح `flex` هو في الواقع اختصار لـ 3 خصائص يمكنك ضبطها على عنصر flex. وتؤثر هذه الخصائص في كيفية تحديد عناصر flex لأحجامها داخل حاويتها. لقد رأيتَ بعض الخصائص المختصرة من قبل، لكننا لم نعرّفها رسميًا بعد.

> الخصائص المختصرة (Shorthand properties) هي خصائص CSS تتيح لك ضبط قيم عدة خصائص CSS أخرى في آن واحد. وباستخدام خاصية مختصرة، يمكنك كتابة أوراق أنماط أكثر إيجازًا (وغالبًا أسهل قراءة)، مما يوفر الوقت والجهد.
>
> المصدر: [الخصائص المختصرة على MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Shorthand_properties) (بالإنجليزية)

في هذه الحالة، `flex` هي في الواقع اختصار لـ `flex-grow` و`flex-shrink` و`flex-basis`.

![الاختصار flex](https://cdn.statically.io/gh/TheOdinProject/curriculum/0cc6b26bb0c4b94524369d327c97a8fb11e83b6b/foundations/html_css/flexbox/imgs/10.png)

في لقطة الشاشة أعلاه، `flex: 1` تعادل: `flex-grow: 1` و`flex-shrink: 1` و`flex-basis: 0`.

#### Flex-grow {#flex-grow}

تتوقع `flex-grow` عددًا واحدًا قيمةً لها، ويُستخدم ذلك العدد بوصفه «عامل النمو» لعنصر flex. وعندما طبّقنا `flex: 1` على كل عنصر div داخل حاويتنا، كنا نخبر كل div بأن ينمو بالمقدار نفسه. والنتيجة أن كل div ينتهي بالحجم نفسه تمامًا. أما إذا أضفنا `flex: 2` إلى واحد فقط من عناصر div، فإن ذلك العنصر سينمو إلى ضعف حجم العناصر الأخرى.

في المثال التالي، يحتوي الاختصار `flex` على قيم لـ `flex-shrink` و`flex-basis` محددة بقيمهما الافتراضية.

<p class="codepen" data-height="300" data-default-tab="html,result" data-slug-hash="YzQqvgK" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/YzQqvgK">
  flex-grow example</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

#### Flex-shrink {#flex-shrink}

تشبه `flex-shrink` الخاصية `flex-grow`، لكنها تحدد «عامل الانكماش» لعنصر flex. ولا تُطبَّق `flex-shrink` فعليًا إلا إذا كان حجم جميع عناصر flex أكبر من حاويتها الأب. فمثلًا، إذا كان لعناصر div الثلاثة أعلاه تصريح عرض مثل: `width: 100px`، وكان `.flex-container` أصغر من `300px`، فسيكون على عناصر div أن تنكمش لتتلاءم.

عامل الانكماش الافتراضي هو `flex-shrink: 1`، مما يعني أن جميع العناصر ستنكمش بالتساوي. وإذا كنت *لا* تريد أن ينكمش عنصر ما، فيمكنك تحديد `flex-shrink: 0;`. ويمكنك أيضًا تحديد أعداد أكبر لجعل عناصر معيّنة تنكمش بمعدل أعلى من المعتاد.

إليك مثالًا. لاحظ أننا غيّرنا أيضًا `flex-basis` لأسباب سيُشرح بعضها بعد قليل. وإذا صغّرتَ نافذة متصفحك فستلاحظ أن `.two` لا يصبح أصغر من العرض المعطى 250px، رغم أن قاعدة `flex-grow` كانت ستحدد خلاف ذلك بأن يكون كل عنصر بالحجم نفسه.

<p class="codepen" data-height="300" data-default-tab="html,result" data-slug-hash="JjJXZVz" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/JjJXZVz">
  flex-shrink example</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

من الآثار المهمة التي ينبغي ملاحظتها هنا أنه عندما تحدد `flex-grow` أو `flex-shrink`، فإن عناصر flex لا تحترم بالضرورة القيم التي أعطيتها لـ `width`. ففي المثال أعلاه، أُعطيت عناصر div الثلاثة عرضًا 250px، لكن عندما يكون أبوها كبيرًا بما يكفي، فإنها تنمو لتملأه. وبالمثل، حين يكون الأب صغيرًا جدًا، فإن السلوك الافتراضي أن تنكمش لتتلاءم. وهذا ليس خللًا، لكنه قد يكون سلوكًا مربكًا إن لم تكن تتوقعه.

#### Flex-basis {#flex-basis}

تحدد `flex-basis` الحجم الابتدائي لعنصر flex، ولذلك فإن أي نوع من `flex-grow` أو `flex-shrink` يبدأ من ذلك الحجم الأساسي. والقيمة الافتراضية للاختصار هي `flex-basis: 0%`. والسبب في أنه كان علينا تغييرها إلى `auto` في مثال `flex-shrink` هو أنه مع ضبط الأساس على `0`، ستتجاهل تلك العناصر عرض العنصر، وسينكمش كل شيء بالتساوي. واستخدام `auto` أساسًا لـ flex يخبر العنصر بأن يتحقق من تصريح عرض (`width: 250px`).

<div class="lesson-note" markdown="1">

#### ملاحظة مهمة حول flex-basis {#important-note-about-flex-basis}

هناك فرق بين القيمة الافتراضية لـ `flex-basis` والطريقة التي يعرّفها بها الاختصار `flex` إن لم تُعطَ `flex-basis`. فالقيمة الافتراضية الفعلية لـ `flex-basis` هي `auto`، لكن عندما تحدد `flex: 1` على عنصر، فإنه يفسّر ذلك على أنه `flex: 1 1 0`. وإذا أردتَ ضبط `flex-grow` للعنصر *وحدها*، فيمكنك فعل ذلك مباشرةً دون الاختصار. أو يمكنك أن تكون أكثر تفصيلًا وتستخدم الاختصار الكامل بثلاث قيم `flex: 1 1 auto`، وهو يعادل أيضًا استخدام `flex: auto`.

</div>

#### ما هي flex auto؟ {#what-is-flex-auto}

إن لاحظتَ، فقد ذكرنا اختصار flex جديدًا هو `flex: auto` في الملاحظة السابقة. لكننا لم نقدّمه بالكامل. `flex: auto` أحد اختصارات flex. وحين تُعرَّف `auto` كلمةً مفتاحية لـ flex، فإنها تعادل القيم `flex-grow: 1` و`flex-shrink: 1` و`flex-basis: auto`، أو `flex: 1 1 auto` باستخدام الاختصار flex. لاحظ أن `flex: auto` ليست القيمة الافتراضية عند استخدام الاختصار flex رغم أن الاسم "auto"، وهذا قد يكون مربكًا قليلًا في البداية. وستصادف `flex: auto` وحالات استخدامها المحتملة وتتعلّم عنها أكثر عند القراءة في قسم المهمة.

#### عمليًا {#in-practice}

عمليًا، لن تستخدم على الأرجح قيمًا معقدة لـ `flex-grow` أو `flex-shrink` أو `flex-basis`. وعمومًا، الأرجح أن تستخدم تصريحات مثل `flex: 1;` لجعل عناصر div تنمو بالتساوي و`flex-shrink: 0` لمنع عناصر div معيّنة من الانكماش.

من *الممكن* أن تتفنن وتعدّ تخطيطات ترتبط فيها بعض الأعمدة ببعضها بنسبة محددة، ولذلك من المفيد أن تعرف أنه يمكنك استخدام قيم أخرى، لكن هذه نادرة نسبيًا.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اقرأ ["7.1.1 Basic Values of 'flex'" من W3C](https://www.w3.org/TR/css-flexbox-1/#flex-common) (بالإنجليزية) لتفهم القيم الأساسية لقيم الاختصار flex الشائعة.
1. [وثائق MDN عن flex](https://developer.mozilla.org/en-US/docs/Web/CSS/flex) (بالإنجليزية) تلخّص جميع قيم الاختصار flex، كما تقدّم صيغة جديدة لم يغطّها المقال السابق.

</div>
