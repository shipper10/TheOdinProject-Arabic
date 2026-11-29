### مقدمة {#introduction}

يمكن أن تكون الخصائص المخصصة (custom properties)، المعروفة أيضًا بمتغيرات CSS، أداة مفيدة وقوية حقًا عند كتابة ملفات CSS. باختصار، هي تتيح لنا الإشارة إلى قيمة CSS عددًا من المرات نشاء عبر الملف. فباستخدام الخصائص المخصصة، وبدلًا من اضطرارنا إلى تحديث كل موضع لقيمة معينة («درجة اللون الأحمر هذه فاتحة جدًا، لنغيّر الدرجة في جميع هذه المحدِّدات السبعة»)، لا نحتاج إلا إلى تحديث موضع واحد: الخاصية المخصصة نفسها. وليس هذا فحسب، بل يمكن للخصائص المخصصة أن تساعدنا على إبقاء الألوان متسقة عبر المشروع، وهو أمر مفيد جدًا كلما كبرت المشاريع.

بل يمكننا إعادة تعريف الخصائص المخصصة في سياقات مختلفة، وهو أمر مفيد بشكل لا يصدق لإنشاء السمات (themes)، مثل السمتين الداكنة والفاتحة اللتين تراهما في مواقع كثيرة هذه الأيام.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- كيفية التصريح بالخصائص المخصصة.
- كيفية استخدام خاصية مخصصة في تصريح قاعدة.
- نطاق الخصائص المخصصة.
- المحدِّد الجذر (root).
- استخدام استعلامات الوسائط (media queries).

### استخدام الخصائص المخصصة {#using-custom-properties}

صيغة التصريح بخاصية مخصصة والوصول إليها لا تختلف كثيرًا عن كيفية كتابتنا لتصريحات القواعد العادية:

```css
.error-modal {
  --color-error-text: red;
  --modal-border: 1px solid black;
  --modal-font-size: calc(2rem + 5vw);

  color: var(--color-error-text);
  border: var(--modal-border);
  font-size: var(--modal-font-size);
}
```

هذا كل شيء! أولًا، نصرّح بخاصيتنا المخصصة بشرطتين متتاليتين يليهما اسم خاصية حساس لحالة الأحرف ومفصول بشرطات (`color-error-text` لن تكون هي نفسها `Color-Error-Text`) ويمكن أن يكون أي اسم نريده. واستخدام نمط Kebab case (شرطات مفردة لفصل الكلمات) مهم جدًا هنا لأن المسافات غير صالحة (`--color error text` لن تعمل). ثم يمكننا تخزين أي قيمة CSS صالحة في خاصيتنا المخصصة التي صرّحنا بها حديثًا، سواء كانت قيمة لون، أو قيمًا مختصرة، أو حتى دالة أكثر تعقيدًا، على سبيل المثال لا الحصر.

وحين نريد الوصول إلى خاصية مخصصة، نستخدم الدالة `var()` قيمةً لخاصية CSS، ثم نضع خاصيتنا المخصصة داخل القوسين (بما في ذلك الشرطتان المتتاليتان في البداية).

#### القيم الاحتياطية {#fallback-values}

تقبل الدالة `var()` في الواقع معاملين. وقد تناولنا المعامل الأول بالفعل، وهو الخاصية المخصصة التي نريد إسنادها. أما المعامل الثاني فهو قيمة احتياطية اختيارية. فحين تُوفَّر قيمة احتياطية إضافةً إلى خاصية مخصصة، ستُستخدم القيمة الاحتياطية إذا كانت الخاصية المخصصة غير صالحة أو لم يُصرَّح بها بعد. بل يمكننا تمرير خاصية مخصصة *أخرى* قيمةً احتياطية، ويمكن أن تكون لها *قيمتها الاحتياطية الخاصة* أيضًا!

```css
.fallback {
  --color-text: white;

  background-color: var(--undeclared-property, black);
  color: var(--undeclared-again, var(--color-text, yellow));
}
```

في المثال أعلاه، ستكون قيمة الخاصية `background-color` لدينا `black` وقيمة الخاصية `color` هي `white`. ولو كانت الخاصية المخصصة `--color-text` غير صالحة أو غير موجودة، لحلّ احتياطي احتياطنا محلها ولصارت قيمة الخاصية `color` هي `yellow`.

### النطاق (Scope) {#scope}

في المثال الأول أعلاه، ربما لاحظتَ أننا صرّحنا بخصائصنا المخصصة ثم وصلنا إليها داخل كتلة التصريح نفسها. ذلك لأن نطاق الخاصية المخصصة يحدده المحدِّد. ويشمل هذا النطاق المحدِّد الذي صُرِّح بالخاصية المخصصة من أجله وأي فروع (descendants) لذلك المحدِّد. وإذا كنتَ تعرف كيف يعمل النطاق (scope) في JavaScript، فينبغي أن يبدو هذا النوع من السلوك مشابهًا بعض الشيء.

في المثال أدناه، لن يُنسَّق بخلفية حمراء إلا العنصر الذي له الفئة `cool-paragraph` لأنه فرع للعنصر الذي صُرِّح فيه بخاصيتنا المخصصة.

```html
<div class="cool-div">
  <p class="cool-paragraph">Check out my cool, red background!</p>
</div>

<p class="boring-paragraph">I'm not in scope so I'm not cool.</p>
```

```css
.cool-div {
  --main-bg: red;
}

.cool-paragraph {
  background-color: var(--main-bg);
}

.boring-paragraph {
  background-color: var(--main-bg);
}
```

#### المحدِّد :root {#the-root-selector}

قد تكون هناك أوقات تريد فيها تقييد نطاق خاصية مخصصة، لكنك قد ترغب في أن تتمكن من استخدام خصائص مخصصة أخرى في محدِّدات كثيرة غير مترابطة. وأحد الحلول البديلة هو التصريح بالخاصية المخصصة نفسها في مجموعة من المحدِّدات، لكن ذلك يُفقد أحد أغراض استخدام الخصائص المخصصة أصلًا (سهولة تغيير مواضع متعددة لقيمة ما دفعة واحدة).

والحل الأفضل هو التصريح بتلك الخصائص المخصصة على المحدِّد `:root`، وهو في جوهره الشيء نفسه كالمحدِّد `html` عدا أن له خصوصية أعلى.

```html
<p class="cool-paragraph">Lorem ipsum dolor sit amet.</p>

<p class="exciting-paragraph">Lorem ipsum dolor sit amet.</p>
```

```css
:root {
  --main-color: red;
}

.cool-paragraph {
  color: var(--main-color);
}

.exciting-paragraph {
  background-color: var(--main-color);
}
```

بالتصريح بخاصيتنا المخصصة على المحدِّد `:root` في المثال أعلاه، يمكننا الوصول إليها في *أي* محدِّد صالح آخر داخل ملف CSS الخاص بنا، لأن أي محدِّد آخر يُعد فرعًا للمحدِّد `:root`.

### إنشاء السمات بالخصائص المخصصة {#creating-themes-with-custom-properties}

إضافةً إلى أنه يتيح لنا الوصول إلى الخصائص المخصصة على نحو أشمل، يمنحنا المحدِّد `:root` طريقة لإضافة السمات إلى صفحاتنا:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="PojVRMb" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

<span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/PojVRMb">
Theme Toggle | CSS Custom Properties</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

أولًا، بما أننا لا نملك وصولًا مباشرًا إلى العنصر الجذر في تبويب HTML في codepen، فقد طبّقنا فئة افتراضية هي `dark` باستخدام قائمة الإعدادات. لا تتردد في فتح الـ pen وتغيير هذا الإعداد لترى كيف يتصرف! ثم أنشأنا في CSS لدينا نطاقين لخصائصنا المخصصة على المحدِّد `:root`، أحدهما للحالة التي يكون فيها للعنصر `html` (أو الجذر) فئة `dark` والآخر للحالة التي يكون فيها له فئة `light`. وتستخدم محدِّداتنا الأخرى بعد ذلك قيم أي خصائص مخصصة بحسب الفئة الموجودة حاليًا على عنصرنا الجذر.

#### استعلامات الوسائط (Media queries) {#media-queries}

إن منح المستخدمين القدرة على تبديل السمة بأنفسهم أمر رائع، لكن هناك خيارًا آخر لضبط سمة ربما صادفته في مواقع أو تطبيقات معينة: استخدام إعداد السمة من نظام تشغيل المستخدم أو وكيله (user agent) مثل المتصفح. ويمكن فعل ذلك باستخدام استعلام الوسائط `prefers-color-scheme`، الذي يتيح لك تطبيق أنماط مختلفة بناءً على جهاز المستخدم أو إعداداته، مثل حجم الشاشة أو تفضيل السمة (الوضع الفاتح/الداكن).

يتحقق الاستعلام `prefers-color-scheme` مما إذا كان المستخدم قد اختار سمة في نظام التشغيل أو المتصفح لديه. لا تقلق، سنتناول استعلامات الوسائط بمزيد من التفصيل لاحقًا. أما الآن، فجرّب تغيير سمة نظام التشغيل أو المتصفح لترى المثال يتحدث لحظيًا!

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="powGZzE" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

<span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/powGZzE">
Theme Query | CSS Custom Properties</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

أضفنا أولًا خصائص مخصصة على العنصر `:root` خارج استعلام الوسائط. وهذا يمنحنا سمة افتراضية في حال لم يكن لدى المستخدم تفضيل مضبوط في نظام التشغيل أو وكيله، أو إذا كان المتصفح لا يدعم استعلام الوسائط. وفي هذه الحالة نستخدم ألوان السمة «الفاتحة» بوصفها الافتراضية. ثم أضفنا استعلام وسائط `prefers-color-scheme` للحالة التي يكون فيها لدى المستخدم سمة داكنة مضبوطة في تفضيلاته.

يمكن أن يكون استخدام استعلام الوسائط `prefers-color-scheme` مفيدًا جدًا للمستخدمين لأنه لا يتطلب منهم تغيير السمة يدويًا إلى المفضلة لديهم. ومع ذلك، عليك الانتباه إلى بعض الأمور عند استخدام استعلام الوسائط هذا:

1. القيمتان `dark` و`light` فقط هما القيمتان الصالحتان لاستعلام الوسائط، ولذلك لا يمكنك استخدامه لتطبيق أي سمات تتجاوز هاتين السمتين الأساسيتين.
1. القيمة `light` لاستعلام الوسائط هي في الواقع للحالة التي يحدد فيها المستخدم سمة فاتحة *أو* لا يكون لديه تفضيل مضبوط.
1. لا يتيح للمستخدمين تغيير السمة بأنفسهم، وقد يظل ذلك مهمًا في حالات قد يرغب فيها المستخدم في استخدام السمة المعاكسة لتلك التي يفضلها نظام تشغيله/وكيله، لأي سبب كان.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. يُعد هذا [الفيديو عن خصائص CSS المخصصة](https://www.youtube.com/watch?v=PHO6TBq_auI) (بالإنجليزية) مقدمة رائعة. شاهده.
1. اقرأ صفحة MDN [استخدام خصائص CSS المخصصة (Using CSS custom properties)](https://developer.mozilla.org/en-US/docs/Web/CSS/Using_CSS_custom_properties#inheritance_of_custom_properties) (بالإنجليزية) بدءًا من قسم "Inheritance of custom properties".
1. شاهد [Using CSS custom properties](https://www.youtube.com/watch?v=_2LwjfYc1x8) (بالإنجليزية) لـ Kevin Powell، الذي يعرض طرائق أنيقة لاستخدام الخصائص المخصصة.
1. افتح المفتش (inspector) في هذه الصفحة لفحص الأنماط ومعرفة كيف يستخدم Odin بعض الخصائص المخصصة.

</div>
