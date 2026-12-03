### مقدمة {#introduction}

كيف يمكننا إجراء عمليات التلاعب بـ DOM التي نجريها عادةً في JavaScript الخالصة؟ وهل هذا ممكن أصلًا في React بسبب طبيعتها التصريحية (declarative)؟ وماذا عن تحسين الأداء؟ كما نعلم جميعًا، عندما تتغير الحالة ستحاول React إعادة عرض المكوّن، مما يعني أنها ستتلف جميع المتغيرات المحلية التي لا تتحكم فيها React وتعيد تنفيذها. وهذا النموذج الذهني يصلح أيضًا للدالة العادية التي تنشئها، فالمكوّن مجرد دالة. وبما أن الأمر كذلك، ألن يبطئ ذلك التطبيق إذا كانت لدينا عملية حسابية مكلفة جدًا تُعاد مع كل إعادة عرض؟

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- الخطّاف `useRef` وحالات استخدامه.
- الحفظ المؤقت (memoization) وكيف يمكن استخدام `useCallback` و`useMemo`.
- الحفظ المؤقت التلقائي مع React Compiler.

### الخطّاف useRef {#the-useref-hook}

يتيح لك الخطّاف `useRef` إدارة قيمة غير مطلوبة للعرض. وهو بديل للحالة، فحين تريد من مكوّن أن «يتذكر» بعض المعلومات، لكنك لا تريد أن تتسبب تلك المعلومات في عمليات عرض جديدة، يمكنك استخدام هذا الخطّاف.

وغالبًا ما تُستخدم المراجع (refs) عند أداء إجراءات أمرية (imperative) أو الوصول إلى عناصر محددة معروضة في DOM. ويمكن للمراجع أيضًا أن *تحتفظ* بالقيم طوال دورة حياة المكوّن، أي أن قيمة المرجع لن تُتلف في كل مرة يُعاد فيها عرض المكوّن. وهذا مفيد جدًا حين تريد تخزين قيمة تريد بقاءها طوال دورة حياة المكوّن دون تخزينها في حالة.

#### التلاعب بـ DOM {#dom-manipulation}

عند بناء تطبيقات الويب، تحتاج أحيانًا إلى تحكم أكثر مباشرةً في عناصر محددة في DOM. ويأتي الخطّاف `useRef` لإنقاذك بتوفير طريقة للوصول إلى تلك العناصر والتفاعل معها.

تخيّل زرًا في صفحة ويب، وتريد تركيز المؤشر (focus) على ذلك الزر عند تحميل الصفحة. يمكنك تحقيق ذلك باستخدام الخطّاف `useRef`. إليك كيف يعمل:

```jsx
import { useRef, useEffect } from "react";

function ButtonComponent() {
  const buttonRef = useRef(null);

  useEffect(() => {
    buttonRef.current.focus();
  }, []);

  return <button ref={buttonRef}>Click Me!</button>;
}
```

التنفيذ مباشر:

1. استوردنا `useRef` و`useEffect` من الوحدة `react`.
1. نستدعي `useRef` بوسيط `null`، فتُرجع كائنًا له خاصية تسمى `current` قيمتها الأولية هي الوسيط الممرَّر (وهو في هذه الحالة `null`). وهذا الوسيط، كالوسيط الممرَّر إلى `useState`، يُتجاهل في عمليات العرض اللاحقة.
1. أنشأنا `useEffect` ليُنفَّذ مرة واحدة عند تركيب المكوّن، وسيحاول استدعاء الدالة `focus` الخاصة بعنصر الزر.
1. ربطنا `buttonRef` بالسمة `ref` في عنصر الزر. وهذا يُنشئ الصلة بين `buttonRef` والزر في DOM.

كلما حُمّل موقعك، سيركّز تلقائيًا على عنصر الزر. قد تسأل: كيف يمكن أن تكون لديه الدالة `focus` بينما القيمة الأولية هي `null`؟ ينبغي أن تعرف الآن أن `rendering` و`painting of the screen` (العرض ورسم الشاشة) يأتيان أولًا قبل أن تشغّل React الخطّاف `useEffect`. فقد أنشأت بالفعل الصلة بين المرجع والزر قبل تنفيذ التأثير.

وتذكّر أيضًا أن الخطّاف `useRef` لا يقتصر على تركيز العناصر. فيمكن استخدامه في سيناريوهات تلاعب أخرى متنوعة بـ DOM، مثل التمرير إلى موضع محدد وقياس أبعاد عنصر وتشغيل الحركات (animations)، وفي الأساس *أي* تلاعب بـ DOM أجريتَه من قبل بـ JavaScript الخالصة. الاحتمالات لا حصر لها! فمثلًا، يمكننا تغيير `useEffect` في المقطع أعلاه ليفعل ما يلي: تغيير نص الزر، وبعد ثانيتين إعادة النص كما كان. ولا **ينبغي** لك فعل هذا، بل استخدم `useRef` فقط لعمليات DOM غير الهدّامة، لكنه مجرد مثال:

```jsx
useEffect(() => {
  buttonRef.current.focus();
  buttonRef.current.textContent = "Hey, I'm different!";
  let timeout = setTimeout(() => {
    buttonRef.current.textContent = "Click Me!";
  }, 2000);

  return () => {
    clearTimeout(timeout);
  };
}, []);
```

والمثير للاهتمام في هذا أنه **لن** يتسبب أبدًا في إعادة عرض المكوّن!

وسؤال آخر قد يخطر ببالك: «لماذا لا نستخدم ببساطة `querySelector` أو دوال التلاعب الأخرى بـ DOM التي استخدمناها سابقًا في JavaScript الخالصة؟» فالتعامل مع DOM بأنفسنا يُفرغ استخدام React من غايته، وحيثما أمكن ينبغي أن ندع React *تُودِع* (commit) في DOM بنفسها.

ويمكننا أيضًا أن نرى أنه يشبه الخطّاف `useState` من حيث إنه يستطيع تخزين بعض القيم. والفرق الرئيسي أن `useRef` ينشئ مرجعًا قابلًا للتعديل (mutable)، مما يتيح لك تحديث قيمته دون تشغيل إعادة عرض. أما `useState` فيدير حالة غير قابلة للتغيير (immutable) تُشغّل إعادات العرض عند تحديثها.

### الخطّاف useMemo {#the-usememo-hook}

في جميع الأمثلة ننصحك باستخدام [مكوّن Profiler](https://react.dev/reference/react/Profiler) (بالإنجليزية) المتوفر في الوحدة `react`. وإذا أردتَ بديلًا أكثر تفاعلية، فاستخدم `Profiler` في [React Developer Tools](https://react.dev/learn/react-developer-tools) (بالإنجليزية) لقياس أداء العرض. ولاحظ أنك أحيانًا لا تحتاج إلى تحسين أي شيء بسبب سرعة الأمور أصلًا. وكما يقول المثل الشهير في تطوير البرمجيات:

> التحسين المبكر هو أصل كل الشرور -- Donald Knuth، «فن برمجة الحاسوب» (The Art of Computer Programming)

يوفر الخطّاف `useMemo` طريقة لإضافة الحفظ المؤقت (memoization) داخل مكوناتنا. ويُستخدم لتحسين العمليات الحسابية المكلفة أو المعقدة، حيث يخزّن نتيجة استدعاء دالة ويحفظها لاستخدامها لاحقًا دون إعادة حسابها. لكن القيمة المحفوظة تُعاد حسابها *فقط* عند تغير اعتماديات الخطّاف `useMemo`. ونعم، معاملات هذا الخطّاف هي نفسها معاملات الخطّاف `useEffect` الذي تعرفه بالفعل. يأخذ الخطّاف وسيطين: دالة رد نداء `calculateValue` ومصفوفة `dependencies`.

#### حفظ العمليات الحسابية المكلفة مؤقتًا {#memoizing-expensive-calculations}

في مشروع سلة التسوق السابق، لديك منطق تحسب فيه السعر الإجمالي للمنتجات المضافة إلى السلة. وقد يكون لديك، وقد لا يكون، مكوّن `Cart` يعمل كدرج، يستطيع المستخدم فتح السلة منه في كل مرة ينقر فيها على الزر `Add to Cart` أو أيقونة السلة في الترويسة.

مثال على مكوّن `Cart`:

```jsx
function Cart({ products }) {
  const totalPrice = products.reduce(
    (total, product) => total + product.price * product.quantity,
    0
  );

  return (
    <div>
      {/* Some other content in the cart */}
      {/* Products to display */}
      <p>
        Total Price: <strong>${totalPrice}</strong>
      </p>
      {/* Some button to checkout */}
    </div>
  );
}
```

في مكوّننا `Cart`، يُحسب السعر الإجمالي للمنتجات مباشرةً داخل المكوّن. وفي كل مرة يُعرض فيها المكوّن أو يُحدَّث، تُجرى العملية الحسابية من الصفر! لا يبدو هذا جيدًا... فماذا لو أضاف المستخدم مئات الآلاف من المنتجات إلى السلة؟ عندها ستكون تجربة المستخدم بطيئة.

تتكرر الدالة `reduce` على كل منتج وتجري الضرب والجمع لكل عنصر في السلة. وتصبح هذه العملية *أكثر فأكثر* استهلاكًا للوقت كلما زاد عدد المنتجات.

والآن تخيّل مستخدمًا يفتح السلة ويغلقها كثيرًا. في كل مرة يُفتح فيها الدرج يُعرض المكوّن `Cart`، فيُنفَّذ كل شيء داخل المكوّن. وينتج عن ذلك إعادة حسابات غير ضرورية للقيمة نفسها حتى لو لم يتغير محتوى السلة.

لنرَ كيف يمكننا استخدام `useMemo` لمعالجة ذلك:

```jsx
import { useMemo } from "react";

function Cart({ products }) {
  const totalPrice = useMemo(() => {
    return products.reduce(
      (total, product) => total + product.price * product.quantity,
      0
    );
  }, [products]);

  return (
    <div>
      {/* Some other content in the cart */}
      {/* Products to display */}
      <p>
        Total Price: <strong>${totalPrice}</strong>
      </p>
      {/* Some button to checkout */}
    </div>
  );
}
```

في المثال أعلاه، يمكننا بسهولة حفظ القيمة المحسوبة مؤقتًا بتغليفها في `useMemo`، إذ إن الصيغة تكاد تكون نفسها في `useEffect` وتعمل تقريبًا بالطريقة نفسها. سيشغّل `useMemo` دالة رد النداء عند التركيب. وفي عمليات إعادة العرض اللاحقة، لن يعيد تشغيلها إلا إذا تغيرت إحدى الاعتماديات، وإلا فسيُرجع القيمة المخزنة من آخر مرة شُغّلت فيها. وفي حالتنا، كلما تغيرت الخاصية `products`.

وبهذه الطريقة، كلما فتح المستخدم السلة وأغلقها عدة مرات، لن يعيد حساب `totalPrice` وسيستخدم القيمة المخزنة ما دامت `products` لم تتغير.

#### فحوصات المساواة المرجعية (Referential equality) {#referential-equality-checks}

في هذا المثال سنستخدم المكوّن `Profiler` في الوحدة `react` لقياس أداء المكوّن. وسنقدّم أيضًا `memo`.

لا تحتاج إلى تشغيل تطبيق React لهذا لأننا وفّرنا لك ذلك. وبعد قليل سنشارك مثالًا تفاعليًا، لكن الآن فكّر في الشيفرة وفيما تظن أنه سيحدث وما قد يحدث وهكذا. وقد يكون هذا أيضًا تمرينًا رائعًا في قراءة الشيفرة وتخيل كيفية عملها.

لاحظ أن هذا مجرد مثال بسيط جدًا. فسوف تصادف كثيرًا من تمرير القيم إلى مكونات أخرى بوصفها خصائص، ومكونات ثقيلة جدًا في العرض.

```jsx
import { useState } from "react";

const ButtonComponent = ({ children, onClick }) => {
  let i = 0;
  let j = 0;
  const ITERATION_COUNT = 10_000;
  while (i < ITERATION_COUNT) {
    while (j < ITERATION_COUNT) {
      j += 1;
    }
    i += 1;
    j = 0;
  }

  return (
    <button type="button" onClick={onClick}>
      {children}
    </button>
  );
};

function Counter() {
  const [count, setCount] = useState(0);

  const handleClick = () => {
    setCount((prevState) => prevState + 1);
  };

  return (
    <div>
      <h1>{count}</h1>
      <ButtonComponent onClick={handleClick}>Click me!</ButtonComponent>
    </div>
  );
}
```

من المرجح أنك سترغب في وجود مكوّن زر منفصل يمكنك فيه التعامل مع التنسيقات وغيرها. لذلك أنشأنا مكوّنًا باسم `ButtonComponent` مثالًا. يأخذ هذا المكوّن الخاصيتين `children` و`onClick`.

يمكننا أن نرى أن معالج النقر معرَّف في المكوّن `Counter`، وقد مررناه إلى الخاصية `onClick` في `ButtonComponent`.

نعلم أن المكوّن يُعاد عرضه كلما تغيرت الحالة أو تغيرت الخصائص. وكل ما بداخله لا تتحكم فيه React يُتلَف ويُعاد تنفيذه: الدوال والمتغيرات وغيرها. ونتيجة لذلك، تُعاد إنشاء الدالة `handleClick` في كل مرة، وتتغير كذلك الخاصية `onClick` في `ButtonComponent`. حسنًا، فكيف يمكن لـ `useMemo` أن يساعد هنا؟

نعلم بالفعل أنه يمكننا حفظ قيمة مؤقتًا باستخدام `useMemo`، أليس كذلك؟ إذن يمكننا ببساطة تخزين مرجع الدالة مؤقتًا واستخدام مصفوفة اعتماديات فارغة حتى لا يتغير.

لننشئ دالة جديدة ونسميها `memoizedHandleClick`:

```jsx
const memoizedHandleClick = useMemo(() => handleClick, []);
```

لسنا بحاجة إلى إنشاء دالة جديدة، لكن هذا فقط لاختبار هاتين الدالتين. ويمكنك أيضًا فعل ما يلي مباشرةً:

```jsx
// Syntax might be weird, but just remember that `useMemo` can take any value, and a function is also just a value `() => setCount((prevState) => prevState + 1)`

const handleClick = useMemo(
  // first arrow function is useMemo's callback
  // second arrow function is our function that will be called later, this one is going to be the cached value and what's going to be stored in `handleClick`
  () => () => setCount((prevState) => prevState + 1),
  []
);
```

رائع، ينبغي أن يساعدنا `useMemo` هنا، أليس كذلك؟ ألا ينبغي ألّا يعيد عرض `ButtonComponent` مرة أخرى؟ كلا، سيظل يُعاد عرضه لأنه كلما تغيرت `state` مكوّن ما، فإنه يعيد عرض أبنائه أيضًا، ويمكن قول ذلك بطريقة أخرى: يعيد المكوّن عرض نفسه إذا أعاد أبوه العرض. هل هناك طريقة لإصلاح ذلك؟ نعم! توفر React في إحدى واجهاتها [الدالة المغلِّفة memo](https://react.dev/reference/react/memo) (بالإنجليزية) التي تتيح لك تخطي إعادة عرض مكوّن حين لا تتغير خصائصه (نعم، حتى لو أعاد الأب العرض). يمكننا استخدام هذه `memo` وتغليف `ButtonComponent` بها.

```jsx
import { useState, memo } from "react";

const ButtonComponent = memo(({ children, onClick }) => {
  let i = 0;
  let j = 0;
  const ITERATION_COUNT = 10_000;
  while (i < ITERATION_COUNT) {
    while (j < ITERATION_COUNT) {
      j += 1;
    }
    i += 1;
    j = 0;
  }

  return (
    <button type="button" onClick={onClick}>
      {children}
    </button>
  );
});
```

يمنع تغليف المكوّن بـ `memo` التحديث الهابط الذي يُشغَّل من أعلى المكوّن. وبذلك لن يُعاد عرض هذا المكوّن إلا عند تغير `props` الخاصة به أو إذا تغيرت `state` الخاصة به.

بعد كل ما سبق، اذهب إلى [مستودع react-examples](https://github.com/TheOdinProject/react-examples) (بالإنجليزية) (اعمل له fork واستنسخه إن لم تفعل بعد)، وانتقل بـ `cd` إلى المجلد `memoization/` وشغّل `npm install` ثم `npm run dev`. خذ بعض الوقت للعب بالشيفرة. جرّب! اختبر الأشياء واكسر ما شئت!

هذه بعض السيناريوهات التي قد تحدث:

1. إذا مررتَ `handleClick` وكان لدى `ButtonComponent` الدالة `memo`، فسيظل يُعاد عرضه. يفشل فحص المساواة المرجعية (الخاصية السابقة *ليست مساوية* للخاصية الحالية).
1. إذا مررتَ `memoizedHandleClick` وكان لدى `ButtonComponent` الدالة `memo`، فلن يُعاد عرضه. ينجح فحص المساواة المرجعية (الخاصية السابقة *مساوية* للخاصية الحالية).

وهذا يعمل مع جميع القيم التي تُمرَّر خاصيةً. وقد تراه يُستخدم كثيرًا مع واجهة السياق (Context API):

```jsx
const value = useMemo(
  () => ({ someState, someFunction }),
  [someState, someFunction]
);

return <Context value={value}>{children}</Context>;
```

### الخطّاف useCallback {#the-usecallback-hook}

يوفر الخطّاف `useCallback` طريقة أخرى لحفظ قيمة مؤقتًا، ليس **أي** قيمة كما في `useMemo`. بل لا يستطيع إلا حفظ دالة. هل رأيتَ المقطع السابق الذي حفظنا فيه مرجع دالة باستخدام `useMemo`؟

```jsx
const handleClick = useMemo(
  () => () => setCount((prevState) => prevState + 1),
  []
);
// or
const memoizedHandleClick = useMemo(() => handleClick, []);
```

مع `useCallback` لا نحتاج إلى فعل ذلك. فهو مصمم خصيصًا للدوال:

```jsx
import { useCallback } from "react";

// Inside a component
// Without useCallback
const handleClick = () => setCount((prevState) => prevState + 1);
// With useCallback
const handleClick = useCallback(
  () => setCount((prevState) => prevState + 1),
  []
);
// or
const memoizedHandleClick = useCallback(handleClick, []);
```

رائع، هناك دالة سهمية واحدة فقط، وهي أسهل في القراءة. ولا شيء إضافي في `useCallback` غير أنه يحفظ الدوال فقط. فالفرق الرئيسي بين `useMemo` و`useCallback` هو نوع القيمة التي يُرجعها فحسب.

فأيهما نستخدم إذن؟ استخدم `useMemo` لـ *أي* أنواع من القيم، واستخدم `useCallback` للدوال تحديدًا. وفي نهاية المطاف يفعلان أمرين متشابهين بفرق ضئيل، فاستخدم ما تفضّله.

### React Compiler {#react-compiler}

لدينا الآن أيضًا React Compiler، وهو أداة وقت البناء حديثة نسبيًا تستطيع تحسين تطبيق React الخاص بنا تلقائيًا. فهي تحلل شيفرتنا وتحفظ المكونات والخطّافات المناسبة مؤقتًا، مركزةً أساسًا على تحسين أداء التحديث (إعادة عرض المكونات الموجودة). وهذا يعني أننا في معظم الحالات *لسنا مضطرين* إلى حفظ المكونات أو الخطّافات يدويًا.

فإذا كان React Compiler يحفظ خطّافاتنا ومكوناتنا تلقائيًا، فهل نحتاج إلى معرفة `React.memo` أو خطّافات مثل `useMemo` و`useCallback`؟ الإجابة المختصرة: نعم. فهم الحفظ المؤقت اليدوي يساعدنا على فهم ما يفعله React Compiler في الخلفية، ناهيك عن أنك ستصادف تقنيات الحفظ اليدوي في قواعد شيفرة موجودة شبه مؤكد. وأخيرًا، قد تكون هناك حالات نحتاج فيها إلى تحكم أكبر فيما يُحفظ وكيف يُحفظ مقارنةً بما سيفعله React Compiler تلقائيًا، مثل التأكد من أن اعتمادية `useEffect` محفوظة مؤقتًا لضمان ألّا تتغير دون داعٍ فتشغّل التأثير.

### الخاتمة {#conclusion}

أوه، كان هذا درسًا طويلًا. المراجع والحفظ المؤقت مفهومان صعبان في الاستيعاب، لكننا واثقون من أنك ستفهمهما بالممارسة. والمراجع خصوصًا مفيدة جدًا في بعض حالات الاستخدام. أما الحفظ المؤقت التلقائي فيمكنه المساعدة في تحسين تطبيقنا دون الحاجة إلى كتابة أي شيفرة إضافية. وقد يكون الحفظ اليدوي ضروريًا أيضًا في حالات معينة، لكن ينبغي ألّا تلجأ إليه إلا عند الحاجة القصوى. وهذه المواضيع تصلح أيضًا أسئلةً رائعة في المقابلات، فتأكد من أنك تعرف الفرق بين `useMemo` و`useCallback`!

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. تقدم مقالة [When to useMemo and useCallback](https://kentcdodds.com/blog/usememo-and-usecallback) (بالإنجليزية) لـ Kent C. Dodds مزيدًا من الأمثلة عن متى تستخدم `useMemo` و`useCallback` ومتى لا داعي لاستخدامهما.
1. لم نتعلم سوى تنفيذ أساسي للخطّاف `useRef`. ولمزيد من الأمثلة عن استخدامه ولماذا ينبغي أن نحذر من استخدام الخطّاف (المزيد في الروابط التي وفّروها في الدليل)، اطّلع على الدليل التفاعلي في توثيق React عن [الخطّاف useRef](https://react.dev/reference/react/useRef) (بالإنجليزية).
1. للتعمق أكثر في كيفية الوصول إلى عقد DOM وتعديلها بأمان، اطّلع على توثيق React عن [Manipulating the DOM with Refs](https://react.dev/learn/manipulating-the-dom-with-refs) (بالإنجليزية).
1. كما تعلمنا، للخطّاف `useRef` استخدامات أخرى غير ما غطيناه أساسًا وهو التلاعب بـ DOM. تعرّف على المزيد عن حالات استخدامه في هذه المقالة الرائعة لـ Dan Abramov [Making setInterval Declarative with React Hooks](https://overreacted.io/making-setinterval-declarative-with-react-hooks/) (بالإنجليزية).
1. اطّلع على [توثيق React Compiler](https://react.dev/learn/react-compiler) (بالإنجليزية) لتتعلم المزيد عنه، ولتعرف كيف تثبّته وتضبطه في مشاريعك.

</div>
