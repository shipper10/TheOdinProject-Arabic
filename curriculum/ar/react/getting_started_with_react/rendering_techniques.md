### مقدمة {#introduction}

بعد أن تعلمنا عن المكونات والخصائص (props) وJSX، سيغطي هذا الدرس كيف نعرض عناصر متعددة وكيف نعرض واجهة المستخدم بشروط في JSX.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- عرض قائمة من المكونات في JSX.
- العرض المشروط لواجهة المستخدم.

### عرض قائمة من العناصر في JSX {#rendering-a-list-of-elements-in-jsx}

لنفترض أننا نريد إنشاء مكوّن يسرد عدة حيوانات:

```jsx
function App() {
  return (
    <div>
      <h1>Animals: </h1>
      <ul>
        <li>Lion</li>
        <li>Cow</li>
        <li>Snake</li>
        <li>Lizard</li>
      </ul>
    </div>
  );
}
```

هذا مقبول تمامًا، لكن ماذا لو أردنا عرض أكثر من أربعة فقط؟ قد يكون ذلك مملًا وطويلًا، وفي معظم الأحيان سنتعامل مع بنية بيانات (مثل مصفوفة) بدلًا من كتابة كل حيوان بشكل ثابت. لقد تعلمتَ سابقًا أنه يمكننا تضمين التعبيرات داخل JSX بالأقواس المعقوفة. فلنفعل ذلك تمامًا:

```jsx
function App() {
  const animals = ["Lion", "Cow", "Snake", "Lizard"];

  return (
    <div>
      <h1>Animals: </h1>
      <ul>
        {animals.map((animal) => {
          return <li key={animal}>{animal}</li>;
        })}
      </ul>
    </div>
  );
}
```

نعرّف مصفوفة تسمى `animals`. والآن داخل JSX نستخدم `map` لإرجاع مصفوفة جديدة من عناصر `li`، مضيفين `animal` نصًا لها. ينبغي أن يُعرض الآن بالطريقة نفسها التي عُرضت بها الشيفرة السابقة. وذلك لأن JSX قادر على عرض المصفوفات تلقائيًا. والشيفرة التالية مطابقة:

```jsx
function App() {
  const animals = ["Lion", "Cow", "Snake", "Lizard"];
  const animalsList = animals.map((animal) => <li key={animal}>{animal}</li>)

  return (
    <div>
      <h1>Animals: </h1>
      <ul>
        {animalsList}
      </ul>
    </div>
  );
}
```

قد تتساءل عن ماهية الخاصية `key` في عنصرنا `<li>`. فعندما نعرض قوائم المكونات ديناميكيًا يجب أن نعطي المكوّن الأعلى مستوى مفتاحًا (key)، ويمكنك أن تعدّه الآن معرّفًا للمكوّن. وفي هذا الدرس لا تحتاج إلى معرفة لماذا نحتاج إلى هذا المفتاح ولا كيف يعمل، فسنستكشف المفاتيح في الدرس القادم.

### عرض قائمة من المكونات في JSX {#rendering-a-list-of-components-in-jsx}

```jsx
function ListItem(props) {
  return <li>{props.animal}</li>
}

function List(props) {
  return (
    <ul>
      {props.animals.map((animal) => {
        return <ListItem key={animal} animal={animal} />;
      })}
    </ul>
  );
}

function App() {
  const animals = ["Lion", "Cow", "Snake", "Lizard"];

  return (
    <div>
      <h1>Animals: </h1>
      <List animals={animals} />
    </div>
  );
}
```

لقد نقلنا عنصر `<ul>` إلى مكوّن مختلف يسمى `List`. وما زال يُرجع عنصر `<ul>`، لكن يمكننا فعل الكثير به بصفته مكوّنًا قائمًا بذاته. يقبل `List` مصفوفة الحيوانات خاصيةً، ويمرر كل حيوان على حدة خاصيةً إلى مكوّن `ListItem`.

ولسنا مقيدين بالطبع بـ `<li>` فقط. فحين نقول «قائمة» فإننا نعني ذلك بمعناه العام جدًا. يمكنك عرض عدة عناصر `<option>` ديناميكيًا داخل `<select>`، أو عدة `<div>` بوصفها جزءًا من شبكة.

<div class="lesson-note lesson-note--tip" markdown="1">

#### «Missing in props validation» {#missing-in-props-validation}

قد تلاحظ خطوطًا متعرجة تحت خصائصك، مثلًا تحت `animal` داخل المكوّن `<ListItem />` أعلاه.

وعند تمرير المؤشر فوقها سيُخبرك أنها `missing in props validation`. ويمكن تجاهل هذا بأمان في الوقت الحالي، فهو مجرد تحذير من قاعدة ESLint افتراضية بشأن أنواع الخصائص، وهو أمر سيُغطى لاحقًا في المنهج.

وقد ترغب في إيقاف هذه القاعدة بإضافة ما يلي إلى ملف `eslint.config.js` الخاص بك:

```javascript
  rules: {
    // Your other rules
    "react/prop-types": "off"
  }
```

</div>

### العرض المشروط لواجهة المستخدم {#conditionally-rendering-ui}

لنتخذ بعض القرارات داخل مكوننا. ماذا لو أردنا عرض الحيوان الذي يبدأ بالحرف L فقط؟ لاتخاذ هذه القرارات سنستخدم نوعًا من التعبيرات الشرطية. لنواصل استخدام الشيفرة أعلاه، لكن للاختصار سنزيل المكوّن `<ListItem />`.

#### استخدام المعامل الثلاثي {#using-the-ternary-operator}

إحدى طرق عرض عنصر بشرط هي استخدام المعامل الثلاثي (ternary operator)، مع قيمة منطقية لتحديد ما يُعرض:

```jsx
function List(props) {
  return (
    <ul>
      {props.animals.map((animal) => {
        return animal.startsWith("L") ? <li key={animal}>{animal}</li> : null;
      })}
    </ul>
  );
}

function App() {
  const animals = ["Lion", "Cow", "Snake", "Lizard"];

  return (
    <div>
      <h1>Animals: </h1>
      <List animals={animals} />
    </div>
  );
}
```

نستخدم [دالة النصوص `startsWith`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/startsWith) (بالإنجليزية) لفحص ما إذا كان `animal` يبدأ بالحرف L. وتُرجع هذه الدالة إما true أو false.

إذا بدأ الحيوان بالحرف L فإننا نُرجع عنصر `<li>` الذي يعرض ذلك الحيوان. وإلا فإننا نُرجع `null` للإشارة إلى أنه لن يُعرض أي عنصر.

#### استخدام المعامل && {#using-the-operator}

طريقة سريعة أخرى لعرض عنصر بشرط هي استخدام المعامل `&&`.

```jsx
function List(props) {
  return (
    <ul>
      {props.animals.map((animal) => {
        return animal.startsWith("L") && <li key={animal}>{animal}</li>;
      })}
    </ul>
  );
}

function App() {
  const animals = ["Lion", "Cow", "Snake", "Lizard"];

  return (
    <div>
      <h1>Animals: </h1>
      <List animals={animals} />
    </div>
  );
}
```

سنستفيد من القيمة المُرجَعة من `startsWith` مع المعامل `&&`. فإذا كانت نتيجة الدالة `startsWith` هي `true`، فإنه يُرجع المعامل الثاني وهو عنصر `<li>` ويعرضه. وإلا، إذا كان الشرط `false`، فإن `false` هي التي تُرجَع وسيعرض JSX لا شيء في مكانها.

<div class="lesson-note lesson-note--warning" markdown="1" >

#### الأرقام مع AND المنطقي (&&): مزلق شائع {#numbers-with-logical-and-a-common-pitfall}

عند استخدام `&&` للعرض المشروط، لا تضع أرقامًا على الجانب الأيسر. يقدم توثيق React عن [العرض المشروط](https://react.dev/learn/conditional-rendering#logical-and-operator-) (بالإنجليزية) مزيدًا من التفاصيل عن ذلك في المربع `Pitfall` في القسم الخاص بـ `&&`.

</div>

#### طرق أخرى للعرض المشروط {#other-ways-to-render-conditionally}

يمكننا أيضًا استخدام `if` و`if/else` و`switch` لعرض شيء ما بشرط.

وهذه المرة سيكون لدينا شرطان:

1. التحقق من أن الخاصية `animals` موجودة
1. التحقق من أن طول `animals` أكبر من 0

سنتعامل مع القوائم كثيرًا في المستقبل، ونحتاج أيضًا إلى مراعاة ما يجب عرضه إذا كانت القائمة فارغة أو غير موجودة أصلًا. فأنت بالتأكيد لا تريد رؤية صفحة فارغة، أليس كذلك؟ لنحاول تنفيذ ذلك:

```jsx
function List(props) {
  if (!props.animals) {
    return <div>Loading...</div>;
  }

  if (props.animals.length === 0) {
    return <div>There are no animals in the list!</div>;
  }

  return (
    <ul>
      {props.animals.map((animal) => {
        return <li key={animal}>{animal}</li>;
      })}
    </ul>
  );
}

function App() {
  const animals = [];

  return (
    <div>
      <h1>Animals: </h1>
      <List animals={animals} />
    </div>
  );
}
```

في مكوننا `<List />` لدينا عبارتا `if` تعملان كحارس يُرجع عنصرًا فورًا بناءً على الشرط.

إحداهما تتحقق من وجود الخاصية `animals`، والأخرى تتحقق من أن طول القائمة أكبر من 0. وفي هذه الحالة قائمتنا فارغة، لذا تُنفَّذ عبارة if الثانية التي تُرجع فورًا عنصر `<div>` الذي يحتوي النص "There are no animals in the list".

إذا أزلنا الخاصية `animals`:

```jsx
function App() {
  const animals = [];

  return (
    <div>
      <h1>Animals: </h1>
      <List />
    </div>
  );
}
```

فستُنفَّذ الآن عبارة `if` الأولى وتُرجع `<div>` يحتوي النص "Loading..." وكثيرًا ما يحدث هذا عند الجلب من واجهة برمجية (API)، فبما أن استرجاع البيانات فعليًا قد يستغرق بعض الوقت، فمن الممارسات الجيدة عرض مؤشر على ذلك.

وإذا لم ينجح أي من تلك الفحوصات، فهذا يعني أن لدينا البيانات التي نحتاجها لعرض القائمة بنجاح. جرّب ذلك بإضافة عناصر إلى القائمة `animals` وإعادة إضافة الخاصية.

ويمكنك بالطبع تحقيق ذلك أيضًا باستخدام المعامل الثلاثي والمعامل `&&` فقط.

```jsx
function List(props) {
  return (
    <>
      {!props.animals ? (
        <div>Loading...</div>
      ) : props.animals.length > 0 ? (
        <ul>
          {props.animals.map((animal) => {
            return <li key={animal}>{animal}</li>;
          })}
        </ul>
      ) : (
        <div>There are no animals in the list!</div>
      )}
    </>
  );
}

// or
function List(props) {
  return (
    <>
      {!props.animals && <div>Loading...</div>}
      {props.animals && props.animals.length > 0 && (
        <ul>
          {props.animals.map((animal) => {
            return <li key={animal}>{animal}</li>;
          })}
        </ul>
      )}
      {props.animals && props.animals.length === 0 && <div>There are no animals in the list!</div>}
    </>
  );
}

function App() {
  const animals = [];

  return (
    <div>
      <h1>Animals: </h1>
      <List animals={animals} />
    </div>
  );
} 
```

قد تكون المعاملات الثلاثية المتداخلة وتعدد المعاملات `&&` مرهبة للنظر، لذا احرص على تجربة الأمور!

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. يحتوي توثيق React على دليل ممتاز عن [العرض المشروط](https://react.dev/learn/conditional-rendering) (بالإنجليزية). عزّز فهمك بقراءته وحل جميع أمثلته!
1. ومن التوثيق نفسه، استكشف المزيد مما يمكنك فعله بالقوائم عبر العمل على [مقالة عرض القوائم](https://react.dev/learn/rendering-lists) (بالإنجليزية). لا داعي للقلق بشأن الجزء الأخير عن المفاتيح، فسنتعلمها في الدرس القادم.

</div>
