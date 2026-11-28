### مقدمة {#introduction}

لنرَ كيف يمكن التحكم في اتجاه العناصر داخل حاوية flex باستخدام الخاصية `flex-direction`.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- ستتعلّم عن «المحورين» (axes) في حاوية flex.
- ستتعلّم كيف تغيّر هذين المحورين لترتيب محتواك في أعمدة بدلًا من صفوف.

### المحاور {#axes}

أكثر ما يربك في flexbox أنها تستطيع العمل أفقيًا أو رأسيًا، وأن بعض القواعد تتغير قليلًا بحسب الاتجاه الذي تعمل به.
الاتجاه الافتراضي لحاوية flex أفقي، أو `row`، لكن يمكنك تغيير الاتجاه إلى رأسي، أو `column`. ويمكن تحديد الاتجاه في CSS هكذا:

```css
.flex-container {
  flex-direction: column;
}
```

بغض النظر عن الاتجاه الذي تستخدمه، عليك أن تتصوّر حاويات flex لديك على أن لها محورين: المحور الرئيس (main axis) والمحور المتقاطع (cross axis). واتجاه هذين المحورين هو ما يتغير عند تغيير `flex-direction`. وفي *معظم* الظروف، تجعل `flex-direction: row` المحور الرئيس أفقيًا (من اليسار إلى اليمين)، وتجعله `column` رأسيًا (من الأعلى إلى الأسفل).

وبعبارة أخرى، في مثالنا الأول وضعنا `display: flex` على عنصر div فرتّب أبناءه أفقيًا. وهذا عرض توضيحي لـ `flex-direction: row`، وهي الإعداد الافتراضي. والمثال التالي مشابه جدًا. فإذا ألغيتَ التعليق عن السطر الذي يقول `flex-direction: column`، فستتكدس عناصر div تلك رأسيًا.

<p class="codepen" data-height="400" data-default-tab="html,result" data-slug-hash="BaZKPdw" data-editable="true" data-user="TheOdinProjectExamples" style="height: 400px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen [flex-direction example](https://codepen.io/TheOdinProjectExamples/pen/BaZKPdw) by TheOdinProject ([@TheOdinProjectExamples](https://codepen.io/TheOdinProjectExamples))
  on [CodePen](https://codepen.io).</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

من الأمور التي ينبغي ملاحظتها أن `flex-direction: column` في هذا المثال لن تعمل كما هو متوقع لو استخدمنا الاختصار `flex: 1`. جرّب ذلك الآن (أي غيّر قيمة flex في السطر `flex: 1 1 auto;`). هل تستطيع معرفة سبب عدم عمله إذا استُخدمت `flex: 1`؟ تنهار عناصر div، رغم أن لها *بوضوح* `height` محددًا هناك.

والسبب في ذلك أن الاختصار flex يوسّع `flex-basis` إلى `0`، مما يعني أن كل عمليات `flex-grow` و`flex-shrink` ستبدأ حساباتها من `0`. وعناصر div الفارغة ارتفاعها افتراضيًا 0، ولذلك فلكي تملأ عناصر flex لدينا ارتفاع حاويتها، لا تحتاج فعلًا إلى أن يكون لها أي ارتفاع على الإطلاق.

وقد أصلح المثال أعلاه ذلك بتحديد `flex: 1 1 auto`، التي تخبر عناصر flex أن تعتمد افتراضيًا على `height` المعطى لها. وكان بإمكاننا أيضًا إصلاحه بوضع ارتفاع على الأب `.flex-container`، أو باستخدام `flex-grow: 1` بدلًا من الاختصار.

وتفصيل آخر ينبغي ملاحظته: عندما غيّرنا flex-direction إلى `column`، صارت `flex-basis` تشير إلى `height` بدلًا من `width`. وقد يكون هذا واضحًا بحكم السياق، لكنه أمر ينبغي أن تنتبه إليه.

لقد ابتعدنا عن الموضوع قليلًا... كنا نتحدث عن flex-direction والمحاور. وللعودة إلى الموضوع، السلوك الافتراضي هو `flex-direction: row` التي ترتّب الأشياء أفقيًا. والسبب في أن هذا يعمل جيدًا في كثير من الأحيان دون تغيير تفاصيل أخرى في CSS هو أن العناصر على مستوى block تأخذ افتراضيًا العرض الكامل لأبيها. وتغيير الأشياء إلى الرأسي باستخدام `flex-direction: column` يضيف تعقيدًا لأن العناصر على مستوى block تأخذ افتراضيًا ارتفاع محتواها، وفي هذه الحالة *لا يوجد* محتوى.

وهناك حالات قد يتغير فيها سلوك `flex-direction` إذا كنت تستخدم لغة تُكتب من اليمين إلى اليسار أو حتى رأسيًا، لكن لا ينبغي أن تقلق بشأن ذلك إلى أن تصبح مستعدًا لبدء صنع موقع بالعربية أو بلغة المانشو.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. كالعادة، ستكون وثائق MDN مرجعك الأول، فألقِ نظرة على [وثائق MDN للخاصية `flex-direction`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/flex-direction) (بالإنجليزية) وأمثلتها.

</div>
