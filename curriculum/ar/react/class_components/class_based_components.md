### مقدمة {#introduction}

كانت جميع المكونات حتى الآن دالّية في أسلوبها وصيغتها. وهذا شائع الآن، لكنك سترى أيضًا صيغة مختلفة قائمة على `class`. في هذا الدرس نستكشف كيف يُكتب مكوّن صنفي (class-based) وكيف تُستخدم مفاهيم مثل الخصائص والحالة فيه.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- كيف تُكتب مكونات الأصناف.
- كيفية استخدام الخصائص والحالة في مكونات الأصناف.
- استخدامات الكلمة المفتاحية `this` في مكونات الأصناف.

### أنماط مكونات React التاريخية {#historical-react-component-patterns}

في دروسك السابقة تعرفتَ بالفعل على المكونات الدالّية، والأنماط الأساسية التي تُكتب بها المكونات في وقتنا الحاضر. لكن مكونات React لم تكن تبدو بهذا الشكل عند ظهور React.

وإذا نظرتَ في أي قاعدة شيفرة React أقدم، فستلاحظ كثيرًا من الأصناف (classes). وتُعرف هذه بالمكونات الصنفية. فقبل فبراير 2019 كانت المكونات الدالّية تُسمى أيضًا عديمة الحالة (state-less)، إذ لم تكن هناك طريقة لإدارة الحالة فيها. وتغير ذلك عند ظهور الخطّافات (hooks)، مما أدى إلى مكونات أقل إسهابًا و«أنظف».

والأرجح أنك ستتعامل في مسيرتك المهنية مع شيفرة قديمة (legacy)، فستكون هناك أيام تتعامل فيها مع مكونات الأصناف. لنلقِ نظرة على تفاصيل المكوّن الصنفي وكيف يعمل.

### بناء مكوّن صنفي {#building-a-class-component}

بما أننا نعرف المكونات الدالّية بالفعل، فلنبنِ مكوّنًا صنفيًا انطلاقًا من مكوّن دالّي. عادةً سترغب في تقسيم محتويات مكوّن كالذي نستخدمه إلى مكونات أصغر قابلة لإعادة الاستخدام، لكن لأغراض هذا التمرين سنُبقي كل شيء في مكوّن واحد.

أولًا، اعمل fork ثم استنسخ [مستودع react-examples](https://github.com/TheOdinProject/react-examples) (بالإنجليزية) إن لم تكن قد فعلتَ ذلك. انتقل بـ `cd` إلى المجلد `class-components/`، وثبّت الاعتماديات بـ `npm install` ثم شغّل خادم التطوير بـ `npm run dev`. سترى أن لدينا نسختين من الميزة نفسها: إحداهما مصنوعة بمكوّن دالّي والأخرى بمكوّن صنفي. لنبدأ بالنظر إلى المكوّن الدالّي داخل `src/components/FunctionalInput.jsx`. إنه قدر لا بأس به من الشيفرة، فخذ وقتك، واشرب بعض الماء، واقرأه مرتين أو أكثر.

#### بداية المكوّن الصنفي {#the-start-of-a-class-based-component}

سترى في `src/components/ClassInput.jsx` أن لدينا نسخة صنفية مكتملة منه. لنعد بضع خطوات إلى الوراء ونمر خطوة بخطوة على كيفية إعادة إنشائه من النسخة الدالّية. أول ما ينبغي أن يكون لديه هو، *قرع طبول*، صنف! لكن لا يمكن أن يكون صنفًا عاديًا، بل سيحتاج إلى خصائص معينة تؤهله ليكون مكوّن React. توفر لنا React جميع هذه الخصائص في صنف يسمى `Component`، ويمكننا كتابة مكوناتنا بتوسيع (extends) الصنف المعطى، كما هو موضح أدناه:

```jsx
import { Component } from "react";

class ClassInput extends Component {
  // Some code goes here
}

export default ClassInput;
```

#### استخدام الدالة البانية والخصائص {#the-use-of-a-constructor-and-props}

الصنف عادةً غير مكتمل بدون دالة بانية (constructor)، فلنضف واحدة.

تُمرَّر الخصائص الممررة إلى هذا المكوّن إلى `constructor` الخاصة بالصنف. وهذا، إلى جانب الدالة `super`، يتيح لك استخدام الخصائص في سياق `this`، الذي يشير في حالتنا *هذه* إلى المكوّن. وإذا كنتَ فضوليًا حقًا لمعرفة ما تفعله `super` فعليًا، فاطّلع على [توثيق MDN عن الكلمة المفتاحية `super`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/super) (بالإنجليزية).

وإذا لم يكن لمكوّنك أي خصائص، فلا بأس بترك `constructor` و`super` بلا وسائط.

```jsx
import { Component } from "react";

class ClassInput extends Component {
  constructor(props) {
    super(props);
  }
  // Some more code goes here
}

export default ClassInput;
```

#### كيف تعرض JSX {#how-you-can-render-jsx}

بعد أن أصبح بالإمكان الوصول إلى الخصائص داخل المكوّن الصنفي، فالمسألة التالية هي إيجاد طريقة لعرض JSX.

حسنًا، يمكنك فعل ذلك بإرجاع JSX من الدالة `render`! ويمكنك استخدام الخصائص التي صرّحتَ بها في الدالة البانية أيضًا!

```jsx
import { Component } from "react";

class ClassInput extends Component {
  constructor(props) {
    super(props);
  }
  // Some more code goes here

  render() {
    return (
      <section>
        <h3>{this.props.name}</h3>
       {/* The input field to enter Todos */}
        <form>
          <label htmlFor="task-entry">Enter a task: </label>
          <input type="text" id="task-entry" name="task-entry" />
          <button type="submit">Submit</button>
        </form>
        <h4>All the tasks!</h4>
        {/* The list of all the Todos, displayed */}
        <ul></ul>
      </section>
    );
  }
}

export default ClassInput;
```

هل لاحظتَ كيف تُوفَّر الخصائص عبر `this`، بخلاف المكوّن الدالّي الذي رأيناه في البداية؟

#### كيفية استخدام الحالة وإدارة السياق {#how-to-use-state-and-manage-context}

بعد ذلك تأتي الحالة. في المكوّن الصنفي تُهيَّأ الحالة بوصفها جزءًا من الدالة البانية.

```jsx
import { Component } from "react";

class ClassInput extends Component {
  constructor(props) {
    super(props);

    this.state = {
      todos: [],
      inputVal: "",
    };
  }
  // Some more code goes here

  render() {
    return (
      <section>
        <h3>{this.props.name}</h3>
        <form>
          <label htmlFor="task-entry">Enter a task: </label>
          <input type="text" id="task-entry" name="task-entry" />
          <button type="submit">Submit</button>
        </form>
        <h4>All the tasks!</h4>
        <ul></ul>
      </section>
    );
  }
}

export default ClassInput;
```

يمكن استخدام الدالة المعرَّفة مسبقًا `setState` لتعيينها مرة أخرى! تذكّر أنه لا يجوز تعديل الحالة مباشرةً، لذا يجب تعيين حالة جديدة في كل مرة.

والآن حان وقت إنهاء المكوّن بإضافة كل الوظائف! الأمر يكاد يكون نفسه، باستثناء فرق واحد. فكلما عُرِّفت دالة (method)، يجب أن تربط (`bind`) قيمة `this` الخاصة بالدالة بقيمتها في الصنف كي تعمل معها، لأن الدوال في الصنف افتراضيًا غير مرتبطة به. وعادةً تفعل ذلك داخل الدالة البانية وليس أثناء التنفيذ [في دالة render]. وبدلًا من ذلك، إذا عرّفتَ دوالك بصيغة الدالة السهمية، فإن `this` يُربط تلقائيًا بنسخة الصنف، ويمكنك تخطي ربطها في الدالة البانية.

```jsx
import { Component } from "react";

class ClassInput extends Component {
  constructor(props) {
    super(props);

    this.state = {
      todos: [],
      inputVal: "",
    };

    this.handleInputChange = this.handleInputChange.bind(this);
    this.handleSubmit = this.handleSubmit.bind(this);
  }

  handleInputChange(e) {
    this.setState((state) => ({
      ...state,
      inputVal: e.target.value,
    }));
  }

  handleSubmit(e) {
    e.preventDefault();
    this.setState((state) => ({
      todos: state.todos.concat(state.inputVal),
      inputVal: "",
    }));
  }

  render() {
    return (
      <section>
        <h3>{this.props.name}</h3>
        <form onSubmit={this.handleSubmit}>
          <label htmlFor="task-entry">Enter a task: </label>
          <input
            type="text"
            id="task-entry"
            name="task-entry"
            value={this.state.inputVal}
            onChange={this.handleInputChange}
          />
          <button type="submit">Submit</button>
        </form>
        <h4>All the tasks!</h4>
        <ul>
          {this.state.todos.map((todo) => (
            <li key={todo}>{todo}</li>
          ))}
        </ul>
      </section>
    );
  }
}

export default ClassInput;
```

وها قد صنعنا بنجاح مكوّنًا صنفيًا بهذه السهولة!

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

بما أن لدينا مكوّنًا صنفيًا مكتملًا، فلنضف إليه وظائف إضافية.

1. نفّذ زر حذف لكل مهمة. ينبغي أن يزيل زر الحذف تلك المهمة المحددة من مصفوفة الحالة، وبذلك تُحذف المهمة نفسها! التنسيق ليس أولوية في الوقت الحالي، لكن ينبغي أن يكون وسم الزر منسقًا افتراضيًا.
1. نفّذ مكوّنًا صنفيًا جديدًا باسم `Count` يعرض عدد المهام في أي لحظة. اعرضه في مكان ما داخل المكوّن `ClassInput`.
1. نفّذ زر تحرير لكل مهمة. ينبغي أن يستبدل المهمة بحقل إدخال، ويغيّر الزر نفسه إلى «Resubmit» حتى يمكن حفظ التعديلات. وهذه مهمة أصعب نسبيًا، فمبروك مقدمًا عند إنجازها!

</div>
