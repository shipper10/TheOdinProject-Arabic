### مقدمة {#introduction}

تعلمنا كيف نختبر تطبيقات JavaScript الخالصة في قسم سابق. الاختبار أداة قوية تتيح لنا كتابة شيفرة قابلة للصيانة ومرنة. وإذا كنتَ قد تابعتَ دروسنا فقد استخدمنا حتى الآن إطار [Jest](https://jestjs.io/) (بالإنجليزية). لكن بما أننا نستخدم [Vite](https://vitejs.dev/) (بالإنجليزية)، فسننتقل إلى [Vitest](https://vitest.dev/) (بالإنجليزية) مشغّلًا للاختبارات لأنه يتكامل جيدًا مع Vite. وسنضيف مزيدًا من القدرات إلى اختباراتنا باستخدام [مكتبة React Testing Library (RTL)](https://testing-library.com/docs/react-testing-library/intro/) (بالإنجليزية).

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- لماذا اختبار واجهة المستخدم قيّم.
- كيفية إعداد بيئة اختبار React.
- كيفية اختبار عناصر واجهة المستخدم.
- فهم اختبارات اللقطات (snapshot tests).

### اختبار واجهة المستخدم {#ui-testing}

بحلول الآن ستكون لديك بعض الخبرة بالتطوير القائم على الاختبار (TDD) وفكرة الاختبار عمومًا. وربما تتذكر أنك في مشروع Battleship كتبتَ اختبارات اقتصرت على لعبة Battleship الأساسية، دون إشراك DOM على الإطلاق. وربما أجريتَ تغييرات غير متعلقة بالواجهة فتسببت في فشل الاختبارات، ثم عالجتَ ما يلزم لتصبح لديك اختبارات ذات صلة وناجحة.

ومع ذلك، ربما واجهتَ أخطاءً في الواجهة لأن اختباراتك شملت المنطق الأساسي فقط. فقد تكون لديك لعبة Battleship تعمل، لكن هذا لا يعني أن الواجهة تعرض فعلًا ما تقصده ولا أنها تتيح للمستخدمين التفاعل مع اللعبة كما تقصد. ولنكن صادقين، في كل مرة تُجري فيها تغييرًا على أي جزء من شيفرتك (سواء أكان متعلقًا بالواجهة أم لا)، لن تتذكر إعادة فحص كل جانب ذي صلة في الواجهة للتأكد من أن كل شيء ما زال يعمل كما تتوقع. أي أن هذا لا يختلف عمّا سبق، نحن فقط نُشرك الواجهة الآن.

تمنحنا اختبارات الواجهة ثقة أكبر بأن مواقعنا تحتوي المحتوى المقصود وتتصرف كما نريد، وتنبهنا عندما لا يعود شيء ما يلبي متطلباتنا. فربما تقرر تغيير البنية الدقيقة لحالة، كالتحويل من كائن عادي إلى مصفوفة، لكن قائمة ما لم تعد تحتوي النص الذي تقصده. أو ربما تضيف شرطًا في مكان ما داخل مكوّن، وفجأة لم تعد آخر ثلاث أهداف إفلات (drop targets) فقط في بطاقات السحب والإفلات أهدافًا صالحة. ومع ازدياد تعقيد مواقعك ستزداد قيمة الاختبارات الجيدة (للواجهة ولغيرها).

### إعداد بيئة اختبار React {#setting-up-a-react-testing-environment}

تابع [دليل Robin Wieruch لإعداد Vitest مع RTL](https://www.robinwieruch.de/vitest-react-testing-library/) (بالإنجليزية). وبعد إكمال الإعداد، لنلتقِ هنا من جديد.

<div class="lesson-note" markdown="1">

#### المتغيرات العامة في Vitest وESLint {#vitest-globals-and-eslint}

حتى لو عيّنتَ `globals: true` في `vite.config.js` كما في شرح الإعداد، سيظل ESLint يعترض عليك، إذ لن يتعرف على هذه المتغيرات العامة دون بعض الإعدادات الإضافية في ملف `eslint.config.js`. وأبسط حل هو استيراد المتغيرات العامة التي ستحتاج إليها صراحةً بدلًا من ذلك. ويمكنك في هذه الحالة حذف `globals: true` من `vite.config.js`.

</div>

أوه، كان ذلك إعدادًا كثيرًا. لكن هناك حزمة صغيرة أخرى يجب تثبيتها قبل أن نبدأ:

```bash
npm install @testing-library/user-event --save-dev
```

والآن وقد أصبح لدينا كل ما نحتاجه، لنستعرض بإيجاز ما تفعله بعض تلك الحزم. وسنركز أساسًا على حزم `@testing-library`.

- ستتيح لنا `@testing-library/react` الوصول إلى دوال مفيدة مثل `render` التي سنوضحها لاحقًا.

- تتضمن `@testing-library/jest-dom` بعض المطابقات (matchers، أي دوال توكيدية) المخصصة المفيدة مثل `toBeInTheDocument` وغيرها. (القائمة الكاملة على [GitHub الخاص بـ jest-dom](https://github.com/testing-library/jest-dom) (بالإنجليزية)). ولدى Jest بالفعل كثير من المطابقات، لذا فاستخدام هذه الحزمة ليس إلزاميًا.

- توفر `@testing-library/user-event` واجهة `userEvent` البرمجية التي تحاكي تفاعلات المستخدم مع صفحة الويب.

### أول استعلام لنا {#our-first-query}

أولًا، سنعرض المكوّن باستخدام `render` (يمكنك قراءة كل شيء عما تستطيع الدالة فعله في [توثيق واجهة React Testing Library البرمجية عن `render`](https://testing-library.com/docs/react-testing-library/api/#render) (بالإنجليزية)). نقول «نعرض»، لكنك لن ترى أي شاشة. ففي مقالة إعداد RTL التي قرأتَها للتو، كانت إحدى الحزم المثبتة هي `jsdom`، التي تحاكي DOM (بما فيه الأحداث) في الذاكرة دون أن ترسم أي شيء بصريًا فعليًا كما في المتصفح، وهذا يتيح لنا تحليل محتوياته لاختباراتنا. وهذا يختلف عن مكتبات أخرى تشغّل بيئة متصفح حقيقية لاختبارات شاملة أكثر تعقيدًا (end-to-end)، وهو أبسط منها بكثير؛ وهذا خارج نطاق درسنا.

```jsx
// App.jsx

const App = () => <h1>Our First Test</h1>;

export default App;
```

```jsx
// App.test.jsx

import { describe, it, expect } from "vitest";
import { render, screen } from "@testing-library/react";
import App from "./App";

describe("App component", () => {
  it("renders correct heading", () => {
    render(<App />);
    // using regex with the i flag allows simpler case-insensitive comparison
    expect(screen.getByRole("heading").textContent).toMatch(/our first test/i);
  });
});
```

نفّذ `npm test App.test.jsx` في الطرفية وشاهد الاختبار ينجح. و`getByRole` ليست سوى واحدة من عشرات دوال الاستعلام التي كان بإمكاننا استخدامها. وفي جوهر الأمر، تُصنَّف الاستعلامات إلى ثلاثة أنواع: `getBy` و`queryBy` و`findBy`. اطّلع على [صفحة توثيق React Testing Library عن الاستعلامات](https://testing-library.com/docs/queries/about/) (بالإنجليزية). وانتبه بصفة خاصة إلى قسمي "Types of Queries" و"Priority".

وكما يذكر توثيق React Testing Library، فإن دوال `ByRole` هي الدوال المفضلة للاستعلام، خاصةً عند اقترانها بالخيار `name`. فمثلًا، يمكننا تحسين خصوصية الاستعلام أعلاه هكذا: `getByRole("heading", { name: "Our First Test" })`. فالاستعلامات التي تُجرى عبر `ByRole` تضمن أن واجهتنا متاحة للجميع مهما كانت الطريقة التي يتنقلون بها في صفحة الويب (أي بالفأرة أو بالتقنيات المساعدة).

### محاكاة أحداث المستخدم {#simulating-user-events}

هناك طرق عديدة يمكن للمستخدم أن يتفاعل بها مع صفحة ويب. ورغم أن ملاحظات المستخدم الحية وتفاعله لا غنى عنهما، فما زال بإمكاننا بناء بعض الثقة في مكوناتنا عبر الاختبارات. إليك زرًا يغيّر عنوان التطبيق App:

```jsx
// App.jsx

import { useState } from "react";

const App = () => {
  const [heading, setHeading] = useState("Magnificent Monkeys");

  const clickHandler = () => {
    setHeading("Radical Rhinos");
  };

  return (
    <>
      <button type="button" onClick={clickHandler}>
        Click Me
      </button>
      <h1>{heading}</h1>
    </>
  );
};

export default App;
```

لنختبر ما إذا كان الزر يعمل كما هو مقصود. في مجموعة الاختبارات هذه سنستخدم أداة منفصلة للاستعلام عن عناصر واجهتنا. توفر React Testing Library الكائن `screen` الذي يحتوي جميع دوال الاستعلام.

```jsx
// App.test.jsx

import { describe, it, expect } from "vitest";
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import App from "./App";

describe("App component", () => {
  it("renders magnificent monkeys", () => {
    // since screen does not have the container property, we'll destructure render to obtain a container for this test
    const { container } = render(<App />);
    expect(container).toMatchSnapshot();
  });

  it("renders radical rhinos after button click", async () => {
    const user = userEvent.setup();

    render(<App />);
    const button = screen.getByRole("button", { name: "Click Me" });

    await user.click(button);

    expect(screen.getByRole("heading").textContent).toMatch(/radical rhinos/i);
  });
});
```

الاختبارات تتحدث عن نفسها. في الاختبار الأول نستخدم اللقطات (snapshots) للتحقق مما إذا كانت جميع العقد تُعرض كما نتوقع. وفي الاختبار الثاني نحاكي حدث نقر. ثم نتحقق مما إذا تغير العنوان. و`toMatch` واحد من توكيدات عديدة كان بإمكاننا استخدامها. لاحظ أن دالة رد النداء للاختبار الثاني دالة `async`، لأننا نحتاج إلى ذلك لتنفيذ `await user.click()`.

ومن المهم أيضًا ملاحظة أن React Testing Library تفكّك المكونات المعروضة بعد كل اختبار. ولهذا نعرض في كل اختبار. وإذا كان لديك كثير من الاختبارات لمكوّن، فقد تكون دالة `setup` مخصصة مفيدة.

### ما هي اللقطات (snapshots)؟ {#what-are-snapshots}

اختبار اللقطات هو ببساطة مقارنة مكوننا المعروض بملف لقطة مرتبط به. فمثلًا، كان ملف اللقطة الذي أُنشئ تلقائيًا بعد تشغيل اختبار *"renders magnificent monkeys"* كما يلي:

```jsx
// Vitest Snapshot v1, https://vitest.dev/guide/snapshot.html

exports[`App component > renders magnificent monkeys 1`] = `
<div>
  <button
    type="button"
  >
    Click Me
  </button>
  <h1>
    Magnificent Monkeys
  </h1>
</div>
`;
```

هذا تمثيل HTML للمكوّن `App`. وسيُقارَن بـ `App` في توكيدات اللقطات المستقبلية. فإذا تغير `App` ولو قليلًا يفشل الاختبار.

اختبارات اللقطات سريعة وسهلة الكتابة. فتوكيد واحد يوفر علينا كتابة عدة أسطر من الشيفرة. فمثلًا، مع `toMatchSnapshot` نُعفى من توكيد وجود الزر والعنوان. كما أنها لا تسمح بتسلل تغييرات غير متوقعة إلى شيفرتنا. اقرأ كل شيء عما يمكن تحقيقه باللقطات في [توثيق لقطات Vitest](https://vitest.dev/guide/snapshot.html) (بالإنجليزية).

قد تبدو اللقطات أفضل ما حدث لنا في الاختبار حتى الآن. لكننا مضطرون للتساؤل: *ماذا* بالضبط نختبر؟ وما الذي يجري التحقق منه؟ وإذا نجحت لقطة، فماذا تخبرنا عن صحة المكوّن؟

قد تتسبب اختبارات اللقطات في إيجابيات كاذبة (false positives). فبما أننا لا نستطيع التيقن من صحة المكوّن من اختبار لقطة، فقد يمر خطأ دون اكتشاف. وقد يجعل الاعتماد المفرط على اللقطات المطورين أكثر ثقة بشيفرتهم مما ينبغي.

والمشكلة الأخرى في اللقطات هي السلبيات الكاذبة (false negatives). فحتى أتفه التغييرات تُجبر الاختبار على الفشل. هل صححتَ علامة ترقيم؟ ستفشل اللقطة. هل استبدلتَ وسم HTML بآخر أكثر دلالية؟ ستفشل اللقطة. وقد يتسبب هذا في فقداننا الثقة بمجموعة الاختبارات بأكملها. فاللقطات ليست سيئة بطبيعتها؛ بل لها غرض. لكن من المفيد أن نفهم متى نستخدم اللقطات ومتى لا نستخدمها.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

<div class="lesson-note" markdown="1">

#### ركّز على المفاهيم {#focus-on-the-concepts}

رغم أن بعض المقالات تستخدم Jest ومكتبة الاختبار Enzyme، فإن المفاهيم ينبغي أن تكون قابلة للنقل.

</div>

1. تبيّن لنا مقالة [Testing Implementation Details](https://kentcdodds.com/blog/testing-implementation-details) (بالإنجليزية) لـ Kent C. Dodds كيف يمكننا تقليل نتائج الاختبار الخاطئة والاختبارات غير المرنة بتجنب اختبار تفاصيل تنفيذ الأشياء.
1. ألقِ نظرة على جميع دوال الاستعلام المتاحة في [صفحة ورقة الغش الخاصة بـ React Testing Library](https://testing-library.com/docs/dom-testing-library/cheatsheet/) (بالإنجليزية). ليست هناك حاجة إلى استخدامها كلها، لكن الأفضل استخدام دالة محددة لاستعلام محدد. وإذا لم تكفِ أي من دوال الاستعلام، فهناك خيار استخدام معرّفات الاختبار (test ids). تعرّف على معرّفات الاختبار في [توثيق معرّفات الاختبار في React Testing Library](https://testing-library.com/docs/queries/bytestid/) (بالإنجليزية).
1. اقرأ [توثيق واجهة userEvent البرمجية](https://testing-library.com/docs/user-event/intro) (بالإنجليزية) لتكوّن فكرة عن كيفية تحقيق محاكاة المستخدم.
1. تتعمق هذه المقالة عن [مزايا اختبارات اللقطات وعيوبها](https://tsh.io/blog/pros-and-cons-of-jest-snapshot-tests/) (بالإنجليزية) في مزايا اختبار اللقطات وعيوبه. وتقوم هذه المقالة الأخرى، [Snapshot Testing: Benefits and Drawbacks](https://www.sitepen.com/blog/snapshot-testing-benefits-and-drawbacks) (بالإنجليزية)، بعمل ممتاز في شرح ما هو اختبار اللقطات في البرمجة عمومًا.

</div>
