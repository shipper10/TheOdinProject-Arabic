### مقدمة {#introduction}

ربما سمعتَ عن المُختزِلات (reducers) من قبل. في هذا الدرس سنتعلم *ما هي* و*متى* نستخدمها و*كيف* نستخدمها في React بالخطّاف `useReducer`.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- ما هي المُختزِلات.
- متى تُستخدم المُختزِلات.
- ما هو الخطّاف `useReducer`.

### ما هي المُختزِلات؟ {#what-are-reducers}

المُختزِلات دوال نقية (pure functions) تأخذ حالة سابقة وإجراءً (action) وتُرجع حالة جديدة.

الإجراء كائن له خاصية *type* تصف ما فعله المستخدم. ويمكن أن يحتوي هذا الكائن أيضًا على أي خصائص أخرى قد يحتاج إليها مُختزِلنا لإنتاج الحالة الجديدة.

يمكننا تعريف مُختزِل يحدّث حالة عدّاد هكذا:

```javascript
function reducer(state, action) {
  switch (action.type) {
    case "incremented_count": {
      return { count: state.count + 1 };
    }
    case "decremented_count": {
      return { count: state.count - 1 };
    }
    case "set_count": {
      return { count: action.value };
    }
    default: {
      throw new Error("unknown action: " + action.type);
    }
  }
}
```

تذكّر أن المُختزِلات دوال نقية، لذا لا ينبغي أن نعدّل الحالة مباشرةً.

### متى نستخدم المُختزِلات؟ {#when-to-use-reducers}

إذا كان المكوّن يحتاج إلى تحديث حالته بطريقتين بسيطتين فقط، فلا حاجة إلى استخدام المُختزِلات. ويمكن قول العكس حين يصبح المكوّن كبيرًا جدًا أو صعب القراءة أو التنقيح بسبب منطق حالته.

وباستخدام المُختزِلات يمكننا فصل منطق الحالة وحتى تخزينه في ملف أو مجلد مختلف، مما يؤدي إلى مكونات أصغر أسهل في القراءة.

وبما أن المُختزِلات تستخدم *الإجراءات*، يمكننا بسهولة تتبع أي أخطاء متعلقة بالحالة إلى الإجراء المُرسَل (dispatched)، ولأن مُختزِلاتنا مجرد دوال نقية، يمكننا اختبارها بمعزل عن غيرها.

### الخطّاف useReducer {#the-usereducer-hook}

تتيح لنا React استخدام المُختزِلات في مكوناتنا عبر خطّاف يسمى `useReducer`. يأخذ هذا الخطّاف دالة مُختزِل وحالة أولية بوصفهما وسيطين، ثم يُرجع مصفوفة بقيمتين: الحالة الحالية والدالة `dispatch`.

تستقبل هذه الدالة `dispatch` كائن **إجراء** وسيطًا، يُمرَّر إلى دالة المُختزِل لدينا، وتُستخدم القيمة المُرجَعة منه لتحديث الحالة.

```javascript
const [state, dispatch] = useReducer(reducer, { count: 0 });

function handleClick() {
  dispatch({ type: "incremented_count" });
}
```

وعلى غرار كيفية تحديث React للحالة بالدالة `set` في `useState`، فإن React *لا تحدّث الحالة إلا في العرض التالي* بعد استدعاء الدالة `dispatch`. ضع في اعتبارك أن هذه الدوال تستخدم [`Object.is()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/is) (بالإنجليزية) لتحديد ما إذا كانت الحالة قد تغيرت، فإن لم تتغير فلن يُعاد عرض المكوّن.

واختيارك بين `useState` و`useReducer` متروك لك، فكلاهما متكافئ وقد تستخدمهما معًا في المكوّن نفسه.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اقرأ توثيق React [Extracting state logic into a reducer](https://react.dev/learn/extracting-state-logic-into-a-reducer) (بالإنجليزية) لتعرف المزيد عن كيفية استخدام المُختزِلات في React وكيفية إعادة هيكلة `useState` إلى `useReducer`. ولا تنسَ إكمال التحديات في النهاية.

1. اقرأ توثيق React عن [useReducer](https://react.dev/reference/react/useReducer) (بالإنجليزية) لتعرف المزيد عن هذا الخطّاف. وانتبه جيدًا إلى قسم استكشاف الأخطاء وإصلاحها (troubleshooting) للمشكلات الشائعة التي قد تصادفها.

</div>
