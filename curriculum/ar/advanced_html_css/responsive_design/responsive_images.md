### مقدمة {#introduction}

تتطلب الصور عناية خاصة في المواقع المتجاوبة. يعرض هذا الدرس بعض المشكلات التي تنشأ عند العمل مع الصور المتجاوبة والخيارات المتاحة لك للتعامل معها.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- ستتعلّم كيف تجعل صورك تتصرف بصورة صحيحة عند تغيير حجمها بـCSS.
- ستتعلّم كيف تقدّم صورًا مختلفة بحسب حجم الشاشة.

### الأساسيات {#the-basics}

أبسط مشكلة ستواجهها عند العمل مع الصور المتجاوبة هي نسبة العرض إلى الارتفاع (aspect ratio)، أي العلاقة بين العرض والارتفاع. فإذا قلّصتَ عرض صورة على الشاشات الأصغر ولم تتعامل مع الارتفاع، فستظهر الصورة مشوّهة!

وحل هذه المشكلة سهل للغاية، وقد ذكرناه في درس سابق: لا تحدد العرض والارتفاع معًا. فإذا أُعطيت الصورة عرضًا مرنًا وضُبط الارتفاع على `auto`، فينبغي أن تحتفظ بنسبة عرضها إلى ارتفاعها على الوجه الصحيح.

### background-size وbackground-position وobject-fit {#background-size-background-position-and-object-fit}

ماذا لو كنتَ لا تريد أن تنكمش صورتك (في الارتفاع والعرض معًا)؟ تمثل `background-size` و`object-fit` خاصيتين يمكنهما منحك قدرًا أكبر من المرونة (والتورية مقصودة) في كيفية التعامل مع نسب العرض إلى الارتفاع.

`background-position` و`background-size` خاصيتان تعملان على العناصر التي لها صورة خلفية، ولا تعملان على وسوم `img` العادية. سترى بعض الأمثلة والتفاصيل في مادة القراءة لاحقًا، لكن يمكنك الحصول على قدر كبير من التحكم في عرض صور الخلفية وموضعها بالعمل مع هاتين الخاصيتين. فمثلًا، ستضمن `background-position: center` أن تكون الصورة دائمًا في منتصف حاويتها، حتى لو كانت الحاوية أصغر من أن تتسع للصورة كاملة. وستعيد `background-size: cover` تحجيم الصورة بحيث تملأ حاويتها دائمًا بالكامل مع اقتطاع أقل قدر ممكن.

وهذا عرض تجريبي صغير يمكنك العبث به:

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="powxJXV" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/powxJXV">
  background | CSS Responsiveness</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

تعمل `object-fit` بطريقة مشابهة، لكنها مخصصة لوسوم `img`. فمع الخاصية `object-fit` *يمكنك* تحديد عرض وارتفاع لصورك، ثم إخبار الصورة كيف ينبغي أن تلائم نفسها مع تلك الأبعاد. والقيمة الافتراضية لـ`object-fit` هي `fill`، وهي تمدّ الصورة لتناسب الأبعاد، لكن مثلما في `background-size` يمكنك أيضًا أن تطلب منها `cover` أو `contain` الصورة.

وهذا عرض تجريبي لـ`object-fit` على صورة. افتح هذا العرض على CodePen وغيّر حجم المتصفح لترى كيف تتفاعل الصورة.

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="NWgOGGX" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/NWgOGGX">
  object-fit</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

### تحكم أكبر! {#even-more-control}

من الممكن أيضًا حرفيًا استخدام صور *مختلفة* لأحجام الشاشات المختلفة. وهذا يمنحك أكبر قدر من التحكم في كيفية عرض صورك تمامًا عند الدقات المختلفة. فمثلًا، بدلًا من الاكتفاء بالاعتماد على `object-fit` لإبقاء موضوع الصورة الفوتوغرافية داخل الإطار، يمكنك تقديم نسخة مقتطعة منها على الشاشات الأصغر. وهناك طريقتان لتحقيق ذلك، لكن أكثرهما مرونة استخدام الوسم `<picture>`، الذي ستتعلّم المزيد عنه في المهمة.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اطّلع أولًا على توثيق [background-size](https://developer.mozilla.org/en-US/docs/Web/CSS/background-size) و[background-position](https://developer.mozilla.org/en-US/docs/Web/CSS/background-position) و[object-fit](https://developer.mozilla.org/en-US/docs/Web/CSS/object-fit) (بالإنجليزية). ينبغي أن توضح العروض التجريبية في تلك الصفحات طريقة استخدامها.
1. مقالة MDN [Responsive Images](https://developer.mozilla.org/en-US/docs/Learn/HTML/Multimedia_and_embedding/Responsive_images) (بالإنجليزية) مدخل إلى تقديم الصور المتجاوبة في HTML.
1. مقالة CSS Tricks [Guide to the Responsive Images Syntax in HTML](https://css-tricks.com/a-guide-to-the-responsive-images-syntax-in-html/) (بالإنجليزية) مقالة رائعة تتعمق أكثر في كيفية تنفيذ الصور المتجاوبة فعليًا.

</div>
