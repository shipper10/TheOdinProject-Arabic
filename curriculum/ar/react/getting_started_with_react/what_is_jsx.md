### مقدمة {#introduction}

من المرجح أنك على دراية نوعًا ما بـ JSX من دروس React السابقة، وفي هذا الدرس سنشرح *ما هو*، و*لماذا* نستخدمه، و*كيف* تستخدمه في تطبيقات React الخاصة بك.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- ما هو JSX.
- الفروق بين JSX وHTML.

### ما هو JSX؟ {#what-is-jsx}

JSX امتداد لصيغة JavaScript يتيح لك كتابة ترميز يشبه HTML داخل ملف JavaScript. وليس استخدام JSX شرطًا عند كتابة مكونات React، لكنه يجعل كتابتها أكثر إيجازًا.

في جوهره، JSX سكّر صياغي (syntactic sugar) للدالة [createElement](https://react.dev/reference/react/createElement) (بالإنجليزية) في React. تنشئ هذه الدالة عنصر React، وهو كائن عادي، ولذلك يُصرَّف JSX إلى كائنات JavaScript عادية.

هنا ترى القيمة المسجّلة لعنصر JSX من نوع div يحتوي بعض النص:

![القيمة المسجّلة لعنصر JSX](https://cdn.statically.io/gh/TheOdinProject/curriculum/1100fab7884b195379664e41b62dfa95588f3a15/react/getting_started_with_react/what_is_jsx/imgs/00.png)

### لماذا نستخدم JSX؟ {#why-do-we-use-jsx}

في معظم الأحيان في التطبيقات يكون منطق العرض والترميز مترابطين بطبيعتهما، لكننا عادةً نفصل بينهما بوضع المنطق والترميز في ملفات منفصلة. ويتيح JSX لـ React فصل المسؤوليات بجعل كلٍّ من منطق العرض والمحتوى في المكان نفسه (مكوّن).

وإضافةً إلى ذلك، فهو طريقة أكثر بداهة وبصرية للعمل مع واجهة المستخدم داخل شيفرتك، ويتيح لـ React إظهار رسائل خطأ وتحذير أكثر فائدة.

### قواعد JSX {#rules-of-jsx}

لو أخذتَ شيفرة HTML صالحة ونسختها مباشرةً إلى مكوّن React، فلن تعمل. ويعود ذلك إلى بعض القواعد التي يطبّقها JSX ولا وجود لها في HTML.

1. أرجِع عنصرًا جذريًا واحدًا.

   إذا أردتَ إرجاع عدة عناصر في مكوّن، فيمكنك ذلك بتغليفها في وسم أب. ويمكن أن يكون هذا `<div>`، أو، إن كنتَ لا تريد أن تكون للعناصر حاوية، فيمكنك استخدام [جزء React (fragment)](https://react.dev/reference/react/Fragment) (بالإنجليزية)، هكذا: `<>Children</>`

   صحيح:

   ```jsx
   function App() {
     // Could replace <></> with <div></div>
     return (
       <>
         <h1>Example h1</h1>
         <h2>Example h2</h2>
       </>
     );
   }
    ```

   خطأ:

   ```jsx
   function App() {
     return (
       <h1>Example h1</h1>
       <h2>Example h2</h2>
     );
   }
   ```

1. أغلِق جميع الوسوم.

   في HTML، كثير من الوسوم ذاتية الإغلاق وذاتية التغليف. أما في JSX فيجب أن نغلق هذه الوسوم ونغلّفها صراحةً.

   فيصبح `<input>` هكذا `<input />`، ويصبح `<li>` هكذا `<li></li>`

   صحيح:

   ```jsx
   function App() {
     return (
       <>
         <input />
         <li></li>
       </>
     );
    }
   ```

   خطأ:

   ```jsx
   function App() {
     return (
       <>
         <input>
         <li>
       </>
     );
   }
   ```

1. اكتب **معظم** الأشياء بنمط camelCase.

   يتحول JSX إلى JavaScript، وتصبح سمات العناصر مفاتيح لكائنات JavaScript، لذا لا يمكنك استخدام الشرطات أو الكلمات المحجوزة مثل `class`. ولهذا السبب تُكتب كثير من سمات HTML بنمط camelCase. فبدلًا من `stroke-width` ستستخدم `strokeWidth`، وبدلًا من `class` ستستخدم `className`.

   صحيح:

   ```jsx
   function App() {
     return (
     <div className="container">
       <svg>
         <circle cx="25" cy="75" r="20" stroke="green" strokeWidth="2" />
       </svg>
     </div>
     );
   }
   ```

   خطأ:

   ```jsx
   function App() {
     return (
       <div class="container">
         <svg>
           <circle cx="25" cy="75" r="20" stroke="green" stroke-width="2" />
         </svg>
       </div>
     );
   }
   ```

### تحويل HTML إلى JSX {#converting-html-to-jsx}

الآن وقد غطينا قواعد JSX، سنمر بتحويل قطعة من HTML إلى JSX.

```jsx
<h1>Test title</h1>
<svg>
  <circle cx="25" cy="75" r="20" stroke="green" stroke-width="2" />
</svg>
<form>
  <input type="text">
</form>
```

إذا حاولتَ إرجاع هذا من مكوّن React فستحصل على أخطاء كثيرة، لذا سنصلح ذلك!

 احرص على المتابعة مع هذا المثال في بيئتك المحلية. أو يمكنك الذهاب إلى [react.new](https://react.new/) (بالإنجليزية) للحصول على بيئة React سريعة تعمل في متصفحك.

أول مشكلة نواجهها أن هذا لا يرجع عنصرًا جذريًا واحدًا، فلنمنحه حاوية.

```jsx
<div>
  <h1>Test title</h1>
  <svg>
    <circle cx="25" cy="75" r="20" stroke="green" stroke-width="2" />
  </svg>
  <form>
    <input type="text">
  </form>
</div>
```

ينبغي أن ترى ظهور خطأ آخر الآن بعد أن أصلحنا الخطأ الأول. ولا يعني هذا أننا تسببنا في الخطأ بتغييراتنا السابقة، بل فقط أن React لم تكن تُظهر هذا الخطأ بعد.

والآن ننتقل إلى المشكلة الثانية، وهي أننا لم نغلق وسم `<input>`.

```jsx
<div>
  <h1>Test title</h1>
  <svg>
    <circle cx="25" cy="75" r="20" stroke="green" stroke-width="2" />
  </svg>
  <form>
    <input type="text" />
  </form>
</div>
```

إذا كنتَ تتابع معنا، فستتوقف عند هذه النقطة عن رؤية خطأ معروض على الشاشة، وسيظهر هذه المرة في وحدة التحكم (console).

المشكلة الأخيرة أننا لم نكتب سماتنا بنمط camelCase، وبالتالي نستخدم خصائص DOM غير صالحة في JSX، وتحديدًا `stroke-width`.

```jsx
<div>
  <h1>Test title</h1>
  <svg>
    <circle cx="25" cy="75" r="20" stroke="green" strokeWidth="2" />
  </svg>
  <form>
    <input type="text" />
  </form>
</div>
```

بعد أن طبّقنا جميع الإصلاحات على الأخطاء التي أعطتنا إياها React، أصبحت هذه شيفرة JSX كاملة يمكن استخدامها في مكوّن React دون أي مشكلات.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

في الدروس التالية ستقضي بعض الوقت في قراءة توثيق React. وسيكون لمعظمها مهام صغيرة في النهاية لاختبار ما قرأتَه. لن نذكرها صراحةً في كل مرة، لكن احرص على تنفيذها. فالممارسة تصنع الإتقان!

1. اقرأ صفحة [Writing Markup with JSX](https://react.dev/learn/writing-markup-with-jsx) (بالإنجليزية) في توثيق React لمراجعة المحتوى الذي غطيناه هنا.

1. اقرأ صفحة [JavaScript in JSX](https://react.dev/learn/javascript-in-jsx-with-curly-braces) (بالإنجليزية) في توثيق React لتتعرف على كتابة منطق JavaScript والإشارة إلى القيم الديناميكية داخل ترميزك.

</div>
