### مقدمة {#introduction}

في السابق، كان كثير من المشاريع التي بنيتها تطبيقات من صفحة واحدة (SPA): أي أن ملف HTML المُقدَّم يكون فارغًا في الأساس مع وسم script يتيح للعميل تصيير الصفحة باستخدام JavaScript. أما الآن فنركّز على تصيير HTML على الخادم، أي استخدام الخادم لإنشاء ملفات HTML تحتوي فعليًا على محتويات الصفحة.

العروض (views) هي الجزء الذي يواجه المستخدم في التطبيق، وهي في هذه الحالة ملفات HTML. لقد تعاملنا مع العروض في مشروع سابق كان الخادم يرسل فيه ملفات HTML إلى المستخدم، لكن تلك الملفات كانت ثابتة، بينما تتطلب كثير من حالات استخدامنا أن تكون العروض ديناميكية بحسب البيانات.

ولذلك سنستخدم محركات القوالب (template engines) لإنشاء عروضنا. وكما يوحي الاسم، نكتب ملفات قوالب في شيفرتنا تتحول إلى HTML عندما نرد على طلب الخادم. وتُستبدل أي متغيرات معرَّفة في ملفات القوالب لدينا ببيانات فعلية. وبالإضافة إلى ذلك، يمكننا إدراج منطق شرطي و/أو حلقات تكرارية في ملف القالب، مثل تصيير اسم المستخدم بعد تسجيل دخوله. وهذا لن يكون ممكنًا مع HTML الصرفة. ولا يزال بإمكاننا إضافة أي JavaScript لجانب العميل عبر وسم script (مع أننا لن نفعل الكثير من الأمور المعقدة في جانب العميل الآن).

في هذا المقرر سنستخدم [EJS](https://ejs.co/) (بالإنجليزية). صيغة EJS تشبه صيغة HTML كثيرًا، أي أن منحنى التعلم فيها منخفض نسبيًا مقارنةً بمحركات القوالب الأخرى.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- كيف تُعدّ EJS في مشروع Express.
- كيف تستخدم EJS.

### إعداد EJS {#setting-up-ejs}

<div class="lesson-note" markdown="1">

#### لماذا لا React؟ {#why-not-react}

لم نعلّم كيفية استخدام مكوّنات React الخادمية (React Server Components) التي تختلف كثيرًا عما تعرفه عن React حتى الآن. وإعدادها بمفردها ليس بالأمر الهيّن، بخلاف محرك قوالب مثل EJS، وسيكون من الصعب التركيز على تعلّم أساسيات الواجهة الخلفية لو استخدمنا إطار عمل متكاملًا (full stack) مُعدًّا مسبقًا لكنه شديد التجريد (ويطمس الحدود بين الطرفين من أجل تطوير أكثر انسيابية).

</div>

لنبدأ مع EJS! ثبّت EJS في تطبيقك بكتابة ما يلي في طرفيتك:

```bash
npm install ejs
```

في جذر مشروعك، أنشئ مجلدًا فرعيًا اسمه `views`.

بعد ذلك، علينا أن نُعلم تطبيقنا أننا ننوي استخدام `EJS` محرك قوالب، وكذلك أين يبحث عن ملفات العروض.

في ملف `app.js` الخاص بك، اضبط خصائص التطبيق التالية:

```javascript
// app.js
app.set("views", path.join(__dirname, "views"));
app.set("view engine", "ejs");
```

واستورد وحدة Path بصيغة CommonJS من Node قرب الأعلى:

```javascript
// app.js
const path = require("node:path");
```

يفعّل هذا EJS محركَ عرض، ويحدد أن تطبيقنا ينبغي أن يبحث عن القوالب في المجلد الفرعي `/views`.

### صيغة EJS {#ejs-syntax}

في EJS، تتيح لنا الوسوم `<%` و`%>` استخدام JavaScript. وهذا يتيح لنا كتابة العبارات الشرطية وحلقات `for` وكذلك استخدام المتغيرات.

ولإخراج متغير بوصفه قيمة، نستخدم الوسم `<%=`.

وإليك مثالًا سريعًا يتضمن المصفوفات ومنطق الحلقات.

```ejs
<% const animals = ["Cat", "Dog", "Lemur", "Hawk"] %>

<ul>
  <% animals.map((animal) => { %>
    <li><%= animal %>s are cute</li>
  <% }) %>
</ul>
```

### استخدام EJS مع Express {#using-ejs-with-express}

لنستخدم EJS مع Express. أولًا، أنشئ ملف قالب EJS اسمه `index.ejs` في المجلد الفرعي `views`، وأضف ما يلي:

```ejs
<!-- index.ejs -->
<html>
  <body>
    <%= message %>
  </body>
</html>
```

وفي `app.js`، صيّر ملف القالب هذا في أحد مساراتك:

```javascript
// app.js
app.get("/", (req, res) => {
  res.render("index", { message: "EJS rocks!" });
});
```

من الأفضل أن نعرّف المسار في ملف موجِّه منفصل، لكن لأغراض هذا الدرس سنعرّفه في `app.js`

شغّل الخادم وانتقل إلى المسار `/` في المتصفح. ينبغي أن ترى:

```html
EJS rocks!
```

إذا فحصتَ HTML في أدوات المطور في المتصفح، فيمكنك أن ترى أن HTML مُبنية تمامًا كما كتبنا قالب EJS مع استبدال المتغير `message` بقيمته.

عندما تصل إلى المسار `/`، فإن `res.render("index", { message: "EJS rocks!" });` هو السطر الذي يرسل الاستجابة. وبما أننا عرّفنا خاصيتَي التطبيق `views` و`view engine` بالفعل، فإن الوسيط الأول لـ `res.render` مبرمج ليبحث عن «قالب اسمه index في المجلد المحدد»، بينما الوسيط الثاني كائن من المتغيرات التي ستُتاح لذلك القالب المحدد.

### متغير locals في EJS {#the-locals-variable-in-ejs}

في المثال أعلاه، كيف عرف ملف القالب بالمتغير `message`؟ عندما نصيّر العرض، تتاح لـ EJS أي خصائص من الكائن الذي نمرره إلى `res.render`، وكذلك أي خصائص في [كائن res.locals في Express](https://expressjs.com/en/5x/api/response/#reslocals) (بالإنجليزية) (قد تكون `res.locals` مفيدة إن احتجتَ إلى تمرير قيم إلى العرض في دالة وسيط واحدة، لكنك لن تستدعي `res.render` إلا لاحقًا في سلسلة الوسيط).

سيخزّن EJS هذه الخصائص في كائن اسمه `locals`، يمكنك الوصول إليه في العرض. وعلى غرار كائن `window` العام في المتصفحات، يتيح لك هذا الوصول إلى المتغير `message` في العرض عبر `locals.message`، أو ببساطة `message`.

<div class="lesson-note lesson-note--tip" markdown="1">

#### متغيرات غير معرَّفة في locals {#undefined-variables-in-locals}

إذا حاولنا الوصول إلى متغير في ملف قالب مُصيَّر لم يُعرَّف في وسيط `locals` الخاص بـ `res.render` أو في `res.locals`، فقد يسبب هذا خطأ مرجعيًا (reference error). فمثلًا إذا حاولنا الوصول إلى متغير `foo` غير معرَّف، فإن `locals.foo` ستعيد undefined، بينما `foo` ستؤدي إلى خطأ مرجعي. تحقق من ذلك بإخراج `locals.foo` في `index.ejs`، ثم استبدالها بـ`foo`:

```ejs
<!-- index.ejs -->
<html>
  <body>
    <%= message %>
    <!-- replace the below with the output of just foo -->
    <%= locals.foo %>
  </body>
</html>
```

</div>

### القوالب القابلة لإعادة الاستخدام {#reusable-templates}

قد ترغب في تضمين مكوّنات صفحة ويب مشتركة بين صفحات مختلفة، مثل شريط جانبي أو ترويسة. ولإدراج هذه المكوّنات في صفحاتك، نستخدم أمر `include`. وهو يتطلب اسم الملف المراد إدراجه، واختياريًا كائنًا من البيانات التي ترغب في تمريرها.

أنشئ مكوّن شريط التنقل التالي المسمى `"navbar.ejs"`:

```ejs
<!-- navbar.ejs -->
<nav>
  <ul>
    <% for (let i = 0; i < links.length; i++) { %>
      <li>
        <a href="<%= links[i].href %>">
          <span> <%= links[i].text %> </span>
        </a>
      </li>
    <% } %>
  </ul>
</nav>
```

لاحظ أن شريط التنقل يتوقع متغيرًا اسمه `links`. ولتمرير هذه البيانات إلى شريط التنقل، مرّرها بوصفها متغير `locals` عند تصيير ملف القالب في `res.render()`. وسنصيّر `index.ejs` ليتضمن شريط التنقل. ولفعل ذلك، عدّل `app.js` بحيث يُعرَّف كائن `links` ويُمرَّر إلى دالة `render` التي تصيّر `index.ejs` في معالج المسار `"/"`:

```javascript
// app.js
const links = [
  { href: "/", text: "Home" },
  { href: "/about", text: "About" },
];

app.get("/", (req, res) => {
  res.render("index", { links: links });
});
```

ثم عدّل `index.ejs` الذي أنشأته سابقًا لإزالة السطر `<%= message %>` وبدلًا منه `include` لـ`navbar` مع المتغير `links` هكذا:

```ejs
<!-- index.ejs -->
<html>
  <head>
    <title>Homepage</title>
  </head>
  <body>
    <%- include('navbar', {links: links}) %>
  </body>
</html>
```

سيُدرج هذا شريط التنقل مع الروابط في `index.ejs`. شغّل خادمك وانظر! ويمكن استخدام القوالب القابلة لإعادة الاستخدام لتضمين الترويسات والتذييلات في جميع صفحاتك.

لاحظ استخدام وسم الإخراج الخام `<%-` مع `include` الذي يُستخدم لتجنب الهروب المزدوج (double-escaping) لمخرجات HTML.

لنستخدم `include` لتصيير قائمة من المتغيرات ديناميكيًا بطريقة مختلفة. في `app.js`، أضف مصفوفة `users` التالية أسفل المتغير `links` مباشرةً، ومرّرها إلى دالة `render` عند تصيير `index`:

```javascript
// app.js

const links = [
  { href: "/", text: "Home" },
  { href: "/about", text: "About" },
];

const users = ["Rose", "Cake", "Biff"];

app.get("/", (req, res) => {
  res.render("index", { links: links, users: users });
});
```

ثم أنشئ عرضًا جديدًا اسمه `user.ejs` في مجلد `views`:

```ejs
<!-- views/user.ejs -->
<li><%= user %></li>
```

ثم أضف الكتلة التالية إلى `index.ejs`:

```ejs
<!-- index.ejs -->
<ul>
  <% users.forEach((user) => { %>
    <%- include('user', {user: user}); %>
  <% }); %>
</ul>
```

إذا نجح الأمر، فستظهر Rose وCake وBiff عند تصيير `index.ejs`.

<div class="lesson-note lesson-note--tip" markdown="1">

#### المجلدات داخل مجلد views {#directories-within-the-views-folder}

لننشئ مجلدات متداخلة من ملفات قوالب EJS داخل مجلد العروض. غيّر `user.ejs` في مجلد `views` إلى `users/user.ejs`، وفي `index.ejs` غيّر المسار من `user` إلى `users/user` في كتلة `users.forEach`:

```ejs
<!-- index.ejs -->
<ul>
  <% users.forEach((user) => { %>
    <%- include('users/user', {user: user}); %>
  <% }); %>
</ul>
```

</div>

### تقديم الأصول الثابتة {#serving-static-assets}

تقديم الأصول الثابتة مع EJS يشبه الطريقة التي قدّمنا بها الأصول سابقًا عند العمل مباشرة مع HTML، إذ يمكننا إضافة ملفات خارجية إلى رأس ملف القالب باستخدام وسم `link`. والأمر الرئيسي الذي ينبغي الإشارة إليه أن التطبيق يحتاج إلى معرفة المكان الذي تُقدَّم منه الأصول. وبافتراض أن `express` مثبّت، اضبط الأسطر التالية في `app.js`:

```javascript
// app.js
const assetsPath = path.join(__dirname, "public");
app.use(express.static(assetsPath));
```

`express.static()` دالة وسيط تتيح استخدام الأصول الثابتة، ونخبرها أن تبحث عن الأصول بجعل مجلد `public` هو الجذر.

أنشئ ملف `styles.css` التالي في جذر مجلد `public`:

```css
/* public/styles.css */
body {
  color: red;
}
```

ولتقديم `styles.css` في `index.ejs`، اضبط وسم `link` التالي هكذا في الرأس:

```ejs
<!-- index.ejs -->
<head>
  <link rel="stylesheet" href="/styles.css">
</head>
```

ينبغي أن يعرض ملف `index.ejs` لديك الآن نصًا أحمر!

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اقرأ مرة أخرى [توثيق EJS](https://ejs.co/#docs) (بالإنجليزية).
1. اقرأ [مورد Express عن محركات القوالب](https://expressjs.com/en/guide/using-template-engines.html) (بالإنجليزية). يستخدم المورد Pug في أمثلته وصيغتها مختلفة، لكن المعلومات ينبغي أن تظل ملحقًا مفيدًا لهذا الدرس.
1. لنضف إلى التطبيق الذي طوّرناه في هذا الدرس! أضف عرضًا لصفحة about، ينبغي أن يُصيَّر عند المسار `/about`.
1. أنشئ قالب تذييل قابلًا لإعادة الاستخدام وصيّره في جميع مسارات التطبيق.

</div>

### مصادر إضافية {#additional-resources}

يحتوي هذا القسم على روابط مفيدة لمحتوى ذي صلة. وهو غير إلزامي، فاعتبره مكمّلًا.

- [How to Use EJS to Template Your Node.js Application](https://blog.logrocket.com/how-to-use-ejs-template-node-js-application/) (بالإنجليزية)
