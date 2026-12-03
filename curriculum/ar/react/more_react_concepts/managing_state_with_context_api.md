### مقدمة {#introduction}

تعلمنا في الدروس السابقة كيف ندير الحالة ونمرر البيانات والخصائص بين المكونات. لكن مع نمو حجم تطبيقنا، لن تصبح عملية إدارة الحالات وتمرير البيانات متكررة وغير مريحة فحسب، بل ستصعب إدارتها أيضًا. في [درس React Router](https://www.theodinproject.com/lessons/node-path-react-new-react-router#outlets-and-state) ذكرنا كيف يمكننا استخدام سياق المنفذ (outlet context) لتمرير البيانات من مكوّن أب عبر `<Outlet />` إلى مكوّن ابن. وسيغطي هذا الدرس كيف يمكننا استخدام واجهة السياق (Context API) لفعل أمور مشابهة خارج حالات المنافذ.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- استخدام واجهة السياق (Context API) لتمرير الحالة والبيانات إلى أعماق مكونات React.
- التطبيق العملي لواجهة السياق.
- سلبيات استخدام واجهة السياق.

### لماذا نحتاج إلى واجهة السياق {#why-do-we-need-context-api}

واجهة السياق (Context API) في React ميزة تتيح لك إدارة الحالة العامة لتطبيقك دون الحاجة إلى تمرير البيانات عبر عدة مستويات من المكونات باستخدام الخصائص. فهي توفر طريقة لمشاركة البيانات والوظائف بين مكونات مختلفة، بغض النظر عن موضعها في شجرة المكونات.

ولنعطِ مثالًا أكثر واقعية، لنعد إلى مشروع بنيناه بالفعل سابقًا. في مشروع سلة التسوق، قد تكون لديك صفحة تفاصيل المنتج قد تبدو، أو لا تبدو، مثل هذا المتجر الرائع:

![تخطيط تقريبي لصفحة منتج في موقع تسوق](https://cdn.statically.io/gh/TheOdinProject/curriculum/e6a43abb8ad6836796159e0ab6160045293e2a27/react/more-react-concepts/managing-state-with-context-api/imgs/00.png)

لديك عدّاد في الترويسة يعرض عدد العناصر الموجودة حاليًا في السلة. ويمكنك إضافة عناصر إلى السلة عبر زر "Add to Cart".

وفي الأمثلة أدناه سنحذف التوجيه الذي أجريناه في المشروع والمكونات الأخرى غير الضرورية لأمثلتنا. وسننظر فقط في الشيفرة ذات الصلة بهذا الدرس.

وكما نعلم بالفعل، إذا أردنا أن تبقى الحالة وتُشارَك بين المكونات، فما علينا فعله هو [رفع الحالة (Lift the state up)](https://react.dev/learn/sharing-state-between-components) (بالإنجليزية) إلى سلف/أب مشترك.

قد تبدو شيفرة تطبيقنا هكذا:

```jsx
import { useState } from "react";
// other imports for Header and ProductDetail

export default function App() {
  const [cartItems, setCartItems] = useState([
    /* List of Items in Cart */
  ]);
  const products = /* some custom hook that fetches products and returns the fetched products */

  const addToCart = (product) => {
    // add to cart logic (this adds to cartItems)
  };

  return (
    <>
      <Header cartItemsCount={cartItems.length} />
      <ProductDetail addToCart={addToCart} products={products} />
    </>
  );
}
```

لنركّز على المكونين `Header` و`ProductDetail`.

قد تبدو الترويسة (Header) لدينا هكذا:

```jsx
// import for Link

function Links({ cartItemsCount }) {
  return (
    <ul>
      {/* Links */}
      <li>
        <Link to="Link to the cart">
          <span>Cart</span>
          <div className="cart-icon">{cartItemsCount}</div>
        </Link>
      </li>
    </ul>
  );
}

export default function Header({ cartItemsCount }) {
  return (
    <header>
      {/* Other header elements */}
      <nav>
        <Links cartItemsCount={cartItemsCount} />
      </nav>
    </header>
  );
}
```

ومكوّننا `ProductDetail`:

```jsx
export default function ProductDetail({ products, addToCart }) {
  const product = products.find(/* Logic to find the specific product */);

  return (
    <div>
      {/* Image of the product */}
      <div>
        {/* elements that align with the design */}
        <button type="button" onClick={() => addToCart(product)}>
          Add to Cart
        </button>
      </div>
    </div>
  );
}
```

رائع. هذا نمط شائع جدًا، نمرر البيانات/الدوال بين المكونات، ولا شيء معقد. لكن هناك الكثير مما يجب إدارته بدقة، والكثير من المكونات التي تحتاج إلى تمرير الخصائص إليها، بل هناك قدر من «حفر الخصائص» (prop drilling) يحدث، حيث تُمرَّر `cartItemsCount` من `App` -> `Header` -> `Links`.

حتى الآن، ما فعلناه في المكوّن `App` هو:

- تمرير `products` و`addToCart` إلى أسفل نحو المكوّن `ProductDetail`
- تمرير `cartItemsCount` إلى أسفل نحو المكوّن `Header` والمكوّن `Links` الذي هو جزء من `Header`

هذا تطبيق بسيط جدًا، لكن تخيّل أن التطبيق يكبر مع إضافة ميزات أكثر، لنقل في صفحة تفاصيل المنتج. سيكون هناك مكونات أكثر بكثير لتداخلها، وربما خصائص متداخلة أكثر. ماذا لو كان لدينا مكوّن `Cart` ومكوّن `ProductListing`؟ وماذا لو أضفنا وظائف أخرى غير `addToCart` فقط؟ قد يصبح الأمر متكررًا ومعقدًا لأنه، كما نعلم جميعًا، ميزات أكثر تعني تعقيدًا أكثر. وهذا شائع بوجه خاص في أطر العمل القائمة على المكونات لأننا نميل أكثر إلى إنشاء مكونات منفصلة قابلة لإعادة الاستخدام بدلًا من تضمين العناصر مباشرةً، مما يؤدي بدوره إلى مزيد من التداخل وتمرير الخصائص.

### تنفيذ واجهة السياق {#implementing-context-api}

لتبسيط تطبيقنا وتقليل التعقيد، يمكننا تنفيذ واجهة السياق. هناك ثلاثة عناصر رئيسية في هذه الواجهة نحتاج إلى فهمها:

1. `createContext` - هذه «تنشئ السياق». نعم، واضح. لكنها بالفعل الطريقة التي ننشئ بها السياق. وهي تقبل أي قيمة، سواء أكانت رقمًا أم نصًا أم كائنًا، ويمكن تسميتها *القيمة الافتراضية* للسياق، وتُرجع كائن سياق يمكن استخدامه لتمرير البيانات إلى المكونات
1. `useContext` - يُستخدم هذا الخطّاف لاستهلاك البيانات من كائن سياق أُنشئ بواسطة `createContext`. ويمكننا استخدام هذا الخطّاف داخل مكوّننا لاسترجاع البيانات التي نحتاجها. ويقبل هذا الخطّاف كائن السياق وسيطًا
1. `ContextObject` - كائن السياق مكوّن يقبل خاصية تسمى `value`، وهي قيمة السياق التي ستُمرَّر إلى المكونات مهما كان عمق تداخلها. أي أنها طريقة «لتوفير» قيمة السياق لهذه المكونات. وقبل React 19 كان يُستخدم `ContextObject.Provider` بدلًا من `ContextObject`، لذا فحيثما رأيتَ `Provider` فنحن نعني `ContextObject`

يمكننا أن نبدأ باستخدام الدالة `createContext` التي يمكن استيرادها من الوحدة `react`.

```javascript
import { createContext } from "react";
```

وكما وصفنا سابقًا، عند إنشاء سياق جديد باستخدام `createContext` يمكنك تحديد قيمة أولية للسياق. وتُعرف هذه بالقيمة الافتراضية للسياق. ويمكن أن تكون القيمة الافتراضية من أي نوع: نص أو رقم أو قيمة منطقية أو حتى كائن أو مصفوفة. لاحظ أن هذه القيمة الافتراضية لا تتغير، فهي ثابتة.

في حالتنا سنستخدم كائنًا له الشكل التالي:

```javascript
const ShopContext = createContext({
  products: [],
  cartItems: [],
  addToCart: () => {},
});
```

في هذا المثال، قيمتنا الافتراضية كائن له ثلاث خصائص: `products` و`cartItems` و`addToCart`. وتمثل `products` و`cartItems` مصفوفتين ستحتويان على المنتجات والعناصر في سلة المستخدم على التوالي. أما `addToCart` فدالة ستتيح لنا إضافة عناصر إلى السلة.

هذا الكائن الذي عرّفناه ليس ضروريًا. فيمكننا بالطبع فعل هذا أيضًا ولن تكون هناك أي مشكلة على الإطلاق:

```javascript
const ShopContext = createContext(null);
```

لكن السبب في أننا نضيف الكائن هو أنه حتى لو استخدمنا السياق بطريقة ما داخل مكوّن غير متداخل داخل Provider، فبما أننا عيّنا *قيمة افتراضية*، لن ينكسر تطبيقنا (وهذا جيد للاختبار أيضًا لأننا لا نحتاج إلى تغليف مكوّن بـ Provider للحصول على قيمة)، ونستفيد كذلك من ميزات بيئة التطوير (IDE) مثل الإكمال التلقائي حين تكون القيمة كائنًا. وعندما نستخدم هذا السياق في مكوناتنا، سنتمكن من الوصول إلى الخصائص مباشرةً من السياق. إنها مكافأة بالأساس! والأمر عائد إليك إن أردتَ تعيين القيمة الافتراضية إلى الكائن أو إلى `null` فقط، لأننا سنستبدل هذه القيمة الافتراضية على أي حال.

إذن كيف نستخدم هذا السياق؟ وذلك باستخدام كائن السياق مكوّنًا وتداخل المكونات الابن داخله. وفي هذا المثال سنزيل الخصائص بالكامل.

```jsx
import { useState, createContext } from "react";
// other imports for Header and ProductDetail

export const ShopContext = createContext({
  products: [],
  cartItems: [],
  addToCart: () => {},
});

export default function App() {
  const [cartItems, setCartItems] = useState([
    /* List of Items in Cart */
  ]);
  const products = /* some custom hook that fetches products and returns the fetched products */

  const addToCart = (product) => {
    // add to cart logic (this adds to cartItems)
  };

  return (
    /* We are going to pass the things that we want to inject to these components using the value prop */
    /* This value prop will overwrite the default value */
    <ShopContext value={{ cartItems, products, addToCart }}>
      <Header />
      <ProductDetail />
    </ShopContext>
  );
}
```

رائع! والآن لننظر إلى مكوّننا `Header` مرة أخرى، وسنزيل أيضًا جميع الخصائص التي عرّفناها سابقًا، ولاسترجاع البيانات سنستخدم الخطّاف `useContext` الذي يمكن استيراده من الوحدة `react`.

```jsx
import { useContext } from "react";
// import for ShopContext
// import for Link

function Links() {
  const { cartItems } = useContext(ShopContext); // We must pass the ShopContext object itself as an argument

  return (
    <ul>
      {/* Other links */}
      <li>
        <Link to="Link to the cart">
          <span>Cart</span>
          <div className="cart-icon">{cartItems.length}</div>
        </Link>
      </li>
    </ul>
  );
}

export default function Header() {
  return (
    <header>
      {/* Other header elements */}
      <nav>
        <Links />
      </nav>
    </header>
  );
}
```

لقد أزلنا مشكلة حفر الخصائص تمامًا، ويمكننا الحصول بسهولة على `cartItems` مباشرةً في المكوّن `Links` نفسه لأننا نعلم بالفعل أنه مهما كان المكوّن عميق التداخل، فما زال بإمكاننا الحصول على البيانات ما دام *متداخلًا داخل Provider*.

ولنغيّر مكوّننا `ProductDetail` أيضًا ليفعل الشيء نفسه:

```jsx
import { useContext } from "react";
// import for ShopContext

export default function ProductDetail() {
  const { products, addToCart } = useContext(ShopContext);
  const product = products.find(/* Logic to find the specific product */);

  return (
    <div>
      {/* Image of the product */}
      <div>
        {/* elements that align with the design */}
        <button type="button" onClick={() => addToCart(product)}>
          Add to Cart
        </button>
      </div>
    </div>
  );
}
```

<a name="context-api-benefits"></a>
في المكوّن `Header` استخدمنا `useContext()` للوصول إلى `cartItems` من `ShopContext`. وبالمثل، في المكوّن `ProductDetail` يمكننا استخدام `products` والدالة `addToCart`.

مع هذا التنفيذ لم نعد بحاجة إلى تمرير الخصائص من المكوّن `App` إلى المكونين `Header` و`ProductDetail`. فيمكن للمكونين `Header` و`ProductDetail` الوصول إلى الحالة `cartItems` والدالة `addToCart` من `ShopContext`.

وبوجه عام، أتاح تنفيذ واجهة السياق طريقة أكثر كفاءة ونظافة وانسيابية لتمرير البيانات عبر عدة مكونات. فباستخدام الدالة `createContext()` والخطّاف `useContext()` يمكننا بسهولة تمرير الحالة والدوال إلى المكونات الابن دون الحاجة إلى حفر الخصائص. كما أنها أكثر مركزية لأننا نحتفظ ببياناتنا في موضع واحد. وكل هذا يجعل شيفرتنا أسهل في الفهم والاستدلال.

### سلبيات استخدام واجهة السياق {#drawbacks-of-using-context-api}

رغم أن واجهة السياق قد تكون أداة قوية لإدارة الحالة في تطبيقات React الأكبر، فإن لها أيضًا بعض السلبيات التي ينبغي أن تكون على دراية بها:

1. قد تؤدي إلى مشكلات في الأداء: عند تحديث الحالة في سياق، قد يتسبب ذلك في إعادة عرض جميع المكونات التي تستهلك ذلك السياق، حتى لو لم تتغير الحالة التي تستخدمها. وقد يؤدي هذا إلى مشكلات في الأداء، خصوصًا إذا كان لديك كثير من المكونات التي تستهلك السياق نفسه.
1. قد تجعل شيفرتك أصعب في المتابعة: مع واجهة السياق يسهل الوصول إلى الحالة من أي مكوّن في تطبيقك. لكن هذا قد يجعل شيفرتك أصعب في المتابعة أيضًا، خصوصًا إذا كان لديك كثير من المكونات المتداخلة التي تستهلك السياق نفسه. ومن المهم إبقاء شيفرتك منظمة وجيدة البنية لتجنب الالتباس.

### الحلول المحتملة {#potential-solutions}

1. استخدم عدة سياقات أصغر بدلًا من سياق واحد كبير. فبدلًا من استخدام سياق واحد كبير لإدارة جميع حالات تطبيقك، فكّر في استخدام عدة سياقات أصغر لإدارة أجزاء مترابطة من الحالة. وقد يساعد هذا على تقليل عدد المكونات التي تستهلك السياق وتقليل إعادات العرض غير الضرورية.
1. أحيانًا قد لا تكون واجهة السياق هي الحل الأفضل للمشكلات التي نريد التعامل معها أصلًا. اطّلع على مقالة [React Component Composition](https://www.robinwieruch.de/react-component-composition/) (بالإنجليزية) لـ Robin Wieruch.
1. يمكنك الاعتماد على أنظمة إدارة حالة خارجية مثل [Zustand](https://github.com/pmndrs/zustand) (بالإنجليزية) و[Redux](https://redux.js.org/) (بالإنجليزية). فلديها كثير من التحسينات المدمجة وهي غنية بالميزات. لكن للأسف لها منحنى تعلم، ونوصي بالالتزام بواجهة السياق لبقية هذا المنهج لأنها ما زالت موثوقة لمعظم المشاريع التي سنبنيها.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. يقدم توثيق React أمثلة أكثر جاذبية وتحسينات محتملة لواجهة السياق. يمكنك الاطلاع عليه بمراجعة [توثيقهم عن تمرير البيانات بعمق مع السياق](https://react.dev/learn/passing-data-deeply-with-context) (بالإنجليزية). احرص على تجربة كل مثال!
1. اقرأ المقالة القصيرة [Prop Drilling](https://kentcdodds.com/blog/prop-drilling) (بالإنجليزية) لـ Kent C. Dodds. وهي مقالة رائعة لزيادة فهمك لحفر الخصائص، وتتضمن أمثلة سهلة الهضم.

</div>
