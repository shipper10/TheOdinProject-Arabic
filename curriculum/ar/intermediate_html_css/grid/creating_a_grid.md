### مقدمة {#introduction}

الآن وقد عرفتَ ما هو تخطيط شبكة CSS (CSS Grid Layout)، ستتعلّم كيف تنشئ شبكتك الخاصة. سيغطي هذا الدرس إنشاء حاوية شبكة، وإضافة الأعمدة والصفوف، ومفهومي الشبكة الصريحة والضمنية (explicit and implicit) وراء Grid، وكيفية تباعد فجوات الشبكة.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- إنشاء حاوية شبكة.
- تعريف مسارات الشبكة (grid tracks).
- شرح الفرق بين الشبكة الضمنية والصريحة.
- ضبط الفجوات بين خلايا الشبكة.

### إعداد شبكة {#setting-up-a-grid}

سيريك هذا الدرس مدى سهولة إنشاء تخطيط شبكة دون كثير من العمل. وفي الدروس القادمة ستعرف المزيد عن التموضع وكيفية صنع شبكات معقدة، لكننا الآن سنبدأ بشيء أساسي.

#### حاوية الشبكة {#grid-container}

يمكننا التفكير في شبكة CSS من حيث الحاوية والعناصر. فحين تجعل عنصرًا حاوية شبكة، فإنه «يحتوي» الشبكة كلها. وفي CSS يتحول العنصر إلى حاوية شبكة بالخاصية `display: grid` أو `display: inline-grid`.

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="ZEXYGGx" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/ZEXYGGx">
  My First Grid | CSS Grid</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

في هذا المثال، يصبح العنصر الأب الموسوم بـ `class="container"` حاوية شبكة، ويصبح كل عنصر ابن مباشر تحته عنصر شبكة تلقائيًا. ومن سهولة شبكة CSS أنك لا تضطر إلى إسناد خاصية إلى كل عنصر ابن.

لاحظ أن العناصر الأبناء المباشرين فقط هم من سيصبحون عناصر شبكة هنا. فلو كان لدينا عنصر آخر ابنًا تحت أحد *هذه* العناصر الأبناء، فلن يكون عنصر شبكة. وفي المثال أدناه، عنصر الفقرة ليس عنصر شبكة:

```html
<!-- index.html -->

<div class="container">
  <div>Item 1</div>
  <div>Item 2
    <p>I am not a grid item!</p>
  </div>
  <div>Item 3</div>
  <div>Item 4</div>
</div>
```

لكن كما تعلّمتَ في دروس flexbox، يمكن أن تكون عناصر الشبكة *أيضًا* حاويات شبكة. فيمكنك إذن صنع شبكات داخل شبكات إن أردت.

#### الخطوط والمسارات في الشبكات، يا إلهي! {#lines-and-tracks-in-grids-oh-my}

بما أنك تكتب الشيفرة مع مثالنا (أليس كذلك؟) فستلاحظ أنه لا يبدو شبيهًا بالشبكة بعد. فكثير من المصادر عن شبكة CSS تحب أن تريك صناديق وجداول شبكة ذات حدود منذ البداية. لكن إذا لم يكن لحاوية الشبكة وعناصرها أي حدود فلن ترى هذه الخطوط فعلًا في الصفحة. فلا تقلق، فهي ما زالت موجودة!

وإذا فحصتَ هذه العناصر في صفحة ويب باستخدام أدوات المطوّر، فستلاحظ شارات الشبكة (grid badges) على عناصر الشبكة في الشيفرة. وتتيح لك خيارات التخطيط (Layout) في أدوات المطوّر اختيار تراكب (overlay) يمكنه إظهار هذه الخطوط والمسارات والمناطق غير المرئية في الشبكة. وستقرأ عن استخدام أدوات مطوّر المتصفح في المهمة أدناه، وستتعلّم المزيد عن الخطوط والمسارات والمناطق في الدرس التالي.

#### الأعمدة والصفوف {#columns-and-rows}

الآن وقد أعددنا حاوية الشبكة مع عدة عناصر شبكة، حان وقت تحديد أعمدتنا وصفوفنا. وسيعرّف هذا مسار الشبكة (grid track)، أي المساحة بين الخطوط في الشبكة. فيمكننا إذن ضبط مسار عمود ليمنحنا مساحة بين أعمدتنا ومسار صف ليمنحنا مساحة بين صفوفنا. وسندخل في تفاصيل المسارات والخطوط في الدرس التالي، لكن الآن لنصنع بعض الأعمدة والصفوف فحسب.

تجعل الخاصيتان `grid-template-columns` و`grid-template-rows` تعريف مسارات الأعمدة والصفوف سهلًا. وفي هذا الدرس سنكتفي بتعريف أعمدتنا وصفوفنا بالبكسل. وفي الدروس القادمة ستتعلّم المزيد عن التعريف بالنسب المئوية والوحدات الكسرية أيضًا.

وبالعودة إلى حاوية الشبكة أعلاه، لنعرّف عمودين وصفين لوضع عناصر الشبكة الأربعة:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="yLzyNYp" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/yLzyNYp">
  Columns and Rows 1 | CSS Grid</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

وإذا أردنا إضافة مزيد من الأعمدة أو الصفوف إلى شبكتنا، فيمكننا تعريف هذه القيم لإنشاء مسار آخر. لنفترض أننا أردنا إضافة عمود ثالث إلى مثالنا:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="NWaPqxj" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/NWaPqxj">
  Columns and Rows 2 | CSS Grid</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

وتتضمن شبكة CSS أيضًا خاصية مختصرة لتعريف الصفوف والأعمدة. ففي مثالنا السابق، يمكننا استبدال الخاصيتين `grid-template-rows` و`grid-template-columns` بالخاصية المختصرة `grid-template`. وهنا يمكننا تعريف صفوفنا وأعمدتنا دفعة واحدة. وفي هذه الخاصية تُعرَّف الصفوف قبل الشرطة المائلة وتُعرَّف الأعمدة بعدها. لنُبقِ على قيم الأعمدة والصفوف نفسها، لكن باستخدام الخاصية المختصرة بدلًا من ذلك:

```css
/* styles.css */

.container {
  display: grid;
  grid-template: 50px 50px / 50px 50px 50px;
}
```

ولا يلزم أن تشترك الأعمدة والصفوف في القيم نفسها كلها. لنغيّر قيم خاصية أعمدتنا بحيث يكون العمود الأول أعرض بخمس مرات من الباقي:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="LYzEVGo" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/LYzEVGo">
  Columns and Rows 3 | CSS Grid</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

### الشبكة الصريحة مقابل الضمنية {#explicit-vs-implicit-grid}

لنعد إلى مثالنا الأصلي لتخطيط 2x2 لأربعة عناصر شبكة. ماذا يحدث إذا أضفنا عنصرًا خامسًا إلى حاويتنا دون تغيير الخاصيتين `grid-template-columns` أو `grid-template-rows`؟

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="qBPEdZw" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/qBPEdZw">
  Implicit Grid | CSS Grid</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

ستلاحظ أن عنصرنا الخامس وُضع على الشبكة وأُدرج في صف ثالث لم نعرّفه. ويرجع ذلك إلى مفهوم الشبكة الضمنية، وهو الطريقة التي تتمكن بها شبكة CSS من وضع عناصر الشبكة تلقائيًا حين لا نكون قد عرّفنا لها التخطيط تعريفًا صريحًا.

فعندما نستخدم الخاصيتين `grid-template-columns` و`grid-template-rows`، فإننا نعرّف مسارات الشبكة تعريفًا صريحًا لترتيب عناصر شبكتنا. لكن حين تحتاج الشبكة إلى مزيد من المسارات لمحتوى إضافي، فإنها ستعرّف مسارات شبكة جديدة تعريفًا ضمنيًا. وإضافةً إلى ذلك، لا تنتقل قيم الأحجام المحددة في الخاصيتين `grid-template-columns` أو `grid-template-rows` إلى مسارات الشبكة الضمنية هذه. لكن يمكننا تعريف قيم لمسارات الشبكة الضمنية.

ويمكننا ضبط أحجام مسارات الشبكة الضمنية باستخدام الخاصيتين `grid-auto-rows` و`grid-auto-columns`. وبهذه الطريقة نضمن أن أي مسارات جديدة تصنعها الشبكة الضمنية لمحتوى إضافي تُضبط على قيم عرّفناها نحن.

لنفترض أننا نريد أن تبقى أي صفوف جديدة بالقيمة نفسها لأحجام مسارات صفوفنا الصريحة:

```css
/* styles.css */

.container {
  display: grid;
  grid-template-columns: 50px 50px;
  grid-template-rows: 50px 50px;
  grid-auto-rows: 50px;
}
```

افتراضيًا، ستضيف شبكة CSS المحتوى الإضافي بصفوف ضمنية. وهذا يعني أن العناصر الإضافية ستظل تُضاف إلى أسفل الشبكة بصورة عمودية. ومن الأقل شيوعًا بكثير أن تريد إضافة محتوى إضافي أفقيًا على امتداد الشبكة، *لكن* يمكن ضبط ذلك باستخدام الخاصية `grid-auto-flow: column` ويمكن تعريف أحجام تلك المسارات الضمنية بالخاصية `grid-auto-columns`.

### الفجوة (Gap) {#gap}

تُعرف الفجوة بين صفوف الشبكة وأعمدتها بالأخدود (gutter) أو الممر (alley). ويمكن ضبط أحجام الفجوات بصورة منفصلة للصفوف والأعمدة باستخدام الخاصيتين `column-gap` و`row-gap`. وإضافةً إلى ذلك، يمكننا استخدام خاصية مختصرة تسمى `gap` لضبط كلٍّ من `row-gap` و`column-gap`.

وقبل إضافة خصائص فجوة الشبكة، لنجعل الأمور أسهل قليلًا في الرؤية دون الاعتماد على أدوات المطوّر. سنمضي ونضيف حدًّا حول عناصر شبكتنا لنكوّن إحساسًا أفضل بموضعها بالنسبة لبعضها:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="eYGmNzj" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/eYGmNzj">
  Gap 1 | CSS Grid</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

بعد ذلك سنستخدم فجوة أعمدة طفيفة في الشبكة لإبعاد عمودينا قليلًا:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="wvrBazJ" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/wvrBazJ">
  Gap 2 | CSS Grid</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

وأخيرًا سنضيف فجوة كبيرة إلى صفوفنا لإبراز الفرق:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="abLzOmX" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/abLzOmX">
  Gap 3 | CSS Grid</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

يمكنك أيضًا تجربة الخاصية المختصرة `gap` لضبط كلٍّ من `row-gap` و`column-gap` في CodePen أعلاه.

### إتمام شبكتنا الأولى {#wrapping-up-our-first-grid}

الآن وقد صنعتَ شبكة، يمكنك أن تبدأ برؤية مدى سهولة التحكم في تخطيط عناصرك بشبكة CSS. وقد تدرك أيضًا كيف يمكن لشبكة CSS أن تحل مشكلات التخطيط الشائعة. وفي الدرسين القادمين سنغطي تموضع العناصر والسمات المتقدمة للشبكة. لكن أولًا، اطّلع على الروابط أدناه التي تغطي أساسيات صنع الشبكة بمزيد من التفصيل.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

- اقرأ قسمي "Introduction" و"Key Terms" من [دليل Grid Layout في CSS-Tricks](https://css-tricks.com/css-grid-layout-guide/) (بالإنجليزية).
- شاهد هذا [الفيديو القصير عن المسارات الضمنية مقابل الصريحة](https://www.youtube.com/watch?v=8_153Zz4YI8&ab_channel=WesBos) (بالإنجليزية) من دورة CSS Grid لدى Wes Bos.
- اطّلع على توثيق أدوات المطوّر عن [فحص شبكة CSS في Chrome DevTools](https://developer.chrome.com/docs/devtools/css/grid/) (بالإنجليزية).

</div>
