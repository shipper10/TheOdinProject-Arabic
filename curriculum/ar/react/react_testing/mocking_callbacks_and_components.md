### مقدمة {#introduction}

لقد غطينا بالفعل بعض أساسيات اختبار React. وحان الوقت الآن للتعمق أكثر.

في هذا الدرس سنتعلم عن المحاكاة (mocking). وإضافةً إلى ذلك، سنناقش مكوّن React من هذا الموقع ([theodinproject.com](https://theodinproject.com)) ونفهم كيف تُكتب اختبارات React في تطبيق واقعي.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- إجراء المحاكاة في سياق اختبار React.

### ما هي المحاكاة؟ {#what-is-mocking}

إذا كنتَ تتابع دروسنا حتى الآن، فقد قُدّم مفهوم المحاكاة بالفعل في قسم سابق، وربما استخدمتَ المحاكاة في [مشروع Battleship](https://www.theodinproject.com/lessons/javascript-battleship) الخاص بك. لنرَ كيف ستساعد المحاكاة في اختبار مكونات React.

#### اختبار معالجات رد النداء {#testing-callback-handlers}

دوال رد النداء في كل مكان. فكل وسيلة تفاعل مع المستخدم تتضمن دوال رد نداء. وأحيانًا تُمرَّر بوصفها خصائص لتغيير حالة المكوّن الأب. تأمل مكوّن الزر هذا:

```jsx
// CustomButton.jsx

const CustomButton = ({ onClick }) => {
  return (
    <button onClick={onClick}>Click me</button> 
  );
};

export default CustomButton;
```

لا شيء مبهر. `CustomButton` مكوّن تُمرَّر إليه خاصية. ما يهمنا هو الخاصية `onClick`. لا نعرف ماذا تفعل الدالة. ولا نعرف كيف ستؤثر في التطبيق. كل ما نعرفه أنها يجب أن تُستدعى حين ينقر المستخدم على الزر. لنختبرها.

لاحظ كيف نحاكي الدالة `onClick` ونختبرها:

```jsx
// CustomButton.test.jsx

import { vi, describe, it, expect } from 'vitest'
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import CustomButton from "./CustomButton";

describe("CustomButton", () => {
  it("should render a button with the text 'Click me'", () => {
    render(<CustomButton onClick={() => {}} />);

    const button = screen.getByRole("button", { name: "Click me" });

    expect(button).toBeInTheDocument();
  });
  
  it("should call the onClick function when clicked", async () => {
    const onClick = vi.fn();
    const user = userEvent.setup()
    render(<CustomButton onClick={onClick} />);

    const button = screen.getByRole("button", { name: "Click me" });

    await user.click(button);

    expect(onClick).toHaveBeenCalled();
  });

  it("should not call the onClick function when it isn't clicked", () => {
    const onClick = vi.fn();
    render(<CustomButton onClick={onClick} />);

    expect(onClick).not.toHaveBeenCalled();
  });
});
```

ثلاثة اختبارات وانتهينا من هذا المكوّن. ينبغي أن تكون على دراية بكيفية عمل الاختبار الأول. خذ بعض الوقت لمعرفة أي الدوال تأتي من أي حزمة.

وفي الاختبارين الثاني والثالث نحاكي المعالج `onClick` باستخدام إحدى دوال Vitest، وهي `vi.fn()`. ثم نؤكد أنه استُدعي/لم يُستدعَ عند النقر على الزر أو عدمه.

ويمكنك أيضًا إعداد محاكياتك في كتلة `beforeEach` بدلًا من كل كتلة اختبار. وقد يكون هذا مناسبًا في بعض الحالات. لكن لسهولة القراءة يُوصى بإجراء جميع الإعدادات في كتلة الاختبار نفسها. فهذا يلغي الحاجة إلى البحث في الملف كله عن السياق، مما يسهّل مراجعة التغييرات المستقبلية. كما يقلل ذلك احتمال التسرب الذي يسبب مشكلات في مجموعة الاختبارات كلها. وما لم يكن ملف الاختبار طويلًا بوجه خاص وتستغرق تهيئة الاختبار عشرات الأسطر، يُوصى بإعداد محاكياتك في كل كتلة اختبار؛ وإلا فيمكنك استخدام `beforeEach`.

ويُوصى باستدعاء `userEvent.setup()` قبل عرض المكوّن. ولا يُستحسن استدعاء دوال العرض ودوال `userEvent` خارج الاختبار نفسه (مثلًا في كتلة `beforeEach`). وإذا وجدتَ نفسك تكرر الشيفرة نفسها في عدة اختبارات، فالنهج الموصى به لاختصار كل اختبار هو [كتابة دالة إعداد (setup)](https://testing-library.com/docs/user-event/intro/#writing-tests-with-userevent) (بالإنجليزية).

#### محاكاة المكونات الابن {#mocking-child-components}

ربما صادفتَ مفهوم محاكاة الوحدات (mocking modules). في React، حين تكبر شجرة المكونات قد تصبح الاختبارات معقدة، خصوصًا للمكونات الأعلى في الشجرة. ولهذا نحاكي المكونات الابن. وهذا ليس شيئًا ستصادفه كثيرًا، ومع ذلك من المفيد استيعاب المفهوم تحسبًا لحاجتك إليه في مساعيك الاختبارية.

### اختبار React في العالم الحقيقي {#react-testing-in-the-real-world}

إذا كنتَ مسجِّل الدخول في هذا الموقع ([theodinproject.com](https://theodinproject.com))، فربما صادفتَ قائمة تسليمات المشروع أسفل كل مشروع. كُتبت تلك المكونات بـ React واختُبرت بـ React Testing Library. وقد أُزيلت منذ ذلك الحين، لكنها ما زالت أمثلة رائعة. سيكون هذا ممتعًا. مهمتك هي:

اقرأ وحاول فهم المكوّن [submissions-list.jsx](https://github.com/TheOdinProject/theodinproject/blob/0886578d5b27a967e6bba2b31f212efe284d9413/app/javascript/components/project-submissions/components/submissions-list.jsx) (بالإنجليزية). لا بأس إن لم تفهم كل شيء. والخبر السار أننا لا نحتاج إلى فهم كل شيء لمتابعة هذا الدرس!

#### submissions-list.jsx {#submissions-listjsx}

نبدأ باستيراد مجموعة من الأشياء كأي مكوّن React محترم آخر. قد تكون هناك بضعة أشياء غير مألوفة، ولا داعي للقلق بشأنها كثيرًا. وإذا ألقينا نظرة على الخصائص فسنجد بعض الدوال، يُفترض أنها معالجات أحداث. لننظر إلى ما يعرضه المكوّن.

1. إذا وُجد `userSubmission`، فإنه يعرض المكوّن `Submission`.
1. إذا كانت `hasSubmissions` صحيحة (true)، فإنه يرتب التسليمات ويعرضها بـ `Submission`. وإلا فيعرض عنوانًا يقول "No Submissions yet, be the first!"
1. إذا كانت `allSubmissionsPath` صحيحة (true)، فإنه يعرض وسم `<p>`.

بمجرد المرور على الشيفرة ينبغي أن تعطينا فكرة عما نختبره. وسيكون من المجدي أن تقضي بضع ثوان في رسم الاختبارات التي قد نحتاجها لـ `SubmissionsList`.

اطّلع على ملف اختباره، [submissions-list.test.jsx](https://github.com/TheOdinProject/theodinproject/blob/0886578d5b27a967e6bba2b31f212efe284d9413/app/javascript/components/project-submissions/components/__tests__/submissions-list.test.jsx) (بالإنجليزية). ومرة أخرى، لا تقلق إن لم يكن كله مفهومًا، فسنتأمله بعد قليل.

<div class="lesson-note" markdown="1">

#### معرّف اختبار React Testing Library {#react-testing-library-test-id}

بينما تستخدم مجموعة الاختبارات أعلاه `data-test-id` لتحديد المكونات الابن المحاكاة، يجب تذكر أن React Testing Library تستخدم افتراضيًا `data-testid` بدلًا منه.

</div>

#### submissions-list.test.jsx {#submissions-listtestjsx}

نلاحظ أن هناك مكونين ابنين لـ `SubmissionsList`. أحدهما من حزمة تسمى `react-flip-move`. شيفرة خارجية. سنحاكيها.

لاحظ كيف نحاكي المكوّن `Submission`:

```jsx
jest.mock('../submission', () => ({ submission, isDashboardView }) => (
  <>
    <div data-test-id="submission">{submission.id}</div>
    <div data-test-id="dashboard">{isDashboardView.toString()}</div>
  </>
));
```

نعرض فقط الحد الأدنى لإدراك صحة المكوّن الذي نختبره. بعد ذلك نعدّ خصائصنا ببيانات وهمية ودوال محاكاة.

<div class="lesson-note" markdown="1">

#### ملاحظة: محاكيات Vitest {#note-vitest-mocks}

استخدم الاختبار هنا `jest.mock()`. وإذا تابعتَ معنا وأعددتَ اختبارك باستخدام Vitest، فيمكنك استخدام `vi.mock()` بدلًا منه. انظر [واجهة `vi.mock()` البرمجية](https://vitest.dev/api/vi.html#vi-mock) (بالإنجليزية).

</div>

لننتقل إلى أول توكيد لنا. لا تقلق كثيرًا بشأن `ProjectSubmissionContext.Provider`. ففي سياق هذا الاختبار، غرضه أن يعمل مسارًا لتمرير الخاصية `allSubmissionsPath`. وقد حددنا بالفعل نقاط الاهتمام الثلاث التي نريد اختبارها. ونقسمها إلى ثلاث مجموعات اختبار لسهولة القراءة باستخدام `describe`.

في المجموعة الأولى نُجري بعض التوكيدات إذا كان لدى المستخدم تسليم ثم بعض التوكيدات إذا لم يكن لديه. وتتبع المجموعات الأخرى نمطًا مشابهًا.

#### مزيد من الاستكشاف {#exploring-further}

لا تتردد في تصفح المكونات الأخرى واختباراتها. سترى دوال محاكاة. وسترى بعض الدوال التي لم ترها من قبل مثل `act`. وسترى دوال عرض مخصصة. ولا بأس إن لم تفهم كل شيء، فالهدف هو اكتساب الألفة.

والأمر المهم الآخر الذي ينبغي ملاحظته هو أن كل الاختبارات تقريبًا تتبع نمطًا معينًا في طريقة كتابتها. فهي تتبع نمط [Arrange-Act-Assert](http://wiki.c2.com/?ArrangeActAssert) (بالإنجليزية) (أي التهيئة ثم التنفيذ ثم التوكيد). ومن الجيد اعتماد هذا النمط عاجلًا أو آجلًا لجعل اختباراتك أكثر قابلية للقراءة وأفضل في النهاية.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اقرأ هذه المقالة عن [محاكاة المكونات الابن](https://medium.com/@taylormclean15/jest-testing-mocking-child-components-to-make-your-unit-tests-more-concise-18691ef6a0c2) (بالإنجليزية). فهي تغطي بإسهاب «كيفية» محاكاة المكونات الابن. (قد تحتاج إلى التسجيل للقراءة)
1. يُعدّ هذا [الشرح عن اختبار تطبيقات React من Academind](https://academind.com/tutorials/testing-react-apps) (بالإنجليزية) نظرة عامة رائعة على ما تعلمته. وواجهة `userEvent` البرمجية في هذا الشرح متزامنة، بخلاف الواجهة غير المتزامنة الحالية لدينا. ومع ذلك ينبغي أن تستطيع المتابعة بمعرفتك السابقة ويمكنك الاستمرار في استخدام Vite وVitest كما سبق.

</div>
