### مقدمة {#introduction}

حتى هذه النقطة في المنهج كنا نبني تطبيقات من صفحة واحدة. لكن أي تطبيق أكبر حجمًا سيحتوي على صفحات متعددة. ولحسن الحظ، يتيح المتصفح لـ JavaScript من جهة العميل إدارة طريقة تنقّل المستخدم، عبر [History API](https://developer.mozilla.org/en-US/docs/Web/API/History_API/Working_with_the_History_API) (بالإنجليزية). ويمكننا الاستفادة من ذلك لإدارة التوجيه (routing) في React بمساعدة حزمة مثل React Router.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- فهم ما هو التوجيه من جهة العميل.
- تعلّم كيفية استخدام React Router للتوجيه من جهة العميل.
- استكشاف كيفية إنشاء مسارات متداخلة وديناميكية في React Router.
- اكتشاف كيفية إضافة مسار «يلتقط كل شيء» (catch-all) في React Router.
- تعلّم كيفية تمرير البيانات من مكوّن أب إلى أي مكونات ابن تُعرض عبر منفذ (outlet).
- فهم كيفية تنفيذ المسارات المحمية في React Router.
- التعرف على اختبار المكونات التي تستخدم React Router.

### التوجيه من جهة العميل {#client-side-routing}

التوجيه من جهة العميل (Client-side routing) هو نوع من التوجيه تتولى فيه JavaScript مهمة التعامل مع المسارات في التطبيق. ويساعد في بناء تطبيقات الصفحة الواحدة (SPAs) دون تحديث الصفحة أثناء تنقل المستخدم. فمثلًا، حين ينقر المستخدم على عنصر في شريط التنقل يتغير عنوان URL وتُعدَّل واجهة الصفحة وفقًا لذلك، داخل العميل.

لنفترض أنك تطهو بعض الدجاج. إذا أردتَ طهوه جيدًا ولذيذًا، فعليك أن:

1. تضع الدجاج في الفرن وتضبطه على الطهي بالوقت والحرارة المناسبين
1. تنتظر حتى يفوح من الطبق ذلك العطر المُرضي
1. تبدأ بالتهامه!

وهذا شائع لدى جميع المواقع: تُعدّ الفرن لما تريد (تزور أي عنوان URL، مثل [https://theodinproject.com/](https://theodinproject.com/))، وتنتظر انتهاء الفرن من الطهي (شاشة التحميل)، وها هو، استمتع بطعامك اللذيذ (صفحتك جاهزة للاستخدام). لكن ماذا لو نسيتَ إضافة بعض التوابل قبل أن تطهوه؟ سيتعين عليك تكرار هذه الدورة من جديد:

1. تنهض من مقعدك
1. تضيف التوابل إلى الدجاج
1. تعود إلى الفرن وتعيد الدجاج إليه وتضبطه لإعادة التسخين
1. تنتظر حتى يصبح دافئًا ولذيذًا
1. والآن يمكنك أن تأكل!

وهنا نكرر: **عليك أن تنهض من مقعدك**. في تطبيقات الصفحات المتعددة (MPAs) العامة، يعيد المتصفح التحميل في كل مرة تنقر فيها على رابط للتنقل. أما مع التوجيه من جهة العميل، فـ **لا تغادر الصفحة التي أنت عليها أبدًا**، أي أنك تحضر فرن ميكروويف إلى المائدة لتضمن ألّا تضطر إلى النهوض من مقعدك إذا واجهتَ يومًا مشكلة «التوابل المنسية». فطلبات الروابط تعترضها شيفرة JavaScript التي تكتبها، بدلًا من تركها تذهب مباشرةً إلى الخادم.

### حل تفاعلي {#a-reactive-solution}

رغم أن التوجيه من جهة العميل يتيح تفاعلات أجمل أشبه بالتطبيقات (فبما أنك تتحكم في المسارات، يمكنك إنشاء حركات CSS رائعة عبر تغيّر المسارات)، فقد تُغفَل أمور كثيرة. فحين يعيد المتصفح التحميل فإنه يُعلم قارئات الشاشة بوجود محتوى جديد لقراءته، لكن في حالة التوجيه من جهة العميل ستحتاج إلى إعلام قارئات الشاشة بتحديثات المسار يدويًا. ومع ذلك، بمساعدة مكتبة قوية يمكنك غالبًا معالجة هذه الاهتمامات!

React Router مكتبة توجيه قياسية لتطبيقات React. وباستخدامها يمكننا تحديد مكونات React التي يمكن عرضها بحسب المسار، وأكثر من ذلك بكثير. هيا نبدأ!

### إضافة موجّه (router) {#adding-a-router}

لنصنع تطبيقًا صغيرًا لنفهم كيف يُنفَّذ هذا الموجّه. أنشئ مشروع React جديدًا ولنبدأ بإضافة بعض الصفحات التجريبية مثالًا. أنشئ ملفًا جديدًا باسم `Profile.jsx` بالمكوّن التالي:

```jsx
const Profile = () => {
  return (
    <div>
      <h1>Hello from profile page!</h1>
      <p>So, how are you?</p>
    </div>
  );
};

export default Profile;
```

واستبدل الملف `App.jsx` ببعض المحتوى الأساسي أيضًا:

```jsx
const App = () => {
  return (
    <div>
      <h1>Hello from the main page of the app!</h1>
      <p>Here are some examples of links to other pages</p>
      <nav>
        <ul>
          <li>
            <a href="profile">Profile page</a>
          </li>
        </ul>
      </nav>
    </div>
  );
};

export default App;
```

والآن حان وقت إضافة الموجّه! هناك عدة طرق لتعريف مسارات تطبيقنا، وسنتبع النهج القائم على الكائنات.

لنثبّت حزمة React Router:

`npm install react-router`

أضف ما يلي إلى `main.jsx`، وسنتحدث عما يحدث بعد قليل.

```jsx
import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { createBrowserRouter, RouterProvider } from "react-router";
import App from "./App";
import Profile from "./Profile";

const router = createBrowserRouter([
  {
    path: "/",
    element: <App />,
  },
  {
    path: "profile",
    element: <Profile />,
  },
]);

createRoot(document.getElementById("root")).render(
  <StrictMode>
    <RouterProvider router={router} />
  </StrictMode>
);
```

بعد الانتهاء من هذا، شغّل `npm run dev` وتحقق من كلا المسارين: المسار الرئيسي `/` ومسار الملف الشخصي `/profile`. إنه يعمل! لكن ما الذي يحدث هنا؟

1. نستورد `createBrowserRouter` و`RouterProvider` من React Router.
1. تُستخدم `createBrowserRouter` لإنشاء إعدادات الموجّه بتمرير وسائط على شكل مصفوفة من المسارات.
1. تحتوي مصفوفة الإعدادات على كائنات بمفتاحين إلزاميين، هما المسار (path) والعنصر المقابل الذي سيُعرض.
1. ثم تُعرض هذه الإعدادات المولَّدة بتمريرها إلى المكوّن `RouterProvider`.

### عنصر Link {#the-link-element}

لكنك قد تلاحظ أننا حين ننقر الروابط في شريط التنقل، يعيد المتصفح التحميل للعنوان التالي بدلًا من استخدام React Router. وهذا ليس ما وُعدنا به! وللمساعدة في ذلك، تصدّر React Router [مكوّن Link](https://reactrouter.com/api/components/Link) (بالإنجليزية) مخصصًا ليُستخدم بدلًا من الوسم العادي `a`. ويمكننا استبدال الوسم `a` في شريط التنقل بالعنصر `Link`.

```jsx
import { Link } from "react-router";

const App = () => {
  return (
    <div>
      <h1>Hello from the main page of the app!</h1>
      <p>Here are some examples of links to other pages</p>
      <nav>
        <ul>
          <li>
            <Link to="profile">Profile page</Link>
          </li>
        </ul>
      </nav>
    </div>
  );
};

export default App;
```

والآن لم يعد المتصفح يعيد التحميل في كل مرة ننقر فيها الرابط في شريط التنقل!

### المسارات المتداخلة والمنافذ والأجزاء الديناميكية {#nested-routes-outlets-and-dynamic-segments}

الآن، ماذا لو أردتَ عرض قسم من الصفحة بشكل مختلف بحسب عناوين URL مختلفة؟ هنا تأتي المسارات المتداخلة! يمكننا إضافة مسارات متداخلة بوصفها أبناء لبعضها لضمان عرض الابن إلى جانب الأب. أنشئ مكونين، `Popeye.jsx` و`Spinach.jsx`.

```jsx
import { Link } from "react-router";

const Popeye = () => {
  return (
    <>
      <p>Hi, I am Popeye! I love to eat Spinach!</p>
      <Link to="/">Click here to go back</Link>
    </>
  );
};

export default Popeye;
```

```jsx
import { Link } from "react-router";

const Spinach = () => {
  return (
    <>
      <p>Hi, I am Spinach! Popeye loves to eat me!</p>
      <Link to="/">Click here to go back</Link>
    </>
  );
};

export default Spinach;
```

والآن يمكننا إعادة كتابة المسارات كما يلي:

```jsx
import { StrictMode } from "react"
import { createRoot } from "react-dom/client";
import { createBrowserRouter, RouterProvider } from "react-router";
import App from "./App";
import Profile from "./Profile";
import Spinach from "./Spinach";
import Popeye from "./Popeye";

const router = createBrowserRouter([
  {
    path: "/",
    element: <App />,
  },
  {
    path: "profile",
    element: <Profile />,
    children: [
      { path: "spinach", element: <Spinach /> },
      { path: "popeye", element: <Popeye /> },
    ],
  },
]);

createRoot(document.getElementById("root")).render(
  <StrictMode>
    <RouterProvider router={router} />
  </StrictMode>,
);
```

وهذا يتيح لنا عرض المكوّن الابن إلى جانب الأب عبر [مكوّن Outlet](https://reactrouter.com/api/components/Outlet) (بالإنجليزية)! ويمكننا إعادة كتابة مكوّن Profile لإضافة `Outlet` سيُستبدل بالملفات الشخصية المختلفة عند زيارة ذلك المسار!

```jsx
import { Outlet } from "react-router";

const Profile = () => {
  return (
    <div>
      <h1>Hello from profile page!</h1>
      <p>So, how are you?</p>
      <hr />
      <h2>The profile visited is here:</h2>
      <Outlet />
    </div>
  );
};

export default Profile;
```

اطّلع على صفحة `/profile`. ولزيارة صفحتي `/profile/popeye` أو `/profile/spinach`، أضف `/popeye` أو `/spinach` يدويًا إلى نهاية عنوان URL الحالي. يُستبدل المكوّن `<Outlet />` بالمكوّن الابن عند زيارة مساراتها.

وإذا أردتَ عرض شيء ما مكوّنًا افتراضيًا حين لا يُضاف أي مسار إلى Profile، فيمكنك إضافة مسار فهرس (index route) إلى الأبناء!

أنشئ مكوّن DefaultProfile:

```jsx
const DefaultProfile = () => {
  return <p>Oh, nothing to see here!</p>;
};

export default DefaultProfile;
```

الآن أضف خاصية index مع DefaultProfile بوصفه ابنًا إلى المسار `/profile`.

```jsx
import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { createBrowserRouter, RouterProvider } from "react-router";
import App from "./App";
import Profile from "./Profile";
import DefaultProfile from "./DefaultProfile";
import Spinach from "./Spinach";
import Popeye from "./Popeye";

const router = createBrowserRouter([
  {
    path: "/",
    element: <App />,
  },
  {
    path: "profile",
    element: <Profile />,
    children: [
      { index: true, element: <DefaultProfile /> },
      { path: "spinach", element: <Spinach /> },
      { path: "popeye", element: <Popeye /> },
    ],
  },
]);

createRoot(document.getElementById("root")).render(
  <StrictMode>
    <RouterProvider router={router} />
  </StrictMode>,
);
```

إذا زرتَ المسار `/profile` الآن، فينبغي أن ترى بعض المحتوى الافتراضي في الموضع الذي يُعرض فيه `Outlet` عند عرض مسار الفهرس!

لكن هذا المثال يطرح معضلة أخرى. فأحيانًا نريد عرض المحتوى بحسب عناوين URL. وهذا يعني هنا أننا ينبغي أن نكون قادرين على عرض المحتوى ديناميكيًا، من المكوّن نفسه. ولحسن الحظ، يمكنك فعل ذلك بالأجزاء الديناميكية (dynamic segments)! غيّر المسارات لتصبح كما يلي:

```jsx
import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { createBrowserRouter, RouterProvider } from "react-router";
import App from "./App";
import Profile from "./Profile";

const router = createBrowserRouter([
  {
    path: "/",
    element: <App />,
  },
  {
    path: "profile/:name",
    element: <Profile />,
  },
]);

createRoot(document.getElementById("root")).render(
  <StrictMode>
    <RouterProvider router={router} />
  </StrictMode>,
);
```

تحوّل النقطتان الرأسيتان (:) قسم المسار الذي يليهما إلى «جزء ديناميكي». وتطابق الأجزاء الديناميكية قيمًا ديناميكية (متغيرة) في ذلك الموضع من عنوان URL، مثل `name`. ويمكن أيضًا تسميتها «معاملات URL» أو «params» اختصارًا. ويمكن استخدامها بمساعدة الخطّاف `useParams`. وهكذا يمكننا إعادة كتابة مكوّن Profile على النحو التالي:

```jsx
import { useParams } from "react-router";
import DefaultProfile from "./DefaultProfile";
import Spinach from "./Spinach";
import Popeye from "./Popeye";

const Profile = () => {
  const { name } = useParams();

  return (
    <div>
      <h1>Hello from profile page!</h1>
      <p>So, how are you?</p>
      <hr />
      <h2>The profile visited is here:</h2>
      {name === "popeye" ? (
        <Popeye />
      ) : name === "spinach" ? (
        <Spinach />
      ) : (
        <DefaultProfile />
      )}
    </div>
  );
};

export default Profile;
```

### التعامل مع عناوين URL الخاطئة {#handling-bad-urls}

لكن للأسف، لم يعد مسار الفهرس يعمل مع هذا، إذ لا تُمرَّر أي معاملات فعليًا في المسار `/profile`. وفي الواقع، لا معنى لمسار `/profile` بدون اسم فعلي، وإلا فملف من ينبغي أن يعرض، أليس كذلك؟ لذا يُظهر التطبيق خطأً! وهذا لا يمكن أن يكون جيدًا، فكيف تعرض صفحة افتراضية في حال زار المستخدم مسارًا خاطئًا أو غير مستخدم؟ يمكنك تمرير الوسيط `errorElement` هنا! أنشئ صفحة «غير موجود» (Not Found) أساسية:

```jsx
import { Link } from "react-router";

const ErrorPage = () => {
  return (
    <div>
      <h1>Oh no, this route doesn't exist!</h1>
      <Link to="/">
        You can go back to the home page by clicking here, though!
      </Link>
    </div>
  );
};

export default ErrorPage;
```

أضف `errorElement` إلى الإعدادات، وتحقق من أنها تعرض صفحة الخطأ بالذهاب إلى المسار `/profile` أو أي مسارات غير مذكورة.

```jsx
import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { createBrowserRouter, RouterProvider } from "react-router";
import App from "./App";
import Profile from "./Profile";
import ErrorPage from "./ErrorPage";

const router = createBrowserRouter([
  {
    path: "/",
    element: <App />,
    errorElement: <ErrorPage />,
  },
  {
    path: "profile/:name",
    element: <Profile />,
  },
]);

createRoot(document.getElementById("root")).render(
  <StrictMode>
    <RouterProvider router={router} />
  </StrictMode>,
);
```

### إعادة هيكلة المسارات {#refactoring-the-routes}

لنعد هيكلة مصفوفة مساراتنا في ملف خاص بها. وبإعادة الهيكلة هذه يمكننا استيراد المسارات في `main.jsx` وإنشاء موجّه متصفح منها، كما في المثال أعلاه. والمريح في ذلك أننا نستطيع أيضًا استيراد مصفوفة المسارات في أي ملفات اختبار، قد تحتاج إلى استخدام موجّه خاص بالاختبار بدلًا من موجّه المتصفح (المزيد عن ذلك لاحقًا).

أنشئ ملفًا جديدًا باسم `routes.jsx` وانقل مصفوفة المسارات إليه:

```jsx
import App from "./App";
import Profile from "./Profile";
import ErrorPage from "./ErrorPage";

const routes = [
  {
    path: "/",
    element: <App />,
    errorElement: <ErrorPage />,
  },
  {
    path: "profile/:name",
    element: <Profile />,
  },
];

export default routes;
```

استورد المسارات في ملف `main.jsx`:

```jsx
import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { createBrowserRouter, RouterProvider } from "react-router";
import routes from "./routes";

const router = createBrowserRouter(routes);

createRoot(document.getElementById("root")).render(
  <StrictMode>
    <RouterProvider router={router} />
  </StrictMode>
);
```

أجمل بكثير!

### المنافذ والحالة {#outlets-and-state}

كما تعلمنا سابقًا، يمكنك تداخل المسارات بوصفها أبناء لمسار أب، مما يتيح لك استخدام `<Outlet />` في الأب لعرض العنصر المناسب بناءً على بقية المسار.

وإذا كانت لدينا بيانات في العنصر الأب، مثل حالة، نريد تمريرها إلى أي مكونات يعرضها ذلك المنفذ، فسيتعين علينا استخدام شيء يسمى `context`. وسنركز الآن على السياق مع المنافذ، لكننا سنتعلم في درس لاحق المزيد عن كيفية استخدام السياق بدون منافذ.

للمنافذ خاصية `context` مدمجة. ويمكننا تمرير أي قيمة نريدها إلى هذه الخاصية، حتى مصفوفة أو كائن. وداخل *أي* مكوّن يُعرض داخل ذلك المنفذ (حتى مكونات «الحفيد»)، يمكننا استدعاء الخطّاف `useOutletContext()` الذي سيُرجع أيًّا كان ما مررناه إلى خاصية السياق تلك. وإذا مررنا مصفوفة أو كائنًا فيمكننا حتى تفكيكه!

اطّلع على [توثيق React Router عن `useOutletContext`](https://reactrouter.com/api/hooks/useOutletContext) (بالإنجليزية) لتعرف المزيد عن كيفية تمرير السياق عبر منفذ والوصول إليه في المكونات الابن.

### المسارات المحمية والتنقل {#protected-routes-and-navigation}

كثيرًا ما ستحتاج إلى تحديد ما إذا كان ينبغي عرض مسار معين أم لا. ومن الأمثلة على ذلك المصادقة، حيث تعرض مسارات معينة بحسب ما إذا كان المستخدم مسجَّل الدخول أم لا. فإذا كان مسجَّلًا تعرض بعض المعلومات عن المستخدم كما هنا في [صفحة لوحة التحكم في مشروع أودين](https://www.theodinproject.com/dashboard). وإلا فيُعاد توجيهه إلى صفحة تسجيل الدخول (ويمكن أن تكون أي صفحة). ورغم وجود طرق كثيرة لفعل ذلك، فإن إحدى أسهلها هي إنشاء إعدادات الموجّه بشرط.

وكثيرًا ما ستحتاج إلى إعادة توجيه المستخدم إلى عنوان URL مختلف برمجيًا. وهنا يمكننا استخدام [الخطّاف useNavigate](https://reactrouter.com/api/hooks/useNavigate) (بالإنجليزية) الذي يتيح لك التنقل إلى عناوين URL أو حتى الرجوع في سجل المستخدم.

### اختبار React Router {#react-router-testing}

عند اختبار المكونات التي تستخدم React Router، من المهم تذكر أن تطبيقك لا يعرض هذه المكونات مباشرةً أبدًا. بل يعرضها عبر موجّه (مثلًا عبر `<RouterProvider>`). ولهذا، فإن الاختبارات التي تعرض هذه المكونات تحتاج أيضًا إلى عرضها داخل سياق توجيه، وإلا فإن خطّافات مثل `useNavigate` أو `useParams`، أو مكوّن `<Link>`، ستُلقي أخطاءً.

وإذا كنتَ تعرض مكوّنًا يتضمن، مصادفةً، شيئًا مثل `<Link>` (ولا تختبر التنقل ولا تعتمد على ميزات موجّه أخرى)، فقد يكفي تغليفه بـ [MemoryRouter](https://reactrouter.com/api/declarative-routers/MemoryRouter) (بالإنجليزية) خفيف. لكن إذا كان المكوّن يعتمد على **سلوك الموجّه**، مثل استخدام سياق المنفذ أو مطابقة المعاملات أو عناصر الخطأ أو إعادات التوجيه، فسيكون من الأنسب عرض `<RouterProvider>` كما يفعل تطبيقك. وبما أن اختباراتك لا تعمل في متصفح، يمكنك استخدام [createMemoryRouter](https://reactrouter.com/api/data-routers/createMemoryRouter) (بالإنجليزية) لإنشاء موجّهات في اختباراتك بإعدادات المسارات نفسها من `routes.jsx`.

### الخاتمة {#conclusion}

ينبغي أن تكون الآن لديك أساسيات كافية لبدء العمل مع توجيه React. فهناك ميزات كثيرة أخرى في react-router مفيدة للغاية، لكنها خارج نطاق هذا الدرس. ونحن واثقون من أن المفاهيم المغطاة أعلاه ينبغي أن تكفيك لاجتياز منهج React. وإذا كنتَ مهتمًا بتعلم المزيد، فنوصيك بالاطلاع على كائن history أو match. وانطلق بالتأكيد لاستكشاف المفاهيم الأكثر تقدمًا حالما تتآلف مع الأساسيات.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. تستعرض هذه المقالة عن [تطبيقات الصفحة الواحدة والتوجيه من جهة العميل لـ Ben Holmes](https://bholmes.dev/blog/spas-clientside-routing/) (بالإنجليزية) كثيرًا من مفاهيم التوجيه بإيجاز.
1. أضف بضعة مسارات جديدة إلى التطبيق الذي أنشأناه أعلاه. كان هذا درسًا مكثفًا، لذا خذ بعض الوقت للعب بالأدوات الجديدة التي تعلمتها. وفكّر في حذفه بالكامل وإعادة كتابته بما تعرفه.
1. تصفّح [توثيق React Router](https://reactrouter.com/home) (بالإنجليزية). ومرة أخرى، لا تحتاج إلى قراءته كله ولا فهمه كله. فقط تصفّح المفاهيم التي ناقشناها هنا وأعد قراءتها. واطلع على الميزات الأخرى التي يقدمها React Router. فهو مرجع رائع يمكن العودة إليه.

</div>
