### مقدمة {#introduction}

هل تتذكر JavaScript؟ لماذا تعلمناها؟ حسنًا، تريد أحيانًا قدرًا أكبر من التفاعلية في متصفحك،
مثل إخفاء جزء من صفحتك أو إظهاره. والذهاب والإياب إلى خادمك أمر غير عملي. وهنا تأتي JavaScript:
تقترح Rails استخدام إطار عمل JS هو Stimulus لتعزيز HTML لديك. يمنحك Stimulus طريقة لإنشاء متحكمات قابلة لإعادة الاستخدام
واستخدامها، تعطيك قدرًا إضافيًا صغيرًا من التفاعلية.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- كيف تربط متحكمات Stimulus بـ HTML لديك.
- كيف تستخدم الأهداف (targets) بدلًا من محددات الاستعلام (query selectors).
- كيف تستخدم سمات الإجراءات (action attributes) بدلًا من مستمعات الأحداث (event listeners).
- أين تحتفظ بالحالة (state).
- كيف تستخدم دوال دورة الحياة الراجعة (lifecycle callbacks).
- كيف تجعل متحكماتك قابلة لإعادة الاستخدام.
- كيف تجعل متحكماتك قابلة للتخصيص بالسمات.

### الفكرة {#the-idea}

Stimulus إطار عمل متواضع. يترك الأمور في معظمها لك، لكنه يمنحك طريقة متسقة لفعل الأشياء.
وهو يستخدم سمات البيانات `data-attributes` في HTML لربط السلوك وإعداده في HTML لديك. لننظر في مثال HTML
من الدليل (handbook):

```html
<div data-controller="clipboard">
  PIN: <input data-clipboard-target="source" type="text" value="3737" readonly>
  <button data-action="click->clipboard#copy">Copy to Clipboard</button>
</div>
```

اقرأ المثال بعناية، وانتبه بشكل خاص إلى سمات البيانات! هل تستطيع تخمين ما يفعله المثال؟

يستخدم هذا المثال ثلاث سمات بيانات: `data-controller` و`data-clipboard-target` و`data-action`. فما
الغرض منها؟

- **data-controller** مضبوطة على `clipboard`، وهي تقول: «يا Stimulus، نريد تعزيز هذا HTML ببعض سلوك الحافظة
(clipboard).»
- **data-clipboard-target** مضبوطة على `source`، وهي تقول: «هذا هو `source` الذي سنستخدمه لمتحكم الحافظة
لدينا.»
- **data-action** مضبوطة على `click->clipboard#copy`، وهي تقول: «عند النقر، استدعِ الإجراء `copy` من متحكم الحافظة
لدينا.»

وبذلك تتيح هذه السمات الثلاث معًا السلوك التالي: عندما ينقر المستخدم (`click`) على الزر، تُستخدم الدالة
`copy` من متحكم Stimulus `clipboard` مع حقل الإدخال بوصفه `source`. وسيتولى متحكم JavaScript، الذي لم نره بعد،
بقية العمل وينسخ قيمة الهدف المصدر إلى حافظة المستخدم.

ألم يكن يُفترض أن يكون هذا درس JavaScript؟ بلى، لكن النقطة أن Stimulus إطار عمل يبدأ من HTML أولًا.
فهو لا يولّد HTML عادةً، بل يربط السلوك بـ HTML الموجود لديك برشّات من JavaScript.
وباستخدام بعض سمات البيانات باتساق، يمكننا قراءة HTML ومعرفة أين عُزِّز.

انظر إلى هذا HTML دون سمات البيانات الخاصة التي يستخدمها Stimulus:

```html
<input id="pin-code" value="1337" readonly>
<button id="pin-button">Copy to Clipboard</button>
```

من المفترض أن يحدث شيء ما عند النقر على هذا الزر. لكنك لا تستطيع أن تعرف من HTML
وحده كيف رُبطت الأمور. عليك أن تبحث عن JavaScript ما يعالج هذا السلوك.

فلنستعرض إذن الجوانب الأساسية لمتحكمات Stimulus. لا تقلق إن لم تفهم
كل شيء من القراءة الأولى؛ فالمهام ستعطي معلومات أعمق.

### متحكم Stimulus {#the-stimulus-controller}

يُربط متحكم Stimulus بعنصر DOM بالإعلان عنه بالسمة `data-controller`.

```html
<input data-controller="input">
```

سيربط هذا متحكم Stimulus الموجود في `app/javascript/controllers/input_controller.js`.
وإذا أردت إضافة
متحكم جديد، فأنشئ ملفًا `some_name_controller.js` وسيُحمَّل تلقائيًا.

يبدو المتحكم الفارغ هكذا تقريبًا:

```javascript
import { Controller } from "@hotwired/stimulus"
export default class extends Controller {}
```

لا يفعل هذا المتحكم شيئًا؛ إنه يُظهر فقط كيف يستورد الصنف `Controller` الذي نستخدمه أساسًا.
وكما ترى، لا يوجد أي ذكر لاسم المتحكم. فالاسم يُستنتج من اسم الملف
(يصبح `input_controller.js` هو `input`).

وهذا ينشئ نطاقًا (scope). فكل السمات التالية لن تعمل إلا ضمن نطاق ذلك المتحكم / عنصر DOM.

### تشغيل إجراء {#triggering-an-action}

تعلمت كيف تشغّل الأحداث باستخدام مستمعات الأحداث؛ أما في Stimulus فتستخدم بدلًا من ذلك سمات `data-action`
لتنفيذ JavaScript تستجيب لنقرة المستخدم أو لإدخاله.

فبدلًا من

`document.querySelector("button").addEventListener("click", showAlert)`

نكتب HTML التالي:

```html
<div data-controller="alert">
  <button data-action="click->alert#show">Alert me!</button>
</div>
```

الآن سيؤدي النقر على الزر إلى تشغيل الإجراء في متحكم Stimulus المرتبط:

```javascript
// app/javascript/controllers/alert_controller.js
import { Controller } from "@hotwired/stimulus"
export default class extends Controller {
    show() {
        alert("Hey from Stimulus");    
    }
}
```

### تحديد العناصر {#selecting-elements}

تعلمت كيف تصل إلى عناصر DOM بالمحددات، مثل `document.querySelector` و`document.getElementById`.
وهنا أيضًا يمنحك Stimulus طريقة للإعلان في HTML عن العناصر التي تريد تحديدها:

```html
<div data-controller="greeter">
  <input type="text" data-greeter-target="name">
  <button data-action="click->greeter#greet">Greet me</button>
  <div data-greeter-target="output"></div>
</div>
```

لاحظ `data-greeter-target`. يمكن بعد ذلك استخدام الأهداف في متحكمك:

```javascript
// app/javascript/controllers/greeter_controller.js
import { Controller } from "@hotwired/stimulus"
export default class extends Controller {
    static targets = ["name", "output"]
    greet() {
        this.outputTarget.innerHTML = `Hello ${this.nameTarget.value}!`
    }
}
```

عليك الإعلان عن أهدافك، وبعد ذلك يوفر لك Stimulus الخصائص التالية في متحكمك:

- `this.nameTarget` - أول عنصر DOM يطابق اسم الهدف.
- `this.nameTargets` - مصفوفة بكل الأهداف التي تطابق الاسم.
- `this.hasNameTarget` - مؤشر منطقي (Boolean) يبين ما إذا كان الهدف ذو هذا الاسم ضمن النطاق.

### الاحتفاظ بالحالة {#keeping-state}

يمكن أن تكون لمتحكم Stimulus حالته الداخلية، أي يمكنك الاحتفاظ بالبيانات في المتحكم. مع أنك عادةً تريد
إبقاء ذلك في أدنى حد.

فأي شيء تعرّفه على `this` يكون متاحًا في كل أنحاء المتحكم:

```javascript
export default class extends Controller {
    connect() {
        this.count = 0
    }
  
    addOne() {
        this.count++
    }
}
```

ويتيح لك Stimulus أيضًا الإعلان عن سمات قيم محددة تتيح لك الاستماع إلى التغييرات:

```javascript
// app/javascript/controllers/counter_controller.js
export default class extends Controller {
    static values = { count: {type: Number, default: 0} }
  
    addOne() {
        this.countValue++
    }
    
    countValueChanged() {
        console.log(this.countValue)
    }
}
```

فهنا نعلن عن قيمة count نتفاعل معها: ستُستدعى الدالة `countValueChanged` تلقائيًا
كلما تغيرت القيمة. وكما قلنا، Stimulus يبدأ من HTML أولًا. لذا فإن HTML يعرض القيمة فعليًا
على العنصر الذي يعيش فيه المتحكم:

```html
<div data-controller="counter" data-counter-count-value="0"></div>
```

فـ HTML أعلاه سيعكس دائمًا قيمة `this.countValue`. وإذا غيّرت القيمة عبر إجراء في
المتحكم، فستُحدَّث قيمة HTML. وكذلك إذا غيّرت القيمة في HTML، فسيُستدعى الاستدعاء الراجع `countValueChange`.

قد يبدو هذا مجردًا بعض الشيء الآن، لكنه يفتح إمكانيات مثيرة للاهتمام حقًا في حالات استخدام كثيرة.

### استخدم سمات الأصناف لجعل متحكماتك أكثر قابلية للإعداد {#use-class-attributes-to-make-your-controllers-more-configurable}

يُفضَّل كتابة متحكمات Stimulus بحيث تكون قابلة لإعادة الاستخدام. وغالبًا ستريد تبديل صنف CSS معين على عنصر أو إزالته أو إضافته.
لكن الصنف قد يختلف في كل مرة. فمثلًا تريد أحيانًا
تبديل صنف `hidden`، وأحيانًا صنف `active`. وفي هذه الحالات يمكنك إعداد متحكمك
بسمة تحدد صنف CSS المراد استخدامه:

```html
<div data-controller="toggle" data-toggle-change-class="hidden"></div>
```

وفي متحكمك:

```javascript
// app/javascript/controllers/toggle_controller.js
export default class extends Controller {
  static classes = [ "change" ]

  toggle() {
    this.element.classList.toggle(this.changeClass)
  }
}
```

### الإعداد باستخدام دوال دورة الحياة {#set-up-stuff-with-the-lifecycle-functions}

غالبًا ستريد استخدام Stimulus لاستخدام مكتبات JavaScript من جهات خارجية مع شيفرتك. مثلًا لتحويل
حقل إدخال القائمة المنسدلة العادي إلى حقل تفاعلي أنيق بإكمال تلقائي. وهذا يعني أنك تريد تنفيذ
شيفرة JavaScript ما كلما كان لديك حقل كهذا.

```html
<select name="foods" id="foods" data-controller="select">
  <option value="Pizza">Pizza</option>
  ...
</select>
```

في هذه الحالة لا يفعل المستخدم شيئًا يمكنك الاستجابة له، فهو على الأرجح قادم للتو من صفحة أخرى. ولمثل
هذه الحالات يمكنك استخدام دوال دورة الحياة في Stimulus. وسنغطي الأهم فقط الآن: `connect`

```javascript
import { Controller } from "@hotwired/stimulus"
import Choices from 'choices.js'

export default class extends Controller {
  connect() {
    new Choices(this.element)
  }
}
```

إذن connect دالة خاصة تُستدعى كلما ظهر عنصر فيه `data-controller="controller-name"`
في DOM. وهي بذلك الحل الأمثل لتغيير أشياء في HTML الذي ظهر للتو على الصفحة.

### تلميح صغير عن الأشياء المكونة من عدة كلمات {#a-little-hint-on-things-containing-multiple-words}

لأن Stimulus يعيش بين HTML وJavaScript فقد يكون من المربك قليلًا ترتيب كيفية تسمية المتحكمات والإجراءات والأهداف.
بعض الأشياء تستخدم `camelCase` وبعضها `kebab-case`. ويساعد هذا المقتطف الصغير على معرفة ما تحتاج إليه:

```html
<div data-controller="reset-input">
  <input 
    data-reset-input-target="twoWords"
    data-action="keyup->reset-input#updateButton"
  >
</div>
```

### الخلاصة {#summary}

يمنحك Stimulus طريقة لجعل HTML لديك أكثر تفاعلية، وباستخدام سمات البيانات يُظهر HTML لديك أين
ستتفاعل JavaScript لديك مع HTML. كانت هذه مقدمة عامة فقط؛ وستتعمق المهام التالية
أكثر.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

- اقرأ [دليل Stimulus (Stimulus Handbook)](https://stimulus.hotwired.dev/handbook/origin) (بالإنجليزية) لتكوين نظرة عامة عن كيفية البرمجة
باستخدام Stimulus.
- شاهد [فيديو الدرس التعليمي لـ Stimulus 2.0](https://www.driftingruby.com/episodes/the-stimulus-2-0-tutorial) (بالإنجليزية)؛ فقد يعطيك
إحساسًا بكيفية العمل مع متحكمات Stimulus. ويمكنك تجاهل الجزء الخاص بالتثبيت مع Webpacker لأننا
سنستخدم المعيار الجديد في Rails وهو خرائط الاستيراد.
- احرص أيضًا على قراءة [قسم مرجع Stimulus](https://stimulus.hotwired.dev/reference/controllers) (بالإنجليزية)، إن
لم تكن قد فعلت. لا تقلق إن لم يعلق كل شيء في ذهنك، لكن ينبغي أن تعرف أين تبحث عمّا تحتاج إليه.

</div>

#### تمارين {#exercises}

للتدرب تحتاج إلى إنشاء تطبيق Rails قياسي جديد. سيُثبَّت Stimulus افتراضيًا مع Rails 7.0.

- اكتب بعض HTML يستخدم المتحكم النموذجي في `app/javascript/controllers/hello_controller.js`
- أنشئ متحكم تبديل (toggle) خاصًا بك واستخدمه في عرضك. ينبغي أن يكون قادرًا على إظهار العناصر وإخفائها عند النقر على
زر.
- تأكد من أن متحكم التبديل لديك قابل لإعادة الاستخدام. حاول أن تجعله يفعل الأشياء التالية:
  - النقر على زر يُظهر عنصرًا آخر (مثل قائمة منسدلة)
  - النقر على عنصر يُخفي العنصر المنقور عليه ويُظهر عنصرًا آخر
  - النقر على خانة اختيار يُبرز العنصر الذي يحتوي خانة الاختيار
- اكتب متحكمًا لحقول النص ذات الطول المحدود. حذّر المستخدم عندما يقترب من الحد الأقصى لعدد الأحرف أو يتجاوزه
(تخيّل مستخدمًا يكتب منشورًا حده الأقصى 280 حرفًا)
- **المشروع**:
عُد إلى مشروع **Flight Booker** لديك وحسّنه:
  - أضف متحكمًا يتيح للمستخدم إضافة راكب آخر بالنقر على زر «إضافة راكب»، يضيف مجموعة حقول أخرى لإدخال تفاصيل الراكب (تلميح: اطلع على [وسم \<template\>](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/template) (بالإنجليزية)).
  - اسمح بإزالة الركاب الموجودين بالنقر على زر «إزالة»، يزيل مجموعة واحدة من حقول الراكب (تأكد من أن الإرسال إلى الخادم ما زال يعمل كما هو متوقع)
  - امنع إزالة آخر مجموعة من تفاصيل الركاب.

### مصادر إضافية {#additional-resources}

يحتوي هذا القسم على روابط مفيدة لمحتوى ذي صلة. وهو غير مطلوب، فاعتبره مكمّلًا.

- [Better Stimulus](https://www.betterstimulus.com/) (بالإنجليزية)، مصدر جيد يعرض أفضل الممارسات في Stimulus
- [Stimulus Components](https://stimulus-components.netlify.app/) (بالإنجليزية)، مجموعة من مكونات Stimulus القابلة لإعادة الاستخدام
