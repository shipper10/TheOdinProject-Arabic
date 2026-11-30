### مقدمة {#introduction}

قد يخبرك البعض بوجود جدل حول استخدام Grid مقابل Flexbox، وهل إحداهما أفضل من الأخرى. والحقيقة أنهما أداتان متكاملتان يمكن أن تعملا معًا، ولكلٍّ منهما مكانها في عالم CSS.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- معرفة متى قد تفضّل Flexbox على Grid.
- معرفة متى قد تفضّل Grid على Flexbox.
- معرفة متى قد تستخدم الاثنتين معًا.

### التصميم الذي يبدأ بالمحتوى مقابل التصميم الذي يبدأ بالتخطيط {#content-first-vs-layout-first-design}

إحدى طرائق الاختيار بين Grid وFlexbox أن تنظر هل يبدأ تصميمك من المحتوى أم من التخطيط.

في التصميم الذي يبدأ بالمحتوى (Content First Design)، تبدأ بوضوح الرؤية حول كيف ينبغي أن يكون المحتوى، ثم يتبعه التخطيط. وهذه فرصة رائعة لاستخدام Flexbox. فطبيعتها المرنة تمنحك التحكم في *سلوك* العناصر عبر قواعد منطقية. وكيفية نمو العناصر وانكماشها، وحجمها المثالي وموضعها بالنسبة إلى بعضها، كلها تجعل التخطيط ديناميكيًا. ومع أن Flexbox تمنحك التحكم في محتواها، فإن التخطيط النهائي ليس سوى نتيجة. فبحسب أبعاد حاوية flex، قد يتغير التخطيط العام كثيرًا.

أما في التصميم الذي يبدأ بالتخطيط (Layout First Design)، فتقرر كيف تريد ترتيب القطع، ثم تملأ المحتوى. وهنا تتألق Grid. فتعريف مسارات صفوف الشبكة وأعمدتها يمنحك تحكمًا كاملًا في التخطيط. ولا يمكن لمحتوى الشبكة إلا أن يملأ مساحات المسارات الصريحة أو الضمنية. لذا، حين تكون لديك فكرة عن الصورة الكبرى لما ينبغي أن تبدو عليه الحاوية، فإن Grid هي الخيار الواضح.

والتصميم الذي يبدأ بالمحتوى أو بالتخطيط لا يجبراننا على استخدام Flexbox أو Grid! لنحاول تخطيط مجموعة أحادية البعد من العناصر، وهي مهمة يخصصها كثيرون لـFlexbox، باستخدام Grid.

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="mdByJRV" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/mdByJRV">
  1-Dimensional Grid | CSS Grid</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

إنها تعمل وتبدو *جميلة* تمامًا! لكن تخيّل أننا نريد في المستقبل تحريك هذه الصناديق. أو أننا مثلًا أردنا أن يمتد الصندوق الثالث إلى صف ثانٍ حتى لا تنكمش الصناديق كثيرًا لتتسع في صف واحد فقط. كلا الأمرين *ممكن* في Grid. لكن إن لم يكن التحكم في التخطيط أولويتنا، فإن Flexbox أكثر بداهةً وأنسب للمهمة.

### الجمع بين Flexbox وGrid {#combining-flexbox-and-grid}

إذا كان لديك محتوى أحادي البعد، فيمكن لـFlexbox أن تسهّل التحكم في كيفية وضع ذلك المحتوى داخل حاوية Flex. أما إذا أردتَ، في المقابل، وضع المحتوى بدقة على تخطيط معقد ثنائي الأبعاد، فقد تكون Grid أسهل استخدامًا.

لنفترض أنك تريد أن يكون تخطيطك العام شبكة، لكنك تريد أن تعمل عناصر الشبكة بوصفها آباءً لـflex. وبهذه الطريقة يمكن تحريك عناصر الشبكة باستخدام التموضع الثنائي الأبعاد الدقيق الذي تتيحه Grid، مع إتاحة قدرة المحتوى داخل عناصر الشبكة على التحرك بحرية باستخدام Flex. اطّلع على هذا المثال من CSS-Tricks.

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="vYeEOxN" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/vYeEOxN">
  Combine Grid and Flexbox</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

### رأي ختامي {#closing-opinion}

يتضمن هذا الدرس توصيات، وليس الطريقة "الصحيحة" أو "الخاطئة" لاستخدام Flexbox أو Grid. ففي النهاية يعود الأمر إلى التفضيل الشخصي وما يراه المطوّر أسهل لأي مهمة معينة. وأنت الآن تملك الأداتين كلتيهما في صندوق أدواتك، وألقيتَ نظرة خاطفة على كيفية استخدامهما معًا أو استخدام إحداهما بدل الأخرى. وأفضل طريقة لتعلّم Flexbox وGrid هي بناء مشاريع كثيرة بهما معًا وتكوين رأيك الخاص في أيهما تستخدم في الظروف المختلفة.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اقرأ عن كيف أن [CSS Grid لا تحل محل flexbox](https://css-tricks.com/css-grid-replace-flexbox/) (بالإنجليزية).

1. يعرض هذا الفيديو من Kevin Powell [حالات استخدام واقعية لـGrid وFlexbox](https://www.youtube.com/watch?v=3elGSZSWTbM) (بالإنجليزية).

1. اقرأ عن [متى تستخدم Grid أو Flexbox ولماذا](https://webdesign.tutsplus.com/flexbox-vs-css-grid-which-should-you-use--cms-30184a) (بالإنجليزية).

</div>
