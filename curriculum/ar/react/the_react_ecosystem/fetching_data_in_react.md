### مقدمة {#introduction}

حتى هذه النقطة كنا نستخدم React لبناء تطبيقات من جهة العميل بواجهات مستخدم تفاعلية، لكن ماذا لو أردنا جلب بيانات من الإنترنت؟ لإنشاء تطبيقات ويب متكاملة، نحتاج إلى طريقة ما للحصول على بيانات من مصادر خارجية وعرضها ديناميكيًا.

في هذا الدرس سنستكشف خبايا جلب البيانات في React، بدءًا من أساسيات إجراء استدعاءات API وإدارة حالة المكوّن والتعامل مع العمليات غير المتزامنة باستخدام الدالة `fetch` في JavaScript. لقد أجريتَ جلب البيانات بالفعل في مشاريع سابقة، لذا ستكون بعض المواد المغطاة في الدرس مألوفة لك. والمراجعة لا تضر!

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- إجراء طلبات الجلب (fetch) في مكونات React.
- التقاط الأخطاء ومعالجتها.
- رفع الطلبات إلى أعلى التسلسل الهرمي للمكونات.

### طلب جلب أساسي {#a-basic-fetch-request}

قبل أن نتعمق في تفاصيل جلب البيانات في React، لنعد سريعًا إلى كيفية استخدام واجهة fetch للحصول على بيانات من خادم.

```javascript
const image = document.querySelector("img");
fetch("https://picsum.photos/v2/list")
  .then((response) => response.json())
  .then((response) => {
    image.src = response[0].download_url;
  })
  .catch((error) => console.error(error));
```

نحن نرسل طلبًا إلى واجهة Picsum البرمجية لاسترجاع صورة، ثم نعيّن ذلك الرابط إلى src في عنصر `<img>`.

### استخدام fetch في مكونات React {#using-fetch-in-react-components}

والآن لنلقِ نظرة على كيفية دمج `fetch` في مكوّن React، على غرار مثالنا السابق. إحدى حالات الاستخدام الشائعة هي جلب البيانات من واجهة برمجية حين يُركَّب المكوّن (mounts)، حتى يمكن عرض البيانات على الشاشة.

وكلما احتاج مكوّن إلى إرسال طلب أثناء عرضه، فغالبًا ما يكون من الأفضل تغليف `fetch` داخل تأثير (effect).

```jsx
import { useEffect, useState } from "react";

const Image = () => {
  const [imageURL, setImageURL] = useState(null);

  useEffect(() => {
    fetch("https://picsum.photos/v2/list")
    .then((response) => response.json())
    .then((response) => setImageURL(response[0].download_url))
    .catch((error) => console.error(error));
  }, []);

  return (
    imageURL && (
      <>
        <h1>An image</h1>
        <img src={imageURL} alt={"placeholder text"} />
      </>
    )
  );
};

export default Image;
```

يتيح لنا `useState` إضافة الحالة `imageURL`، بينما يتيح `useEffect` تنفيذ آثار جانبية. وفي هذه الحالة الأثر الجانبي هو جلب البيانات من واجهة برمجية خارجية. وبما أننا نحتاج إلى جلب البيانات مرة واحدة فقط عند تركيب المكوّن، فإننا نمرر مصفوفة اعتماديات فارغة.

### التعامل مع الأخطاء {#handling-errors}

العمل عبر الشبكة غير موثوق بطبيعته. فقد تكون الواجهة البرمجية التي ترسل إليها الطلب متوقفة، وقد تكون هناك مشكلات في اتصال الشبكة، وقد تحتوي الاستجابة التي تتلقاها على أخطاء. وكثير من الأشياء قد تسوء، وإذا لم تخطط للأخطاء مسبقًا، فقد يتعطل موقعك أو يبدو غير مستجيب للمستخدمين.

لمحاكاة خطأ في الشبكة، مرّر إلى الأعلى إلى مقطع الشيفرة السابق وغيّر عنوان URL في `fetch` إلى شيء عشوائي. وبعد تحديث نافذة المتصفح ستبقى الصفحة شاشة بيضاء فارغة، دون أن تعطي المستخدم أي إشارة إلى أن الصفحة انتهت من التحميل أو إلى وقوع خطأ.

لإصلاح ذلك، نحتاج إلى فحص *شيء ما* قبل أن يُرجع المكوّن Image شيفرة JSX. وسنسميه: `error`.

```jsx
if (error) return <p>A network error was encountered</p>

return (
  imageURL && (
    <>
      <h1>An image</h1>
      <img src={imageURL} alt={"placeholder text"} />
    </>
  )
);
```

ولتعيين هذا `error`، سنضيفه إلى حالة المكوّن.

```jsx
const [imageURL, setImageURL] = useState(null);
const [error, setError] = useState(null);
```

وأخيرًا، لتعيين قيمة لـ `error` عند فشل طلب، سنضيف شرطًا لفحص حالة الاستجابة، ونعيّنه في الموضع الذي كان فيه سطر console.error.

```jsx
useEffect(() => {
  fetch("https://picsum.photos/v2/list")
    .then((response) => {
      if (response.status >= 400) {
        throw new Error("server error");
      }
      return response.json();
    })
    .then((response) => setImageURL(response[0].download_url))
    .catch((error) => setError(error));
}, []);
```

<div class="lesson-note" markdown="1" >

#### معالجة أخطاء الاستجابة {#handling-response-errors}

لاحظ كيف نعالج الأخطاء أيضًا في كتلة `then`؟ ذلك لأن طلب `fetch` نفسه قد لا يفشل، بل قد يكتمل بنجاح ويُنتج استجابة. لكن الاستجابة المتلقاة قد لا تكون ما توقعه تطبيقنا. ولمعالجة هذه الحالة، نفحص رموز حالة الاستجابة.

</div>

والآن، عندما يُمرَّر عنوان URL سيئ أو تُرجع الواجهة البرمجية استجابة غير متوقعة، ستنقل الصفحة تلك المعلومة إلى المستخدم.

#### حالة التحميل {#loading-state}

بالطريقة نفسها التي أضفنا بها قيمة الخطأ في الحالة لفحص الأخطاء، يمكننا أيضًا إضافة قيمة تحميل (loading) لفحص ما إذا كان الطلب قد اكتمل أم لا.

```jsx
const Image = () => {
  const [imageURL, setImageURL] = useState(null);
  const [error, setError] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch("https://picsum.photos/v2/list")
      .then((response) => {
        if (response.status >= 400) {
          throw new Error("server error");
        }
        return response.json();
      })
      .then((response) => setImageURL(response[0].download_url))
      .catch((error) => setError(error))
      .finally(() => setLoading(false));
  }, []);

  if (loading) return <p>Loading...</p>;
  if (error) return <p>A network error was encountered</p>;

  return (
    <>
      <h1>An image</h1>
      <img src={imageURL} alt={"placeholder text"} />
    </>
  );
};
```

### استخدام الخطّافات المخصصة {#using-custom-hooks}

يمكننا فصل منطق الجلب كليًا في خطّاف مخصص (custom hook). وهذا يتيح لنا جعل المنطق قابلًا لإعادة الاستخدام وسهل الاختبار.

تذكّر أننا قلنا في درس [مقدمة في الحالة](https://www.theodinproject.com/lessons/node-path-react-new-introduction-to-state) إن خطّاف React مجرد دالة تتيح لك استخدام ميزات React (مثل الحالات والتأثيرات وغيرها)، وأنها تتبع قاعدة تسمية تبدأ بـ `use` متبوعة بحرف كبير (مثل `useState` أو `useEffect`). فلو حاولنا وضع خطّاف مثل `useEffect` داخل دالة مساعدة عادية خاصة بنا مثل `getImageURL`، فلن تكون React راضية عن ذلك لأنها تريد أن تُستدعى الخطّافات في المستوى الأعلى من مكوّن أو خطّاف آخر فقط. لذلك يمكننا ببساطة تحويل دالتنا المساعدة إلى خطّاف مخصص باتباع قاعدة تسمية الخطّافات: `useImageURL`.

إليك كيف سنفعل ذلك لمثالنا:

```jsx
import { useState, useEffect } from "react";

const useImageURL = () => {
  const [imageURL, setImageURL] = useState(null);
  const [error, setError] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch("https://picsum.photos/v2/list")
      .then((response) => {
        if (response.status >= 400) {
          throw new Error("server error");
        }
        return response.json();
      })
      .then((response) => setImageURL(response[0].download_url))
      .catch((error) => setError(error))
      .finally(() => setLoading(false));
  }, []);

  return { imageURL, error, loading };
};

const Image = () => {
  const { imageURL, error, loading } = useImageURL();

  if (loading) return <p>Loading...</p>;
  if (error) return <p>A network error was encountered</p>;

  return (
    <>
      <h1>An image</h1>
      <img src={imageURL} alt={"placeholder text"} />
    </>
  );
};
```

وإذا احتجنا يومًا إلى جلب الصور في مكونات مختلفة، فبدلًا من إعادة كتابة كل منطق الجلب ذاك يمكننا استدعاء `useImageURL`.

### إدارة طلبات جلب متعددة {#managing-multiple-fetch-requests}

<div class="lesson-note lesson-note--warning" markdown="1" >

#### استخدام تأخير اصطناعي {#using-an-artificial-delay}

في هذا القسم نستخدم مثال شيفرة أضفنا فيه `delay` اصطناعيًا بالدالة `setTimeout`. وكما خمّنتَ الآن على الأرجح، فهذا لمساعدتك على المرور بأساسيات جلب البيانات في الدرس. ونوصي بإزالة هذه التأخيرات بعد إنهاء هذا القسم ثم العبث بأمثلة الشيفرة لترسيخ المفاهيم أكثر.

</div>

في تطبيق ويب كامل النطاق، كثيرًا ما سترسل أكثر من طلب، ويجب أن تكون حذرًا في كيفية تنظيمها. ومن المشكلات الشائعة التي يواجهها مطورو React الجدد حين يبدأ تطبيقهم بإرسال طلبات متعددة ما يسمى *شلال الطلبات* (waterfall of requests). لنلقِ نظرة على مثال في [مستودع react-examples](https://github.com/TheOdinProject/react-examples) (بالإنجليزية) (اعمل له fork واستنسخه إن لم تفعل بعد)، وهذه المرة في المجلد `fetching-data/`. انتقل إليه بـ `cd`، وشغّل `npm install` ثم ابدأ خادم التطوير بـ `npm run dev`.

لدينا مكونان يرسلان طلبات جلب: `Profile` ومكوّنه الابن `Bio`. وفي كلا الملفين سترى مكوّنًا ونسخة أخرى منه معلّقة (commented out) أسفله، وسنعود إليها بعد قليل. فالطلبان في `Profile` و`Bio` ينطلقان كلاهما داخل مكونيهما. وفي الظاهر يبدو هذا فصلًا جيد التنظيم للمسؤوليات، لكنه في هذه الحالة يأتي بثمن في الأداء.

لاحظ كيف أنه كلما حمّلتَ الصفحة، يستغرق `Bio` ثانية إضافية ليظهر؟ يُفترض أن يستغرق طلبا الجلب كلاهما 1000 ملّي ثانية ليُحلّا، فما الذي يجري؟ في React، لا يُعرض المكوّن إلا حين يُستدعى فعليًا. وإذا كان في JSX منطق شرطي، فلن تُعرض الفروع الخاطئة (false) أبدًا حتى تصبح صحيحة. ويضطر `Bio` إلى انتظار حل الطلب داخل `Profile` قبل أن يبدأ عرضه، مما يعني أن الطلب داخل `Bio` لا يُرسل.

وإذا أزلنا الشرط المختصر الذي ينتظر `imageURL`، فسيرسل `Bio` طلبًا فورًا، لكن ذلك يعني التخلي عن شاشة التحميل. وبدلًا من التنازل عن التصميم، يمكننا رفع الطلب إلى أعلى شجرة المكونات وتمرير استجابته خاصيةً إلى `Bio`.

لرؤية ذلك عمليًا، في كلٍّ من المكونين `Profile` و`Bio`، علّق المكوّن ثم ألغِ التعليق عن النسخ البديلة أسفله.

الآن ينطلق كلا الطلبين بمجرد عرض `Profile`. ويُحل الطلب الخاص بـ `imageURL` قبل طلب `bioText` بثانيتين، ويُعرض الـ div الذي يحتوي `<Bio />`. وعندما يُحل `bioText` يُجرى تحديث في الحالة يشغّل إعادة عرض في `<Bio />`، فيضيف ذلك الوصف النصي إلى الصفحة.

### مكتبات جلب البيانات {#data-fetching-libraries}

لقد بدأنا للتو خدش سطح جلب البيانات في الواجهة الأمامية. فإبقاء بيانات واجهتك الأمامية محدّثة مع الخادم مهمة صعبة التحقيق. وتزداد إدارة حالة «async» تعقيدًا مع كل ميزة تُضاف.

لقد تذوقتَ بالفعل تعقيد جلب البيانات في هذا الدرس. فيجب أن يكون لكل طلب *حد أدنى* من ثلاث حالات لتحقيق تجربة مستخدم مثلى: `data` و`loading` و`error`. ورغم أن بعض المكتبات قد تساعدك في جلب البيانات وغيره، فيُوصى بشدة باستخدام جلب البيانات بـ React الخالصة في جميع مشاريع هذا المنهج. فالدروس التي ستتعلمها بفعل ذلك لا تقدر بثمن.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اقرأ [Modern API data fetching methods](https://blog.logrocket.com/modern-api-data-fetching-methods-react/) (بالإنجليزية) حتى تصل إلى قسم Axios لنظرة عامة موجزة عمّا نوقش في هذا الدرس.
1. اقرأ [How to fetch data in React with performance in mind](https://www.developerway.com/posts/how-to-fetch-data-in-react) (بالإنجليزية) لتعرف المزيد عن التعامل بكفاءة مع طلبات الجلب في مكونات React.

</div>
