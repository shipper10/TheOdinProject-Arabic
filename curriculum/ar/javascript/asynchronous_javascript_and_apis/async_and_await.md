### مقدمة {#introduction}

قد يصعب تتبّع الشيفرة غير المتزامنة حين يكون فيها كثير مما يجري. و`async` و`await` كلمتان مفتاحيتان يمكنهما أن تساعدا على جعل الشيفرة غير المتزامنة تُقرأ كأنها شيفرة متزامنة. وهذا يساعد الشيفرة على أن تبدو أنظف مع الحفاظ على مزايا الشيفرة غير المتزامنة.

فمثلًا، كتلتا الشيفرة أدناه تفعلان الشيء نفسه تمامًا. فكلتاهما تجلب معلومات من خادم وتعالجها وتعيد وعدًا (promise).

```javascript
function getPersonsInfo(name) {
  return server.getPeople().then(people => {
    return people.find(person => { return person.name === name });
  });
}
```

```javascript
async function getPersonsInfo(name) {
  const people = await server.getPeople();
  const person = people.find(person => { return person.name === name });
  return person;
}
```

يبدو المثال الثاني أشبه بكثير بنوع الدوال التي اعتدتَ كتابتها. لكن، هل لاحظتَ الكلمة المفتاحية `async` قبل تصريح الدالة؟ وماذا عن الكلمة المفتاحية `await` قبل `server.getPeople()`؟

إذا أردتَ تجربة تشغيل هاتين الدالتين بنفسك، فالصق كتلة الشيفرة التالية التي تمثّل خادمًا قبل تعريفَي الدالتين. وكيفية عمل هذا "الخادم" ليست مهمة وهي مجرد تجريد. والهدف هنا أن ترى أن الدالتين تتصرفان بالطريقة نفسها تمامًا وتعيدان وعدًا.

```javascript
const server = {
  people: [
    {
      name: "Odin",
      age: 20,
    },
    {
      name: "Thor",
      age: 35,
    },
    {
      name: "Freyja",
      age: 29,
    },
  ],

  getPeople() {
    return new Promise((resolve, reject) => {
      // Simulating a delayed network call to the server
      setTimeout(() => {
        resolve(this.people);
      }, 2000);
    });
  },
};
```

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- شرح كيف تصرّح عن دالة `async`.
- شرح ما تفعله الكلمة المفتاحية `async`.
- شرح ما تفعله الكلمة المفتاحية `await`.
- شرح ما تعيده دالة `async`.
- شرح ما يحدث حين يُطلَق خطأ داخل دالة `async`.
- شرح كيف يمكنك معالجة الأخطاء داخل دالة `async`.

### الكلمة المفتاحية async {#the-async-keyword}

الكلمة المفتاحية `async` هي ما يُعلم محرك JavaScript بأنك تصرّح عن دالة غير متزامنة. وهي مطلوبة لاستخدام `await` داخل أي دالة. وحين تُعرَّف الدالة بـ`async` فإنها تعيد وعدًا تلقائيًا؛ فالإعادة (return) في دالة `async` تماثل حل الوعد (resolve). وبالمثل، فإن إطلاق خطأ سيرفض الوعد (reject).

ومن الأمور المهمة لفهمها أن دوال `async` مجرد سكّر نحوي (syntactical sugar) لـ`promises`.

ويمكن أيضًا استخدام الكلمة المفتاحية `async` مع أي من طرائق إنشاء الدوال. وبعبارة أخرى: يصح استخدام دالة `async` في أي مكان يمكنك فيه استخدام دالة عادية. سترى أدناه بعض الأمثلة التي قد لا تكون بديهية. وإن لم تفهمها، فارجع وألقِ نظرة عليها بعد أن تنتهي من المهام.

```javascript
const yourAsyncFunction = async () => {
  // do something asynchronously and return a promise
  return result;
}
```

```javascript
anArray.forEach(async item => {
  // do something asynchronously for each item in 'anArray'
  // one could also use .map here to return an array of promises to use with 'Promise.all()'
});
```

```javascript
server.getPeople().then(async people => {
  people.forEach(person => {
    // do something asynchronously for each person
  });
});
```

### الكلمة المفتاحية await {#the-await-keyword}

تفعل `await` ما يلي: تخبر JavaScript بأن تنتظر انتهاء إجراء غير متزامن قبل مواصلة الدالة. فهي كأنها كلمة مفتاحية بمعنى "توقف مؤقتًا حتى الانتهاء". وتُستخدم الكلمة المفتاحية `await` للحصول على قيمة من دالة حيث كنت تستخدم عادةً `.then()`. فبدلًا من استدعاء `.then()` بعد الدالة غير المتزامنة، ستسند النتيجة إلى متغير باستخدام `await`. ثم يمكنك استخدام النتيجة في شيفرتك كما تفعل في شيفرتك المتزامنة.

### معالجة الأخطاء {#error-handling}

معالجة الأخطاء في دوال `async` سهلة جدًا. فالوعود لها الدالة `.catch()` لمعالجة الوعود المرفوضة، وبما أن دوال async تعيد وعدًا فقط، يمكنك استدعاء الدالة وإلحاق الدالة `.catch()` في نهايتها.

```javascript
asyncFunctionCall().catch(err => {
  console.error(err)
});
```

لكن هناك طريقة أخرى: عبارة [try...catch](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/try...catch) (بالإنجليزية) العظيمة! فإذا أردتَ معالجة الخطأ مباشرةً داخل الدالة غير المتزامنة، فيمكنك استخدام `try...catch` مع صيغة `async/await`. وإذا أطلقت JavaScript خطأً في كتلة `try`، فستعمل شيفرة كتلة `catch` بدلًا من ذلك (ويمكن استخدام هذا أيضًا مع الشيفرة المتزامنة).

```javascript
async function getPersonsInfo(name) {
  try {
    const people = await server.getPeople();
    const person = people.find(person => { return person.name === name });
    return person;
  } catch (error) {
    // Handle the error any way you'd like
  }
}
```

قد يبدو فعل هذا فوضويًا، لكنه طريقة سهلة جدًا لمعالجة الأخطاء دون إلحاق `.catch()` بعد استدعاءات الدوال. وكيفية معالجتك للأخطاء متروكة لك، والطريقة التي تستخدمها ينبغي أن تحددها طريقة كتابة شيفرتك. وستكوّن إحساسًا بما ينبغي فعله مع الوقت. وستساعدك المهام أيضًا على فهم كيفية معالجة أخطائك.

### تدريب {#practice}

هل تتذكر مشروع التدريب على واجهة Giphy البرمجية؟ (إن لم تتذكره، فينبغي أن ترجع وتكمل درس الواجهات البرمجية). سنحوّل الشيفرة المعتمدة على الوعود إلى شيفرة متوافقة مع `async/await`. وهذه مراجعة للشيفرة التي نبدأ بها:

```javascript
<script>
  const img = document.querySelector('img');
  fetch('https://api.giphy.com/v1/gifs/random?api_key=YOUR_KEY_HERE&tag=cats')
    .then(function(response) {
      return response.json();
    })
    .then(function(response) {
      img.src = response.data.images.original.url;
    })
    .catch(function (error) {
      console.error(error);
    });
</script>
```

بما أن `await` لا تعمل في المستوى الأعلى من سكربت ليس وحدة (module)، فسيتعين علينا إنشاء دالة `async` تغلّف استدعاءنا لواجهة Giphy.

```javascript
<script>
  const img = document.querySelector('img');

  async function getCats() {
    fetch('https://api.giphy.com/v1/gifs/random?api_key=YOUR_KEY_HERE&tag=cats')
      .then(function(response) {
        return response.json();
      })
      .then(function(response) {
        img.src = response.data.images.original.url;
      })
      .catch(function(error) {
        console.error(error);
      });
  }
</script>
```

الآن بعد أن أصبحت لدينا دالة غير متزامنة، يمكننا البدء في إعادة الهيكلة (refactoring) من استخدام الوعود إلى استخدام `await`:

```javascript
<script>
  const img = document.querySelector('img');

  async function getCats() {
    const response = await fetch('https://api.giphy.com/v1/gifs/random?api_key=YOUR_KEY_HERE&tag=cats');
    response.json().then(function(response) {
      img.src = response.data.images.original.url;
    }).catch(function(error) {
      console.error(error);
    });
  }
</script>
```

بما أن `response` ما زال هو الكائن نفسه الذي مررناه إلى كتلة `.then()` في البداية، فما زلنا بحاجة إلى استخدام الدالة `.json()`، التي تعيد بدورها وعدًا. ولأن `.json()` تعيد وعدًا، يمكننا استخدام `await` لإسناد الاستجابة إلى متغير.

```javascript
<script>
  const img = document.querySelector('img');

  async function getCats() {
    const response = await fetch('https://api.giphy.com/v1/gifs/random?api_key=YOUR_KEY_HERE&tag=cats');
    const catData = await response.json();
    img.src = catData.data.images.original.url;
  }
</script>
```

وفيما يخص معالجة الأخطاء، بدلًا من ربط الدالة `.catch()` سنحتاج إلى عبارة `try...catch`. فنغلّف الشيفرة العادية في كتلة `try` ثم نستخدم كتلة `catch` لجزء معالجة الخطأ.

```javascript
<script>
  const img = document.querySelector('img');

  async function getCats() {
    try {
      const response = await fetch('https://api.giphy.com/v1/gifs/random?api_key=YOUR_KEY_HERE&tag=cats');
      const catData = await response.json();
      img.src = catData.data.images.original.url;
    } catch (error) {
      console.error(error);
    }
  }
</script>
```

ولاستخدام هذه الدالة، نحتاج فقط إلى استدعائها بـ`getCats()` في شيفرتنا.

```javascript
<script>
  const img = document.querySelector('img');

  async function getCats() {
    try {
      const response = await fetch('https://api.giphy.com/v1/gifs/random?api_key=YOUR_KEY_HERE&tag=cats');
      const catData = await response.json();
      img.src = catData.data.images.original.url;
    } catch (error) {
      console.error(error);
    }
  }
  getCats();
</script>
```

ستتصرف هذه الشيفرة تمامًا مثل الشيفرة من الدرس الأخير؛ إنها فقط تبدو مختلفة قليلًا بعد إعادة الهيكلة. و`async/await` أداتان مفيدتان جدًا حين يتعلق الأمر بتنظيف شيفرة JavaScript غير المتزامنة. ومن المهم أن تتذكر أن `async/await` مجرد وعود مكتوبة بطريقة مختلفة. أنجز المهام أدناه، وتعمّق أكثر في فهم `async/await`.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اقرأ [مقالة Async and Await](https://javascript.info/async-await) (بالإنجليزية) هذه لمقدمة قوية عن async/await. وفي [مقالة أمثلة Async and Await](https://codeburst.io/javascript-es-2017-learn-async-await-by-example-48acc58bad65) (بالإنجليزية) هذه أيضًا أمثلة جيدة على استخدامها.
1. شاهد [فيديو Async and Await من Wes Bos](https://www.youtube.com/watch?v=9YkUCxvaLEk) (بالإنجليزية) هذا للحصول على نظرة عامة جيدة عن async/await وغرضها، مع حيلة خاصة.

</div>
