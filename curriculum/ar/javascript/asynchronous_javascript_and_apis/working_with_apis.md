### مقدمة {#introduction}

من أقوى ما يستطيع مطوّر الويب فعله جلب البيانات من خادم وعرضها بطريقة إبداعية في موقعه. وفي حالات كثيرة يوجد الخادم حصرًا لذلك الموقع المحدد. فقد يحتوي الخادم على مقالات مدونة أو بيانات مستخدمين أو أعلى النتائج في لعبة أو أي شيء آخر. وفي حالات أخرى يكون الخادم خدمة مفتوحة تقدّم البيانات لأي شخص يريد استخدامها (مثل بيانات الطقس أو أسعار الأسهم). وفي الحالتين، تكون طرائق الوصول إلى تلك البيانات ثم استخدامها واحدة في الأساس.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- ما هي الواجهات البرمجية (APIs).
- كيف يعمل الوصول إلى واجهة برمجية.
- كيف تجلب البيانات من واجهة برمجية وتستخرجها.

### الواجهات البرمجية (APIs) {#apis}

الخوادم التي تُنشأ لتوفير وظائف وتقديم بيانات للاستخدام الخارجي (في المواقع أو التطبيقات) تفعل ذلك غالبًا عبر [واجهات برمجة التطبيقات (Application Programming Interfaces - APIs)](https://www.youtube.com/watch?v=s7wmiS2mSXY) (بالإنجليزية).

هناك طرائق متعددة لطلب البيانات من واجهة برمجية، لكنها كلها تفعل الشيء نفسه في الأساس. ففي الغالب يُوصَل إلى الواجهات البرمجية عبر عناوين URL، وتتغير تفاصيل كيفية الاستعلام من هذه العناوين بحسب الخدمة المحددة التي تستخدمها. فمثلًا، لدى [GIPHY](https://giphy.com/) واجهة برمجية لصور GIF. ويمكنك الاطلاع على [توثيق واجهة GIPHY البرمجية](https://developers.giphy.com/docs/api/) (بالإنجليزية) لمعلومات استخدام أكثر تحديدًا. ولجلب صورة GIF عشوائية لقطة من واجهة GIPHY البرمجية، يمكنك تمرير استعلامات بحث في عنوان URL هكذا:

```text
https://api.giphy.com/v1/gifs/random?rating=g&tag=cats
```

الصق عنوان URL أعلاه في متصفحك (سننتظرك).

على الأرجح ستحصل على استجابة خطأ HTTP كهذه:

```json
{
  "data": [],
  "meta": {
    "status": 401,
    "msg": "Unauthorized",
    "response_id": ""
  }
}
```

وهذا يقودنا إلى نقطة أخرى عن كثير من الواجهات البرمجية: المفاتيح.

### مفاتيح API {#api-keys}

في حالات كثيرة، سيتعين عليك إنشاء حساب وطلب "مفتاح API" من خدمة الواجهة البرمجية قبل محاولة جلب البيانات من نقاط نهايتها (endpoints، وهي عناوين URL محددة تستخدمها للوصول إلى وظيفة أو بيانات معينة داخل الواجهة البرمجية). وبعد الحصول عليه، يتعين عادةً تضمين مفتاح API مع كل طلب بيانات بطريقة ما. ومع GIPHY يكون ذلك بوصفه معاملًا في سلسلة الاستعلام (query string):

```text
https://api.giphy.com/v1/gifs/random?rating=g&tag=cats&api_key=8472697968737880827974696784
```

وكما يمكنك أن تتخيل، مفتاح API عشوائي وفريد لك. وبناءً على ذلك، تستطيع خدمات مثل GIPHY ربط مفتاح API الخاص بك بطلباتك لبياناتها، بما في ذلك ما تطلبه وعدد مرات طلبك له.

إن إصدار مفاتيح API يتيح لخدمة الواجهة البرمجية تتبع إساءة استخدام أنظمتها وبياناتها بصورة أفضل. وإضافةً إلى ذلك، يمكن أن يكون أيضًا وسيلة لتلك الخدمات لتخفيف تكاليف التشغيل واسترداد جزء منها. ففي النهاية، تشغيل الخوادم يكلف مالًا والواجهات البرمجية ليست استثناءً! فمع أن طلبًا واحدًا إلى واجهة برمجية قد يكلف جزءًا من السنت، تخيّل استخدام تلك الواجهة لإنشاء تطبيق صور مذهل يُستخدم حول العالم... فقد يصل بسهولة آلاف الأشخاص إلى تلك البيانات في كل دقيقة! وقد تتضخم تكلفة التعامل مع تلك الحركة بسرعة إلى مبالغ كبيرة لخدمة الواجهة البرمجية.

ولذلك سترى أن كثيرًا من خدمات الواجهات البرمجية توفر مستويات مدفوعة تأتي مع القدرة على إجراء طلبات أكثر تكرارًا، أو توفر الوصول إلى معلومات أكثر غير متاحة في المستويات الأدنى. فمثلًا، لدى واجهة GIPHY البرمجية نسخة مجانية تتيح 100 استدعاء (أي طلب) في الساعة. وفي المقابل، توفر نسخة الإنتاج استدعاءات غير محدودة بموجب اتفاقية تسعير مخصصة. لذا إذا نجح تطبيقك واحتاج إلى ميزات إضافية، فعلى الأرجح ستحتاج إلى الدفع للحصول على حساب أفضل.

<div class="lesson-note lesson-note--warning" markdown="1">

#### الإسناد في الواجهات البرمجية (API attribution) {#api-attribution}

في حالات كثيرة، ستتطلب الواجهات البرمجية شكلًا من أشكال الإسناد (attribution) عند استخدامها في التطبيقات، خصوصًا تلك التي تتيح الاستخدام المجاني. وتُفصَّل تعليمات الإسناد عادةً في توثيقها بطريقة ما إن كانت مطلوبة. فمثلًا، يتضمن [إسناد واجهة GIPHY البرمجية](https://developers.giphy.com/docs/api/#quick-start-guide) (بالإنجليزية) عرض عبارة "Powered By GIPHY" أينما استُخدمت الواجهة البرمجية.

</div>

ولأن مفتاح API هو **مفتاحك** إلى هذه الخدمات والبيانات، فإن تأمينه عادة مهمة، خصوصًا إذا كنتَ تستخدم مستوى مدفوعًا. فهناك كثير من الروبوتات (bots) التي تمسح مستودعات GitHub بحثًا حصريًا عن مفاتيح API المكتوبة يدويًا/غير المؤمنة، [مما يتيح لجهات سيئة بعد ذلك الوصول إلى الخدمات والبيانات التي دفعتَ ثمنها واستخدامها](https://web.archive.org/web/20150102022540/http://www.devfactor.net/2014/12/30/2375-amazon-mistake/) (بالإنجليزية). وفي الواقع، ربما لاحظ القراء الأكثر دقة مشكلة في العرض التوضيحي أعلاه: مفتاح API موجود هناك في طلب URL. وبما أن عنوان URL سيُرسَل من العميل (المتصفح)، فلن يتطلب الأمر الكثير من متتبع حركة الإنترنت (sniffer) لالتقاط مفتاح API، فضلًا عن شخص ينظر من فوق كتفك!

لكن في هذه المرحلة من المنهج، تكاد هذه النقطة تكون غير ذات أهمية. ففي النهاية نحن نستفيد من وصول مجاني إلى الواجهات البرمجية، ومعظم تطبيقاتنا لن يستخدمها إلا نحن والأشخاص الذين يطلعون على معارض أعمالنا. فقط دوّن في ذهنك القيود الشديدة لاستخدام مفاتيح API كما عُرض أعلاه في الوقت الحالي. فتأمين مفاتيح API يتطلب التعامل مع الأمور من جهة الخادم (server-side)، ونحن هنا نركّز فقط على مفاهيم الواجهة الأمامية. وإذا كنتَ في مسار Full Stack JavaScript، فستُغطى الواجهة الخلفية لاحقًا في المنهج.

نعود إلى GIPHY. [أنشئ حسابًا مجانيًا في GIPHY](https://giphy.com/join) (بالإنجليزية) ثم توجه إلى [لوحة مطوّري GIPHY](https://developers.giphy.com/dashboard/) (بالإنجليزية) للحصول على مفتاح API. وبعد حصولك على مفتاحك، جرّب الطلب السابق مرة أخرى لكن مع تمرير مفتاحك في معامل سلسلة الاستعلام `api_key`. ونأمل أن ترى استجابة سليمة، شيئًا كهذا (وقد اختصرناها):

```json
{
  "data": {
    "type": "gif",
    "id": "LgKYWVyOtjtHgJlXhE",
    "url": "https://giphy.com/gifs/night-led3an-led3-LgKYWVyOtjtHgJlXhE",
    "slug": "night-led3an-led3-LgKYWVyOtjtHgJlXhE",
    "bitly_gif_url": "https://gph.is/g/aKPMvql",
    "bitly_url": "https://gph.is/g/aKPMvql",
    "embed_url": "https://giphy.com/embed/LgKYWVyOtjtHgJlXhE",
    "username": "led3an",
    "source": "",
    "title": "You And Me Love GIF",
    "rating": "g",
    "content_url": "",
    "source_tld": "",
    "source_post_url": "",
    "is_sticker": 0,
    "import_datetime": "2026-09-18 05:04:13",
    "trending_datetime": "0000-00-00 00:00:00",
    "images": {
      "original": {
        "height": "450",
        "width": "450",
        "size": "6631786",
        "url": "https://media0.giphy.com/media/v1.Y2lkPTRhYzNiM2FhZGEycnB5d2lxM2pmZW83eHZhMzNxejE4a3FobHd3bG13bHF2eXhoNCZlcD12MV9naWZzX3JhbmRvbSZjdD1n/LgKYWVyOtjtHgJlXhE/giphy.gif",
        "mp4_size": "405600",
        "mp4": "https://media0.giphy.com/media/v1.Y2lkPTRhYzNiM2FhZGEycnB5d2lxM2pmZW83eHZhMzNxejE4a3FobHd3bG13bHF2eXhoNCZlcD12MV9naWZzX3JhbmRvbSZjdD1n/LgKYWVyOtjtHgJlXhE/giphy.mp4",
        "webp_size": "1329736",
        "webp": "https://media0.giphy.com/media/v1.Y2lkPTRhYzNiM2FhZGEycnB5d2lxM2pmZW83eHZhMzNxejE4a3FobHd3bG13bHF2eXhoNCZlcD12MV9naWZzX3JhbmRvbSZjdD1n/LgKYWVyOtjtHgJlXhE/giphy.webp",
        "frames": "65",
        "hash": "6ebcf82d860832b690c6bb00e946c23e"
      },
// and more ...
```

تهانينا على إجراء أول طلب API لك!

### جلب البيانات {#fetching-data}

إذن كيف نحصل فعليًا على البيانات من واجهة برمجية إلى شيفرتنا؟

قبل بضع سنوات كانت الطريقة الرئيسية للوصول إلى بيانات الواجهات البرمجية في شيفرتك هي استخدام `XMLHttpRequest`. وما زالت هذه الدالة تعمل في كل المتصفحات، لكنها للأسف ليست لطيفة الاستخدام بصورة خاصة. وتبدو صيغتها شيئًا كهذا:

```javascript
// Just getting XHR is a mess!
if (window.XMLHttpRequest) { // Mozilla, Safari, ...
  request = new XMLHttpRequest();
} else if (window.ActiveXObject) { // IE
  try {
    request = new ActiveXObject('Msxml2.XMLHTTP');
  } catch (Msxml2Error) {
    try {
      request = new ActiveXObject('Microsoft.XMLHTTP');
    } catch (MicrosoftError) {

    }
  }
}

// Open, send.
request.open('GET', 'https://url.com/some/url', true);
request.send(null);
```

آه. كان ذلك مؤلمًا.

وقد بدأ المطورون، وهم يشعرون بألم اضطرارهم إلى كتابة هذه الأمور، في كتابة مكتبات خارجية تتولى ذلك وتجعل الاستخدام أسهل بكثير. ومن المكتبات الأكثر شيوعًا [axios](https://github.com/mzabriskie/axios) و[superagent](https://github.com/visionmedia/superagent)، ولكلتيهما نقاط قوتها وضعفها.

أما اليوم، فلدى متصفحات الويب دالة أصلية أبسط لإجراء طلبات HTTP، وهي التي سنستخدمها ونلتزم بها في الوقت الحالي. تعرّف على `fetch`:

```javascript
// URL (required), options (optional)
fetch('https://url.com/some/url')
  .then(function(response) {
    // Successful response :)
  })
  .catch(function(err) {
    // Error :(
  });
```

إن كنتَ قد نسيتَ، فمرّر إلى الأعلى وانظر كيف ستستخدم XHR لفعل الشيء نفسه. وبينما تُعجب بمدى جمال تلك الشيفرة ونظافتها، لاحظ الدالتين `.then()` و`.catch()` هناك. هل تتذكر ما هما؟ (الوعود! PROMISES!)

لنستعرض مثالًا باستخدام fetch مع واجهة GIPHY البرمجية لعرض صورة GIF عشوائية في صفحة ويب.

لدى Giphy عدة دوال للبحث عن صور GIF والعثور عليها يمكنك قراءة المزيد عنها في توثيقهم. وسنلتزم بنقطة النهاية `random` لأنها الأبسط لأغراضنا. ويمكنك العثور على عنوان URL المناسب في [توثيق نقطة النهاية `random` في Giphy](https://developers.giphy.com/docs/api/endpoint/random) (بالإنجليزية). وما يخبرنا به أن عنوان URL الصحيح هو `api.giphy.com/v1/gifs/random` وأنه يتطلب المعامل `api_key`. وهناك معاملات اختيارية أخرى يمكنك تضمينها في استعلامك، مثل المعامل `tag` لتضييق نطاق صور GIF التي يمكن إعادتها، والمعامل `rating` الذي يتيح لك البحث عن محتوى بمستويات حساسية مختلفة. وهكذا حصلنا على عنوان URL الكامل للواجهة البرمجية سابقًا.

### هيا نفعلها {#lets-do-this}

في الوقت الحالي، سنُبقي كل هذا في ملف HTML واحد. لذا أنشئ واحدًا بوسم صورة فارغ واحد ووسم سكربت فارغ في body.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Document</title>
</head>
<body>
  <img src="#">
  <script>
  </script>
</body>
</html>
```

في وسم السكربت، لنبدأ باختيار عنصر الصورة وإسناده إلى متغير حتى نتمكن من تغيير عنوان URL حين نستلمه من واجهة GIPHY البرمجية.

```html
<script>
  const img = document.querySelector('img');
</script>
```

وإضافة fetch مع عنوان URL الذي لدينا من أعلاه أمر سهل نسبيًا أيضًا:

```html
<script>
  const img = document.querySelector('img');
  fetch('https://api.giphy.com/v1/gifs/random?api_key=YOUR_KEY_HERE&tag=cats&rating=g')
    .then(function(response) {
      console.log(response.json());
    });
</script>
```

ينبغي أن تستطيع الآن فتح ملف HTML في متصفحك، ومع أنك لن ترى شيئًا في الصفحة، فـ*ينبغي* أن يكون لديك شيء مسجّل في وحدة التحكم. وأصعب جزء في هذه العملية كلها هو معرفة كيف تصل إلى البيانات التي تريدها من استجابة الخادم. وفي هذه الحالة، سيكشف فحص وحدة تحكم المتصفح أن ما يُعاد هو وعد *آخر*... وللحصول على البيانات نحتاج إلى دالة `.then()` أخرى.

```html
<script>
  const img = document.querySelector('img');
  fetch('https://api.giphy.com/v1/gifs/random?api_key=YOUR_KEY_HERE&tag=cats&rating=g')
    .then(function(response) {
      return response.json();
    })
    .then(function(response) {
      console.log(response);
    });
</script>
```

لدينا الآن كائن JavaScript، وإذا فحصتَه بما يكفي من الدقة فستجد أن البيانات التي نحتاج إليها (عنوان URL لصورة) متداخلة بعمق إلى حد ما داخل الكائن:

![response](https://cdn.statically.io/gh/TheOdinProject/curriculum/284f0cdc998be7e4751e29e8458323ad5d320303/javascript/async-apis/APIs/imgs/00.png)

وللوصول إلى البيانات علينا أن نتعمق عبر طبقات الكائن حتى نجد ما نريده!

```html
<script>
  const img = document.querySelector('img');
  fetch('https://api.giphy.com/v1/gifs/random?api_key=YOUR_KEY_HERE&tag=cats&rating=g')
    .then(function(response) {
      return response.json();
    })
    .then(function(response) {
      console.log(response.data.images.original.url);
    });
</script>
```

ينبغي أن يسجّل تشغيل الملف الآن عنوان URL للصورة. وكل ما بقي فعله هو ضبط مصدر الصورة الموجودة في الصفحة إلى عنوان URL الذي وصلنا إليه للتو:

```html
<script>
  const img = document.querySelector('img');
  fetch('https://api.giphy.com/v1/gifs/random?api_key=YOUR_KEY_HERE&tag=cats&rating=g')
    .then(function(response) {
      return response.json();
    })
    .then(function(response) {
      img.src = response.data.images.original.url;
    });
</script>
```

إذا سار كل شيء على ما يرام، فينبغي أن ترى صورة مختارة عشوائيًا في الصفحة في كل مرة تحدّث فيها الصفحة!

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اطّلع على [قائمة الواجهات البرمجية العامة (Public APIs)](https://github.com/n0shake/Public-APIs) (بالإنجليزية) ودع خيالك ينطلق.
1. وسّع مشروعنا الصغير هذا بإضافة زر يجلب صورة جديدة دون تحديث الصفحة.
1. أضف مربع بحث ليتمكن المستخدمون من البحث عن صور GIF محددة. وينبغي أيضًا أن تستكشف إضافة `.catch()` لإدارة بعض الأخطاء (مثل عنوان URL غير صالح). وضع في اعتبارك أنه إذا استجابت الواجهة البرمجية، حتى لو بشيء مثل `404 Not Found` أو أي استجابة أخرى بحالة غير 2XX، فهذه ما زالت استجابة صالحة، ولذلك لن تطلق `fetch` خطأً، مما يعني أن `.catch()` لن تعمل. وقد ينتهي بها الأمر إلى العمل إذا أطلقت شيفرة JavaScript التالية لك خطأً، مثل محاولة الوصول إلى خاصية في `undefined`، أو حتى إذا أطلقتَ خطأً بنفسك يدويًا.

   وإذا أردتَ معالجة أي مواقف لا تعطيك فيها الواجهة البرمجية الاستجابة المرغوبة (مثل `404 Not Found` أو ما شابه) معالجةً شرطية، فسيتعين عليك فعل ذلك يدويًا في `.then()` لديك. اطّلع على [توثيق MDN لكائن Response](https://developer.mozilla.org/en-US/docs/Web/API/Response) (بالإنجليزية) لمعرفة بعض الخصائص المفيدة.

</div>
