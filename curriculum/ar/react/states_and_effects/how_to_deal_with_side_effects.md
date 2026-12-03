### مقدمة {#introduction}

تحتاج بعض المكونات في React إلى التفاعل مع أشياء خارج نفسها. وقد تكون هذه الأشياء أي شيء، من جلب بيانات من خادم إلى إيجاد/تغيير موضع المكوّن في صفحة الويب أو حتى إرسال بعض البيانات إلى خادم عند الحاجة. ويسمى هذا التفاعل مع *العالم الخارجي* أثرًا جانبيًا (side-effect).

ورغم أننا على دراية بالفعل بكتابة شيفرة العرض وإضافة معالجات الأحداث، فإن ذلك لا يكفي لكل الاستخدامات، كما حين تريد الاتصال بخادمك وجلب رسائل لعرضها على مستخدم. تتيح لك التأثيرات (Effects) تشغيل بعض الشيفرة لمزامنة مكوّنك عند الحاجة، عند العرض أو عند تغير قيمة تفاعلية/حالة، بدلًا من حدث معين.

وعلى غرار الخطّاف `useState`، تقدم لنا React الخطّاف `useEffect` المفيد لاستخدام التأثيرات في مكوناتنا.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- فهم ما هي التأثيرات في React.
- تعلّم كيفية استخدام التأثيرات في تطبيقات React.
- استكشاف الأجزاء المختلفة من الخطّاف useEffect.
- تحديد متى تستخدم تأثيرًا في React.

### التأثير ينقذ الموقف {#using-effect-saves-the-day}

#### الخطّاف useEffect {#the-useeffect-hook}

لنأخذ مكوّنًا للدراسة. نريد إنشاء مكوّن `Clock` يعرض كم ثانية مضت منذ حمّل المستخدم صفحة الويب. ولتحديثه كل ثانية، يمكننا استخدام الدالة `setInterval` الأنيقة لإضافة واحد إلى متغير الحالة `counter` كل ثانية. لنجرّب وضعها في جسم مكوننا.

```jsx
import { useState } from "react";

export default function Clock() {
  const [counter, setCounter] = useState(0);

  setInterval(() => {
    setCounter(count => count + 1)
  }, 1000);

  return (
    <p>{counter} seconds have passed.</p>
  );
}
```

يا للأسف، نرى عدّادنا يجنّ جنونه. يحدث هذا لأن الدالة `setInterval` تُستدعى لا مرة واحدة، بل عند كل عرض للحالة.

حين يُعرض مكوننا لأول مرة يستدعي `setInterval` الأولية. وهذا الفاصل الزمني يحدّث الحالة كل ثانية، فيتسبب في إعادة عرض المكوّن. لكن كل إعادة عرض تستدعي `setInterval` من جديد، مما يؤدي إلى تحديثات حالة أكثر تكرارًا، ينشئ كل منها فواصل زمنية جديدة، وسرعان ما يخرج كل شيء عن السيطرة.

وهنا يهبّ الخطّاف `useEffect` لإنقاذنا. يمكننا تغليف هذا الحساب داخل الخطّاف `useEffect` لنقله خارج حساب العرض. وهو يقبل دالة رد نداء تحتوي جميع العمليات الحسابية.

```jsx
import { useEffect, useState } from "react";

export default function Clock() {
  const [counter, setCounter] = useState(0);

  useEffect(() => {
    setInterval(() => {
      setCounter(count => count + 1)
    }, 1000);
  })

  return (
    <p>{counter} seconds have passed.</p>
  );
}
```

لكنه ما زال ينمو بسرعة كبيرة! وهنا يأتي دور وسيط آخر لـ `useEffect`: مصفوفة الاعتماديات (dependency array).

#### مصفوفة الاعتماديات {#the-dependency-array}

افتراضيًا، يعمل الخطّاف `useEffect` عند كل عرض. وبما أن تعيين الحالة يهدم المكوّن، فما زلنا نحصل على استدعاءات متعددة للمعيِّن (setter) عند كل عرض، وهذا لا يفيدنا.

لحسن الحظ، يقبل الوسيط الثاني مصفوفة اعتماديات تتيح للخطّاف إعادة التشغيل **فقط عند تغير تلك الاعتماديات**. فإذا كان لديك متغير حالة وتريد أن يحدث أثر جانبي ما كلما تغيرت الحالة، فيمكنك استخدام هذا الخطّاف وذكر متغير الحالة في مصفوفة الاعتماديات.

نمرر مصفوفة فارغة في هذا المثال لأننا لا نريد أن يعمل الخطّاف `useEffect` في أي وقت غير العرض الأولي للمكوّن.

```jsx
import { useEffect, useState } from "react";

export default function Clock() {
  const [counter, setCounter] = useState(0);

  useEffect(() => {
    setInterval(() => {
      setCounter(count => count + 1)
    }, 1000);
  }, [])

  return (
    <p>{counter} seconds have passed.</p>
  );
}
```

<div class="lesson-note" markdown="1">

#### إدارة اعتماديات useEffect {#managing-useeffect-dependencies}

عادةً لا تحتاج إلى إضافة الاعتماديات إلى الخطّاف `useEffect` يدويًا. فينبغي أن يُعلمك المدقق (linter) بالاعتماديات التي يتوقعها. وعادةً تكون أفضل فكرة هي ترك المدقق يُظهر الأخطاء وإصلاحها بدلًا من إسكاتها. وبوجه عام، تلخّص الكتلة التالية هذه النقطة جيدًا.

```jsx
useEffect(() => {
  // This runs after every render
});

useEffect(() => {
  // This runs only on mount (when the component appears)
}, []);

useEffect(() => {
  // This runs on mount *and also* if either a or b have changed since the last render
}, [a, b]);
```

</div>

#### دالة التنظيف (clean-up function) {#the-clean-up-function}

آه، لم يعد يجنّ جنونه! لكن ما زالت لدينا مشكلة تحديث العدّاد مرتين كل ثانية. ويمكن فهم ذلك على أنه [سلوك ناتج عن React StrictMode](https://react.dev/reference/react/StrictMode#strictmode) (بالإنجليزية). والمفترض أنه يساعدنا على اكتشاف الأخطاء، فما هو الخطأ هنا؟

مع `StrictMode`، يُركَّب المكوّن `App` ثم يُفكَّك ثم يُركَّب مرة أخرى. وهذا السلوك الخاص بـ `StrictMode` موجود في بيئة التطوير فقط. لاحظ أنه في كل مرة يعمل فيها الخطّاف `useEffect` يُستخدم `setInterval` جديد. وعندما يُفكَّك المكوّن في المرة الأولى لا يتوقف `setInterval`، بل يستمر في الزيادة. ويمكن منع هذا السلوك غير الضروري بمسح الفاصل الزمني عند تفكيك المكوّن، وهنا يأتي الجزء الثالث من خطّافنا `useEffect`: دالة التنظيف (cleanup function).

يمكنك إرجاع دالة من دالة رد النداء في الخطّاف `useEffect`، وستُنفَّذ في كل مرة قبل تشغيل التأثير التالي، ومرة أخيرة عند تفكيك المكوّن. وفي هذه الحالة، لننظّف الفاصل الزمني بدالة تنظيف.

```jsx
import { useEffect, useState } from "react";

export default function Clock() {
  const [counter, setCounter] = useState(0);

  useEffect(() => {
    const key = setInterval(() => {
      setCounter(count => count + 1)
    }, 1000);

    return () => {
      clearInterval(key);
    };
  }, [])

  return (
    <p>{counter} seconds have passed.</p>
  );
}
```

أخيرًا! إنه يعمل! وبينما يواصل العدّاد دقاته بمرح، لنلخّص ما نعرفه عن الخطّاف `useEffect`.

```jsx
useEffect(
  () => {
    // execute side effect
    return () => {
      // cleanup function on unmounting or re-running effect
    }
  },
  // optional dependency array
  [/* 0 or more entries */]
)
```

### لكن هل نحتاج إلى التأثير؟ {#but-do-we-need-the-effect}

`useEffect` آلية خارج المفاهيم التي تطبقها React عادةً، وتتيح لك مزامنة مكوّنك مع أنظمة خارجية متنوعة مثل خادم أو واجهة برمجية أو DOM المتصفح. والسؤال الوحيد الذي يمكنك أن تسأله لنفسك قبل استخدام تأثير هو: هل توجد أنظمة خارجية كهذه تحتاج إلى المزامنة معها، غير الخصائص أو الحالة؟ فخطّافات `useEffect` غير الضرورية «رائحة شيفرة» (code smell)، وعرضة للأخطاء، وتسبب مشكلات أداء غير ضرورية.

لنتناول بضع حالات لا يلزم فيها استخدام `useEffect`.

- لا تحتاج إلى استخدام تأثير إذا كنتَ تحسب شيئًا فقط بناءً على الحالة أثناء العرض. فبالنسبة إلى تغيير في مكوّن بسبب تغير في الخصائص، يمكنك حسابه وتعيينه أثناء العرض.

    ```jsx
    import { useState } from "react";

    export default function AdditionDisplay() {
      const [number1, setNumber1] = useState(0);
      const [number2, setNumber2] = useState(0);

      // This is all unnecessary.

      // const [sum, setSum] = useState(0);
      // useEffect(() => {
      //   setSum(number1 + number2);
      // }, [number1, number2]);

      const sum = number1 + number2;

      return (
        <p>{number1} + {number2} = {sum}</p>
      );
    }
    ```

- لا تحتاج إلى تأثيرات للأحداث. فالشيفرة التي تعمل حين **يُعرض** المكوّن ينبغي أن تكون في التأثيرات، وما عداها في الأحداث.

    ```jsx
    import { useState } from "react";

    export default function App() {
      const [input, setInput] = useState("");

      const handleInput = (e) => {
        setInput(e.target.value);
      };

      // You should avoid direct manipulation when not necessary

      // useEffect(() => {
      //   document.getElementById("name").addEventListener("change", handleInput);
      //   return () => {
      //     document.getElementById("name").removeEventListener("change", handleInput);
      //   }
      // });

      return (
        <>
          {/* <input id="name" /> */}

          <input onChange={handleInput} value={input} />
          <p>{ input }</p>
        </>
      );
    }
    ```

- لا تحتاج إلى تأثير لإعادة ضبط الحالة بناءً على شرط في معظم الأحيان. لقد تعلمتَ عن المفاتيح في React. فكما تستخدم مفتاحًا على عنصر في قائمة، فإن إضافة مفتاح إلى مكوّن بناءً على الحالة التي ينبغي إعادة ضبطه بحسبها ينشئ نسخة فريدة من ذلك المكوّن مع كل تغير في قيمة الحالة.

- إذا كنتَ تواجه مشكلات في إدارة حالتك وتريد استخدام تأثير لتحديث حالة مكوّن أب أو أي مكوّن آخر غير ابن، ففكّر في **رفع الحالة (lifting the state)**. فكما نعرف، في React تتدفق الحالة في اتجاه واحد، عادةً نزولًا في DOM. فالمكونات الأب تعرف البيانات قبل تمريرها إلى الأبناء. وإذا احتاج عدة أبناء إلى استخدام حالة واحدة، فينبغي نقلها إلى الأب الذي يضم جميع المكونات التي تحتاجها، بدلًا من استخدام مخارج الطوارئ مثل التأثير.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. يتحدث هذا الدرس من توثيق React عن [دورة حياة المكوّن](https://react.dev/learn/lifecycle-of-reactive-effects) (بالإنجليزية)، والمراحل المختلفة التي يحدث فيها العرض، ودور `useEffect` فيها.
1. مزيد من الأمثلة من توثيق React عن الحالات التي [قد لا تحتاج فيها إلى تأثير](https://react.dev/learn/you-might-not-need-an-effect) (بالإنجليزية).
1. مقالة أخرى تشرح خطأً شائعًا يرتكبه المبتدئون، وهو [حلقة useEffect اللانهائية](https://dmitripavlutin.com/react-useeffect-infinite-loop) (بالإنجليزية).

</div>
