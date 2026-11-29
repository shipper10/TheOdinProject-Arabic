### مقدمة {#introduction}

والآن لنستكشف حركات CSS باستخدام الإطارات المفتاحية (keyframes). سيوسّع هذا ما صادفتَه من انتقالات CSS ويتعمّق في الفروق بينهما.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- الفروق بين انتقالات CSS وحركات CSS.
- كيفية ضبط الخصائص الفرعية للحركة.
- كيفية ترتيب حركة بتسلسل زمني باستخدام الإطارات المفتاحية.

### الحركات مقابل الانتقالات {#animations-vs-transitions}

تتيح لك الحركات (animations) تحريك العناصر من تكوين نمط إلى آخر. هل يبدو هذا مألوفًا؟ لن تكون مخطئًا إن فكرتَ: «حسنًا، ما فائدة تعلّم الحركات إن كانت تقريبًا مثل الانتقالات؟» لكن الحركات توسّع كثيرًا بعض القدرات التي لا تملكها الانتقالات. ومن الفروق:

- صُمّمت الانتقالات لتحريك عنصر من حالة إلى أخرى. وهي *تستطيع* التكرار في حلقة، لكنها لم تُصمَّم لذلك. أما الحركات فقد *صُمّمت* بهدف تمكين الحلقات صراحةً.

- تحتاج الانتقالات إلى مُشغِّل (trigger)، مثل استخدام الأصناف الزائفة كـ `:hover` أو `:focus`، أو بإضافة/إزالة فئة عبر JavaScript. أما الحركات فلا تحتاج إلى مُشغِّل كهذا. فبمجرد أن تضع عناصرك في مكانها وتعرّف CSS، ستبدأ الحركة بالعمل فورًا إن كان ذلك ما طلبتَه منها.

- الانتقالات ليست مرنة بقدر الحركات. فحين تعرّف انتقالًا، تخيّل أنك ترسل ذلك العنصر في رحلة على خط مستقيم من النقطة A إلى النقطة B. نعم، يمكن للخاصية `transition-timing-function` أن تضيف بعض التنوع إلى توقيت هذا التغيّر، لكنها لا تُقارن بمقدار المرونة التي تضيفها الحركات.

وإجمالًا، لكلٍّ من الحركات والانتقالات استخداماتها، فإلى جانب مراعاة الفروق أعلاه ينبغي أن تستخدم أفضل حكم لديك أيضًا. فمثلًا، إذا احتجتَ إلى تغيير عتامة عنصر ما حين يكون نشطًا فستكون الحركة مبالغة، لكن إن احتجتَ إلى تنفيذ شيء أكثر تعقيدًا، فستوفر لك الحركات الأدوات التي تحتاج إليها.

### خصائص الحركة {#animation-properties}

لنشاهد حركة قيد العمل لنرى ما كنا نتحدث عنه.

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="jOGENZz" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/jOGENZz">
  keyframes 1 longhand</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

لاحظ كيف أن الحركة تعمل بالفعل وكيف تكرر نفسها باستمرار. سنتناول قاعدة `@keyframes` في أسفل مثالنا بعد قليل، فلنركّز الآن على خصائص الحركة الفعلية المستخدمة في المثال أعلاه:

```css
#ball {
  /* ... other CSS properties ... */
  animation-duration: 2s;
  animation-name: change-color;
  animation-iteration-count: infinite;
  animation-direction: alternate;
}
```

تُعرف هذه بمرحلة الضبط (configuration) حيث نعرّف خصائص الحركة على العنصر `#ball`، وهي النصف الأول فقط من تعريف الحركة. وفي مثالنا لدينا:

- القيمة `animation-duration` ثانيتان. وهذا يعني أن العنصر `#ball` سيحتاج إلى ثانيتين لإكمال دورة حركة واحدة.

- عرّفنا `animation-name` ليكون "change-color"، وهو أساسي لقسم `@keyframes` القادم تاليًا. وهذا مجرد اسم مخصص وليس قيمة CSS معينة. كان بإمكاننا تسميته "pineapples" لو شئنا، لكن لأغراضنا يناسبنا "change-color" جيدًا.

- ضبطنا `animation-iteration-count` على `infinite`، أي أن هذه الحركة ستعمل إلى الأبد. ويمكنك ضبطه على 1 أو 2 أو أي عدد تريده من التكرارات.

- ضبطنا `animation-direction` على `alternate`. وتقرر هذه الخاصية هل ينبغي لحركتنا أن تتبادل الاتجاه عند إكمال دورة واحدة، أم أن تعود إلى نقطة البداية وتكرر نفسها. وهنا يعني ذلك أن `#ball` سيعود بسلاسة إلى لونه الأصلي بدلًا من «القفز» مباشرةً إلى الأحمر.

### الإطارات المفتاحية (Keyframes) {#keyframes}

حان الآن وقت تناول النصف الثاني من تعريف الحركة باستكشاف القاعدة `@keyframes` (at-rule).

```css
@keyframes change-color {
  from {
    background-color: red;
  }

  to {
    background-color: green;
  }
}
```

تشير القاعدة `@keyframes` إلى الاسم 'change-color' الذي عرّفناه سابقًا. ثم نستخدم الخاصيتين `from` و`to` لتغيير `background-color` للعنصر `#ball` من الأحمر إلى الأخضر.

من المهم أن تعرف أن الإطارات المفتاحية تستخدم نسبة مئوية للإشارة إلى أوقات حدوث الحركة، وأن العبارتين `from` و`to` هما في الواقع اسمان بديلان لـ `0%` و`100%` على التوالي. ويمكنك قراءة `from/0%` على أنها «عند الثانية صفر» و`to/100%` على أنها «عند الثانيتين» بحسب `animation-duration` في مثالنا أعلاه. وليست هناك قاعدة صارمة بشأن ما إذا كان ينبغي استخدام `from/to` أو `0%/100%`. فقط اختر أسلوبًا والتزم به.

وتحدد القاعدة `@keyframes` أيضًا دورة حركة واحدة. فلو غيّرنا `animation-iteration-count` من قبل إلى 2 لتغيّر `background-color` للكرة من الأحمر إلى الأخضر، ثم من الأخضر إلى الأحمر، ثم تتوقف الحركة. احرص على ألا تعتبر التكرار الواحد حلقة كاملة، بل دورة واحدة من البداية إلى النهاية (أو من النهاية إلى البداية عند تبديل الاتجاه).

حان الآن وقت تقديم الصيغة المختصرة لخصائص الحركة ولمحة عن المرونة الإضافية في تدوين الإطارات المفتاحية. شاهد المثال الحي أدناه ثم ألقِ نظرة على الصيغة.

<p class="codepen" data-height="300" data-theme-id="dark" data-default-tab="css,result" data-slug-hash="zYExOLQ" data-editable="true" data-user="TheOdinProjectExamples" style="height: 300px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 2px solid; margin: 1em 0; padding: 1em;">

  <span>See the Pen <a href="https://codepen.io/TheOdinProjectExamples/pen/zYExOLQ">
  keyframes 2 shorthand</a> by TheOdinProject (<a href="https://codepen.io/TheOdinProjectExamples">@TheOdinProjectExamples</a>)
  on <a href="https://codepen.io">CodePen</a>.</span>

</p>

<script async src="https://cpwebassets.codepen.io/assets/embed/ei.js"></script>

```css
#ball {
  /* ... other CSS properties ... */
  background-color: red;
  animation: 2s change-color infinite alternate;
}

@keyframes change-color {
  from {
    background-color: red;
  }
  
  50% {
    transform: scale(2);
    background-color: blue;
  }

  to {
    background-color: green;
  }
}
```

أضفنا هنا إطارًا مفتاحيًا آخر للحظة التي تكون فيها `animation-duration` عند 50%، أي ثانية واحدة. وهذا يعني أنه إلى جانب تغيّر `background-color` إلى قيمة إضافية، فقد حددنا أيضًا أن تتضاعف الكرة في الحجم. وانتبه فقط إلى أن الإطارات المفتاحية الإضافية تُعرَّف دائمًا بنسب مئوية. ولا يجوز أن تستخدم القيمتان `0%/100%` وحدهما الاسمين البديلين `from/to`.

نأمل أن يمنحك هذا لمحة عن القوة التي توفرها لك صيغة `@keyframes` في التحكم بحركة خصائص عنصر ما. فيمكنك إضافة إطارات مفتاحية متى شئت، والتحكم في أي خصائص CSS قابلة للتحريك تريدها، وامتلاك القدرة على إضافة لمسة إبداعية حقيقية إلى عناصر موقعك.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اكتب الشيفرة مع هذه [المقالة من MDN عن استخدام حركات CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Animations/Using_CSS_animations) (بالإنجليزية).
1. اقرأ [مرجع @keyframes](https://developer.mozilla.org/en-US/docs/Web/CSS/@keyframes) (بالإنجليزية) لتكوّن فهمًا أعمق لكيفية تنفيذ الإطارات المفتاحية.
1. اقرأ هذا [الدليل التفاعلي للإطارات المفتاحية](https://www.joshwcomeau.com/animation/keyframe-animations/) (بالإنجليزية).
1. والآن لنصنع بعض الحركات الرائعة! أكمل التمارين في [مجلد `advanced-html-css/animation` في مستودع تمارين CSS لدينا](https://github.com/TheOdinProject/css-exercises/tree/main/advanced-html-css/animation) (بالإنجليزية) (تذكّر أن التعليمات في ملف README) بالترتيب:
   - `01-button-hover`
   - `02-pop-up`
   - `03-dropdown-menu`

</div>
