### مقدمة {#introduction}

سيبني هذا الدرس على الدرس السابق عن الحالة (state) ويقدّم مفاهيم وتقنيات إضافية لإدارتها. لنبدأ.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- كيفية هيكلة الحالة.
- كيف تتحدّث الحالة.
- التعرف على المكونات المتحكَّم بها (controlled components).

### كيفية هيكلة الحالة {#how-to-structure-state}

إدارة الحالة وهيكلتها بفعالية هي بلا شك من أهم أجزاء بناء تطبيقك. فإذا لم تُنجَز بشكل صحيح فقد تصبح مصدرًا للأخطاء والصداع.

تمر عناصر المهمة على الموضوع بتفصيل، لكن كقاعدة عامة: لا تضع في الحالة قيمًا يمكن حسابها باستخدام قيم أو حالة أو خصائص موجودة.

#### لا ينبغي تعديل الحالة مباشرةً (mutation) {#state-should-not-be-mutated}

تعديل الحالة مباشرةً منطقة محظورة في React لأنه يؤدي إلى نتائج لا يمكن التنبؤ بها. فالأنواع الأولية غير قابلة للتعديل أصلًا، لكن إذا كنتَ تستخدم قيمًا من نوع مرجعي، أي المصفوفات والكائنات، فلا تعدّلها مباشرةً أبدًا. ووفقًا لتوثيق React، ينبغي أن نعامل الحالة كما لو كانت *غير قابلة للتغيير* (immutable). ولتغيير الحالة ينبغي دائمًا استخدام الدالة `setState`، وهي في حالة المثال أدناه الدالة `setPerson`.

```jsx
function Person() {
  const [person, setPerson] = useState({ name: "John", age: 100 });

  // BAD - Don't do this!
  const handleIncreaseAge = () => {
    // mutating the current state object
    person.age = person.age + 1;
    setPerson(person);
  };

  // GOOD - Do this!
  const handleIncreaseAge = () => {
    // copy the existing person object into a new object
    // while updating the age property
    const newPerson = { ...person, age: person.age + 1 };
    setPerson(newPerson);
  };

  return (
    <>
      <h1>{person.name}</h1>
      <h2>{person.age}</h2>
      <button onClick={handleIncreaseAge}>Increase age</button>
    </>
  );
}
```

<div class="lesson-note lesson-note--tip" markdown="1">

#### الكائنات والمصفوفات في الحالة {#objects-and-arrays-in-state}

في المثال أعلاه، لاحظ كيف *ننشئ* كائنًا جديدًا ثم ننسخ قيم الحالة الحالية إلى الكائن الجديد مع تزويده بقيمة جديدة لـ `age`.
وذلك لأننا إن لم نزوّد `setState` بكائن جديد فلا يوجد ضمان لإعادة عرض الصفحة. لذلك ينبغي دائمًا أن نزوّد `setState` بكائن جديد لتشغيل إعادة العرض. وتستخدم `setState` الدالة [Object.is()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/is) (بالإنجليزية) لتحديد ما إذا كانت الحالة السابقة هي نفسها.

أما بالنسبة للكائنات والمصفوفات المتداخلة، فقد تصبح الحالة معقدة بسرعة لأنك ستضطر إلى نسخ العناصر المتداخلة أيضًا. فكن حذرًا عند استخدامها.

</div>

### كيف تتحدّث الحالة {#how-state-updates}

تحديثات الحالة غير متزامنة (asynchronous). ويعني ذلك أنه كلما استدعيتَ الدالة `setState`، ستطبّق React التحديث في عرض المكوّن **التالي**. وقد يستغرق استيعاب هذا المفهوم بعض الوقت. ومع كثير من الممارسة ستتقنه في وقت قصير.

تذكّر أن متغيرات الحالة ليست تفاعلية (reactive)، بل المكوّن هو التفاعلي. ويمكن فهم ذلك من حقيقة أن استدعاء `setState` يعيد عرض المكوّن بأكمله بدلًا من تغيير متغير الحالة فورًا فحسب.

```jsx
function Person() {
  const [person, setPerson] = useState({ name: "John", age: 100 });

  const handleIncreaseAge = () => {
    console.log("in handleIncreaseAge (before setPerson call): ", person);
    setPerson({ ...person, age: person.age + 1 });
    // we've called setPerson, surely person has updated?
    console.log("in handleIncreaseAge (after setPerson call): ", person);
  };

  // this console.log runs every time the component renders
  // what do you think this will print?
  console.log("during render: ", person);

  return (
    <>
      <h1>{person.name}</h1>
      <h2>{person.age}</h2>
      <button onClick={handleIncreaseAge}>Increase age</button>
    </>
  );
}
```

هذه هي السجلات:

![وحدة تحكم المتصفح لمقطع الشيفرة أعلاه](https://cdn.statically.io/gh/TheOdinProject/curriculum/103edd69831b1f0e946258009fe36a462c70c163/react/states_and_effects/more_on_state/imgs/00.png)

آه، ما الذي يحدث؟ لنفصّل الأمر (تجاهل تكرار `console.log` في حالة العرض، فهذا مغطى في الدروس القادمة).

1. يُعرض المكوّن للمرة الأولى. يُهيَّأ متغير الحالة `person` إلى `{ name: 'John', age: 100 }`. ويطبع `console.log` الخاص بـ "during render" متغير الحالة.
1. يُنقر على الزر فيُستدعى `handleIncreaseAge`. والمثير للاهتمام أن `console.log` قبل استدعاء `setPerson` وبعده يطبع القيمة نفسها.
1. يُعاد عرض المكوّن. يُحدَّث متغير الحالة `person` إلى `{ name: 'John', age: 101 }`.

تبقى الحالة `person` كما هي طوال عرض المكوّن الحالي. وهذا ما تشير إليه عبارة «الحالة بوصفها لقطة (snapshot)». فاستدعاء `setState` يشغّل إعادة عرض المكوّن، وتُحدَّث الحالة `person` إلى القيمة الجديدة.

<div class="lesson-note lesson-note--warning" markdown="1">

#### الحلقة اللانهائية غير المتوقعة {#the-unexpected-infinite-loop}

سيتسبب ما يلي في حلقة لا نهائية، لكن React تستطيع، في ظروف معينة، اكتشاف إعادات العرض اللانهائية وإلقاء خطأ. هل تستطيع تخمين لماذا ستُلقي React خطأً هنا يحذّرك من كثرة إعادات العرض؟ مرّ على [خادم TOP على Discord](https://discord.gg/fbFCkYabZB) (بالإنجليزية)، وأخبرنا لماذا، واكسب نقطة إضافية!

```jsx
function Component() {
  const [count, setCount] = useState(0);

  setCount(count + 1);

  return <h1>{count}</h1>;
}
```

</div>

#### دوال تحديث الحالة (State updater functions) {#state-updater-functions}

سؤال مخادع. لنلقِ نظرة على تنفيذ آخر لـ `handleIncreaseAge`؛ ماذا تظن أنه يفعل؟

```jsx
const handleIncreaseAge = () => {
  setPerson({ ...person, age: person.age + 1 });
  setPerson({ ...person, age: person.age + 1 });
};
```

بالتأكيد سيزيد العمر بمقدار 2؟ كلا. فالشيفرة أعلاه تقول لـ React:

> مهلًا، استبدل `person` في العرض الحالي بنسخة يزيد عمرها بمقدار 1. ثم استبدل `person` في العرض الحالي بنسخة يزيد عمرها بمقدار 1.

لاحظ كلمة «استبدل». فعندما تمرر القيمة إلى الدالة `setState`، ستستبدل React الحالة الحالية بالقيمة التي مررتَها. وقد تتساءل: ماذا لو أردتُ تحديث الحالة عدة مرات باستخدام أحدث حالة؟ هنا تأتي دالة تحديث الحالة.

```jsx
const handleIncreaseAge = () => {
  setPerson((prevPerson) => ({ ...prevPerson, age: prevPerson.age + 1 }));
  setPerson((prevPerson) => ({ ...prevPerson, age: prevPerson.age + 1 }));
};
```

عندما تُمرَّر دالة رد نداء إلى الدالة `setState`، فإن ذلك يضمن تمرير أحدث حالة وسيطًا إلى دالة رد النداء.

استخدام دالة التحديث ليس ضروريًا دائمًا. وإذا أردتَ تغيير الحالة باستخدام حالتك السابقة وكنتَ تفضل الاتساق على الإسهاب، فقد تفكر في استخدام دالة تحديث.

<div class="lesson-note" markdown=1>

#### تجمّع React تحديثات الحالة دفعةً واحدة (batching) {#react-batches-state-updates}

هناك استدعاءان لـ `setPerson` في المثال أعلاه، ومما تعلمناه حتى الآن، فإن استدعاء `setState` يشغّل إعادة عرض المكوّن. إذن ينبغي أن يُعاد عرض المكوّن مرتين، أليس كذلك؟ ستقول نعم، لكن React ذكية. فحيثما أمكن، تجمّع React تحديثات الحالة دفعةً واحدة. وهنا لا يُعاد عرض المكوّن إلا مرة واحدة. ونشجعك على استخدام `console.log` للتحقق من ذلك.

</div>

### المكونات المتحكَّم بها (Controlled components) {#controlled-components}

هناك عناصر HTML أصلية تحتفظ بحالتها الداخلية الخاصة. والعنصر `input` مثال رائع. فأنت تكتب في `input` فيحدّث قيمته بنفسه عند كل ضغطة مفتاح. وفي كثير من حالات الاستخدام ستريد *التحكم* في قيمة العنصر `input`، أي تعيين قيمته بنفسك. وهنا تأتي المكونات المتحكَّم بها.

```jsx
function CustomInput() {
  const [value, setValue] = useState("");

  return (
    <input
      type="text"
      value={value}
      onChange={(event) => setValue(event.target.value)}
    />
  );
}
```

بدلًا من ترك `input` يحتفظ بحالته الخاصة، نعرّف حالتنا الخاصة باستخدام الخطّاف `useState`. ثم نعيّن الخاصية `value` للعنصر `input` إلى متغير الحالة ونحدّث متغير الحالة عند كل حدث `onChange`. والآن، في كل مرة يكتب المستخدم شيئًا في حقل الإدخال، ستضمن React أن لديك أحدث تعليق أو مراجعة أو منشور (أيًّا كان ما كان المستخدم يكتبه) في `value`.

هذا النمط مفيد للغاية في أي موضع تحتاج فيه إلى تحكم أكبر في مدخلات المستخدم، مثل التحقق الفوري من الصحة أو أي شيء آخر قد يتطلب الوصول إلى أحدث قيمة للحالة من هذه الحقول. وعلى النقيض، نعم، يمكن ترك العنصر `input` غير متحكَّم به والوصول إلى قيمته بطريقة أخرى. لا تقلق بشأن ذلك الآن، فسيُغطى لاحقًا في المنهج. أما الآن، فتحكّم في مكوناتك!

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اقرأ المقالات التالية من توثيق React:

   - [State as a Snapshot](https://react.dev/learn/state-as-a-snapshot) (بالإنجليزية)
   - [Choosing the State Structure](https://react.dev/learn/choosing-the-state-structure) (بالإنجليزية)
   - [Sharing State Between Components](https://react.dev/learn/sharing-state-between-components) (بالإنجليزية)

1. حدّث المكوّن `Person` الذي نستخدمه أعلاه.
   - أضف حقلي إدخال منفصلين للاسم الأول واسم العائلة. وينبغي أن يتمكن أي منهما من تحديث الاسم الكامل في العنصر `h1` عند كل ضغطة مفتاح.
   - هناك طرق كثيرة يمكنك بها فعل ذلك. ضع في ذهنك ما تعلمتَه في هذا الدرس أثناء كتابة الشيفرة.

</div>
