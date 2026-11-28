### مقدمة {#introduction}

تهانينا على وصولك إلى أحد الدروس الأخيرة في الأساسيات! لقد تعلّمتَ حتى الآن الكثير من أساسيات JavaScript. وفي هذا الدرس ستتعلّم عن الكائنات (objects) - وهي مجموعة من أزواج المفتاح والقيمة (key-value) - إضافة إلى بعض دوال المصفوفات الأقوى والأكثر استخدامًا.

وقبل أن تدرك، ستكون قد كوّنت فهمًا أفضل لمدى قوة الكائنات والمصفوفات وكيف يمكن أن يكون كلاهما جزءًا لا غنى عنه من عدّة JavaScript لديك!

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- إنشاء الكائنات.
- الوصول إلى خصائص الكائنات.
- استخدام عدة عوامل للكائنات.
- فهم الفروق بين أنواع البيانات الكائنية وأنواع البيانات الأولية (primitive).

### الكائنات {#objects}

الكائنات جزء *مهم جدًا* من لغة JavaScript، ورغم أنك تستطيع في معظم الأحيان إنجاز المهام البسيطة وحتى المتوسطة دون الانشغال بها، فإن أي مشروع حقيقي ستحاول إنجازه سيتضمن كائنات. وقد تتعمّق استخدامات الكائنات في JavaScript بسرعة نسبيًا، لذلك سنكتفي في الوقت الحالي بتغطية الأساسيات. وسيكون هناك تعمّق لاحقًا.

1. هذا [المقال عن الكائنات](https://javascript.info/object) من JavaScript.info (بالإنجليزية) هو أفضل مكان للبدء. لا يلزمك حل التمارين الموجودة في نهاية الصفحة.
1. تابع [درس MDN "JavaScript object basics"](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Objects/Basics) (بالإنجليزية) واكتب الشيفرة معه. تخطَّ قسم "Introducing constructors"، لأنه موضوع أكثر تقدمًا سنصل إليه لاحقًا في المنهج.

### الفروق بين الكائنات والأنواع الأولية {#differences-between-objects-and-primitives}

تعلّمتَ في وقت سابق من المنهج عن [أنواع البيانات الأولية](https://www.theodinproject.com/lessons/foundations-data-types-and-conditionals). والآن رأيتَ أيضًا نوع بيانات الكائن، الذي يشمل ولا يقتصر على الكائنات ({key: value}) والمصفوفات والدوال. والفرق الرئيس بين النوعين أن الأنواع الأولية لا تحتوي إلا على شيء واحد (نص أو عدد وغيرهما). أما أنواع بيانات الكائنات فتُستخدم لتخزين مجموعة من البيانات وكيانات أكثر تعقيدًا.

وإلى جانب الفروق الشكلية، هناك أيضًا فروق تقنية تؤثر في كيفية استخدامنا لكل نوع من البيانات. فحين تعرّف متغيرًا أوليًا، فإنه يحتوي على نسخة من المعلومات المُعطاة له:

```javascript
let data = 42;
// dataCopy will store a copy of what data contains, so a copy of 42
let dataCopy = data;

// which means that making changes to dataCopy won't affect data
dataCopy = 43;

console.log(data); // 42
console.log(dataCopy); // 43
```

أما حين تعرّف متغير كائن، فإنه يحتوي على *مرجع* (reference) إلى الكائن المُعطى له:

```javascript
// obj contains a reference to the object we defined on the right side
const obj = { data: 42 };
// objCopy will contain a reference to the object referenced by obj
const objCopy = obj;

// making changes to objCopy will make changes to the object that it refers to
objCopy.data = 43;

console.log(obj); // { data: 43 }
console.log(objCopy); // { data: 43 }
```

هذا السلوك ليس جديدًا عليك. ففي مشروعك الأخير أجريتَ تغييرات على خلايا شبكة Etch-A-Sketch باستخدام المراجع. لنأخذ هذا المقتطف من الشيفرة مثالًا:

```javascript
const element = document.querySelector("#container");
element.style.backgroundColor = "red";
```

نحن نعدّل (mutating) المتغير الذي صرّحنا عنه (`element`)، ومع ذلك تؤثر التغييرات في العقدة المقابلة في DOM. لماذا يحدث ذلك؟ العقدة (node) التي لدينا في شيفرتنا هي **مرجع** إلى العقدة نفسها التي يستخدمها DOM لدينا. ولو لم يكن `element` مرجعًا، بل نسخة من العقدة نفسها (كما تتصرف أنواع البيانات الأولية)، لما كان لتعديله **أي** أثر لأن التغييرات ستؤثر في النسخة فقط، لا في الأصل.

ينبغي أيضًا أن نضع هذا السلوك في الحسبان عندما نمرّر وسائط إلى دالة. لنأخذ الدالتين التاليتين مثالًا:

```javascript
function increaseCounterObject(objectCounter) {
  objectCounter.counter += 1;
}

function increaseCounterPrimitive(primitiveCounter) {
  primitiveCounter += 1;
}

const object = { counter: 0 };
let primitive = 0;

increaseCounterObject(object);
increaseCounterPrimitive(primitive);
```

خذ لحظة وخمّن ما الذي سيحدث لـ `object` وما الذي سيحدث لـ `primitive` بعد أن نستدعي الدالتين.

إذا أجبتَ بأن عدّاد الكائن سيزيد بمقدار 1، وأن العدّاد الأولي لن يتغير، فإجابتك صحيحة. تذكّر أن المعامل `objectCounter` يحتوي على *مرجع* إلى الكائن نفسه الذي يشير إليه المتغير `object` الذي مررناه إليه، بينما يحتوي `primitiveCounter` على نسخة من القيمة الأولية فقط.

<div class="lesson-note" markdown="1">

#### إعادة إسناد متغيرات أنواع بيانات الكائنات {#reassigning-object-data-type-variables}

عندما نعدّل كائنًا تشير إليه عدة متغيرات، فسيظهر التغيير عبر جميع هذه المتغيرات، لأنها كلها تشير إلى الكائن نفسه. لكن إعادة إسناد أحد هذه المتغيرات إلى كائن جديد لن يعيد إسناد المتغيرات الأخرى أيضًا. فمثلًا:

```javascript
let animal = { species: "dog" };
let dog = animal;

// reassigning animal variable with a completely new object
animal = { species: "cat" };

console.log(animal); // { species: "cat" }
console.log(dog); // { species: "dog" }
```

</div>

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. الآن وقد تعرّفت على الكائنات، ارجع إلى [تمارين دوال المصفوفات](https://javascript.info/array-methods#tasks) (بالإنجليزية) في نهاية مقال دوال المصفوفات من JavaScript.info الذي قرأته قبل بضعة دروس. أنجز التمارين التالية فقط:
   - `Map to names`
   - `Map to objects`
   - `Sort users by age`
   - `Get average age`
   - `Create keyed object from array`
1. مزيد من التدريب على الكائنات (داخل المصفوفات!). انسخ (fork) واستنسخ (clone) [مستودع JavaScript30](https://github.com/wesbos/JavaScript30) لـ Wes Bos. ولكي تتابع هذين التمرينين المصوّرين، ستحتاج إلى فتح الملف `index-START.html`.
    - [04 - Array Cardio Day 1](https://www.youtube.com/watch?v=HB1ZC7czKRs)
    - [07 - Array Cardio Day 2](https://www.youtube.com/watch?v=QNmRfyNg1lw)
1. انتقل إلى [مجلد `foundations/object_basics` في مستودع تمارين JavaScript](https://github.com/TheOdinProject/javascript-exercises/tree/main/foundations/object_basics). راجع ملف README الخاص بكل تمرين قبل إنجاز التمارين التالية بالترتيب (وكتذكير، يمكنك دائمًا الاطلاع على [ملف README الخاص بالمستودع نفسه](https://github.com/TheOdinProject/javascript-exercises#how-to-use-these-exercises "JavaScript exercises repo README") للحصول على تعليمات عامة):
   - `01_calculator`
   - `02_palindromes`
   - `03_fibonacci`
   - `04_getTheTitles`
   - `05_findTheOldest`

   ملاحظة: يمكنك إيجاد حلول هذه التمارين في المجلد `solution` داخل كل تمرين.

إذا شعرتَ بأنك مرهَق أو عالق، فلا تخشَ الرجوع للمراجعة أو طلب المساعدة في [خادم Discord الخاص بـ TOP](https://discord.gg/fbFCkYabZB)!

</div>
