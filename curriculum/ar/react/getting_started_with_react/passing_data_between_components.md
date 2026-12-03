### مقدمة {#introduction}

ينبغي أن تبدأ الآن بإدراك مدى قوة React والمكونات القابلة لإعادة الاستخدام، لكنك قد تتساءل: «كيف أشارك المعلومات بين المكونات؟» أو «هل أستطيع تخصيص سلوك مكوناتي في كل مرة أستخدمها؟». في هذا الدرس سنتعلم عن خصائص React (props، اختصار properties) وكيفية استخدامها لتمرير البيانات بين المكونات.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- تمرير البيانات بين المكونات.
- استخدام البيانات لإنشاء مكونات قابلة لإعادة الاستخدام وقابلة للتخصيص.

### نقل البيانات في React {#data-transfer-in-react}

في React تُنقل البيانات من المكونات الأب إلى المكونات الابن عبر الخصائص (props). ونقل البيانات هذا أحادي الاتجاه، أي أنه يتدفق في اتجاه واحد فقط. وأي تغييرات تُجرى على هذه البيانات لن تؤثر إلا في المكونات الابن التي تستخدمها، وليس في المكونات الأب أو الشقيقة. وهذا القيد على تدفق البيانات يمنحنا تحكمًا أكثر وضوحًا فيها، مما يؤدي إلى أخطاء أقل في تطبيقنا.

### استخدام الخصائص في React {#using-props-in-react}

الآن وقد عرفنا *كيف* تنتقل البيانات بين المكونات، لنستكشف *لماذا* قد تكون هذه ميزة مفيدة في React. تأمل المكوّن `Button` التالي، الذي يُعرض عدة مرات داخل مكوننا `App`.

```jsx
function Button() {
  return (
    <button>Click Me!</button>
  );
}

export default function App() {
  return (
    <div>
      <Button />
      <Button />
      <Button />
    </div>
  );
}
```

حتى الآن كل شيء جيد، أليس كذلك؟ لدينا زر جميل قابل لإعادة الاستخدام ويمكننا استخدامه عدد المرات التي نشاء، لكن هناك مشكلة صغيرة واحدة.

ماذا لو أردنا أن يكون النص داخل زرنا الثاني «Don’t Click Me!»؟ في الوقت الحالي سيتعين علينا إنشاء مكوّن زر ثانٍ بهذا النص المختلف.

```jsx
function Button() {
  return (
    <button>Click Me!</button>
  );
}

function Button2() {
  return (
    <button>Don't Click Me!</button>
  );
}

export default function App() {
  return (
    <div>
      <Button />
      <Button2 />
      <Button />
    </div>
  );
}
```

قد لا يبدو هذا أمرًا كبيرًا الآن، لكن ماذا لو كان لدينا 10 أزرار؟ لكل منها نص وخطوط وألوان وأحجام مختلفة وأي اختلاف آخر يمكنك تخيله. إن إنشاء مكوّن جديد لكل من هذه الاختلافات سيؤدي بسرعة كبيرة إلى *كثير* من تكرار الشيفرة.

لنرَ كيف نستطيع، باستخدام الخصائص، مراعاة أي عدد من الاختلافات بمكوّن زر *واحد*.

```jsx
function Button(props) {
  const buttonStyle = {
    color: props.color,
    fontSize: props.fontSize + 'px'
  };

  return (
    <button style={buttonStyle}>{props.text}</button>
  );
}

export default function App() {
  return (
    <div>
      <Button text="Click Me!" color="blue" fontSize={12} />
      <Button text="Don't Click Me!" color="red" fontSize={12} />
      <Button text="Click Me!" color="blue" fontSize={20} />
    </div>
  );
}
```

هناك عدة أمور تحدث هنا.

- يتلقى المكوّن الدالّي `Button` الآن `props` معاملًا للدالة. ثم يُشار إلى الخصائص الفردية داخل المكوّن عبر `props.propertyName`.
- عند عرض مكونات `Button` داخل `App`، تُعرَّف قيم `prop` على كل مكوّن.
- تُولَّد الأنماط المضمنة (inline styles) ديناميكيًا ثم تُطبَّق على عنصر `button`.

### تفكيك الخصائص (Prop destructuring) {#prop-destructuring}

من الأنماط الشائعة جدًا التي ستصادفها في React [تفكيك (destructuring)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Destructuring) (بالإنجليزية) الخصائص. فاستخراج خصائصك في معاملات المكوّن يتيح شيفرة أكثر إيجازًا وقابلية للقراءة. اطّلع على تفكيك الخصائص عمليًا في المثال أدناه.

```jsx
function Button({ text, color, fontSize }) {
  const buttonStyle = {
    color: color,
    fontSize: fontSize + "px"
  };

  return <button style={buttonStyle}>{text}</button>;
}

export default function App() {
  return (
    <div>
      <Button text="Click Me!" color="blue" fontSize={12} />
      <Button text="Don't Click Me!" color="red" fontSize={12} />
      <Button text="Click Me!" color="blue" fontSize={20} />
    </div>
  );
}
```

### الخصائص الافتراضية {#default-props}

ربما لاحظتَ في الأمثلة أعلاه وجود بعض التكرار عند تعريف الخصائص على مكونات `Button` داخل `App`. ولكي نتوقف عن تكرار أنفسنا بإعادة تعريف هذه القيم المشتركة، ولحماية تطبيقنا من القيم غير المعرّفة، يمكننا تعريف معاملات افتراضية لتعيين قيم افتراضية للخصائص.

```jsx
function Button({ text = "Click Me!", color = "blue", fontSize = 12 }) {
  const buttonStyle = {
    color: color,
    fontSize: fontSize + "px"
  };

  return <button style={buttonStyle}>{text}</button>;
}

export default function App() {
  return (
    <div>
      <Button />
      <Button text="Don't Click Me!" color="red" />
      <Button fontSize={20} />
    </div>
  );
}
```

كما ترى، لم نعد بحاجة إلى تزويد `Button` بقيم الخصائص عند العرض داخل `App` إلا إذا اختلفت عن القيم الافتراضية المعرّفة في معاملات الدالة.

وقد تصادف أيضًا استخدام `defaultProps` في بعض قواعد الشيفرة. وكان هذا يُستخدم تقليديًا لتعيين قيم افتراضية للخصائص، خصوصًا في مكونات الأصناف (class components). وإليك شكله:

```jsx
function Button({ text, color, fontSize }) {
  const buttonStyle = {
    color: color,
    fontSize: fontSize + "px"
  };

  return <button style={buttonStyle}>{text}</button>;
}

Button.defaultProps = {
  text: "Click Me!",
  color: "blue",
  fontSize: 12
};

export default function App() {
  return (
    <div>
      <Button />
      <Button text="Don't Click Me!" color="red" />
      <Button fontSize={20} />
    </div>
  );
}
```

ورغم أن React لم تعد تقبل هذا النهج الأخير مع مكونات الدوال، فإن فهم `defaultProps` ما زال مفيدًا، خصوصًا عند العمل مع مكونات الأصناف أو قواعد الشيفرة الأقدم.

### الدوال بوصفها خصائص {#functions-as-props}

إضافةً إلى تمرير المتغيرات إلى المكونات الابن بوصفها خصائص، يمكنك أيضًا تمرير الدوال. تأمل المثال التالي.

```jsx
function Button({ text = "Click Me!", color = "blue", fontSize = 12, handleClick }) {
  const buttonStyle = {
    color: color,
    fontSize: fontSize + "px"
  };

  return (
    <button onClick={handleClick} style={buttonStyle}>
      {text}
    </button>
  );
}

export default function App() {
  const handleButtonClick = () => {
    window.location.href = "https://www.google.com";
  };

  return (
    <div>
      <Button handleClick={handleButtonClick} />
    </div>
  );
}
```

- تُعرَّف الدالة `handleButtonClick` في المكوّن الأب.
- يُمرَّر مرجع لهذه الدالة قيمةً للخاصية `handleClick` على المكوّن `Button`.
- تُستلم الدالة في `Button` وتُستدعى عند حدث النقر.

هناك بعض الأمور التي ينبغي ملاحظتها هنا.

- نحن نمرر فقط مرجعًا إلى `handleButtonClick`، أي أننا لا نضع أقواسًا عند تمرير الدالة إلى `Button`. فلو فعلنا شيئًا مثل `handleClick={handleButtonClick()}` لاستُدعيت الدالة أثناء عرض الزر.

- كل `Button` يستدعي هذه الدالة سينتقل إلى الصفحة نفسها. ويمكننا إعادة هيكلة الدالة وتوفير وسيط داخل `Button` لتخصيص هذه الوظيفة.

```jsx
function Button({ text = "Click Me!", color = "blue", fontSize = 12, handleClick }) {
  const buttonStyle = {
    color: color,
    fontSize: fontSize + "px"
  };

  return (
    <button onClick={handleClick} style={buttonStyle}>
      {text}
    </button>
  );
}

export default function App() {
  const handleButtonClick = (url) => {
    window.location.href = url;
  };

  return (
    <div>
      <Button handleClick={() => handleButtonClick('https://www.theodinproject.com')} />
    </div>
  );
}
```

عند توفير وسيط للدالة، لا يمكننا ببساطة كتابة `onClick={handleClick('https://www.theodinproject.com')}`، بل يجب أن نربط مرجعًا لدالة مجهولة تستدعي بدورها الدالة بالوسيط. وكما في المثال السابق، هذا لمنع استدعاء الدالة أثناء العرض.

<div class="lesson-note" markdown="1" >

#### تنفيذ بديل بالدوال المُكَرْيَة (curried functions) {#alternative-implementation-with-curried-functions}

هناك أيضًا طرق أخرى لتنفيذ هذا السلوك. تلميح: [الدوال المُكَرْيَة!](https://javascript.info/currying-partials) (بالإنجليزية)

</div>

نأمل أن تفهم الآن من أمثلة هذا الدرس مدى فائدة الخصائص الكبيرة في كتابة مكونات React قابلة لإعادة الاستخدام والتخصيص. ومع ذلك، ما زلنا نخدش سطح ما تستطيع React تقديمه لنا فقط. تابع إلى القسم التالي لتتعلم المزيد!

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اقرأ توثيق React عن [تمرير الخصائص إلى مكوّن](https://react.dev/learn/passing-props-to-a-component) (بالإنجليزية). احرص على تعديل أمثلة الشيفرة وتجربة قيم مختلفة للخصائص.

</div>
