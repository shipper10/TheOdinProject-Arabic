### مقدمة {#introduction}

لقد صرتَ الآن تعرف ما يكفي لتكون «خطرًا» (بالمعنى المازح). هناك *بالتأكيد* المزيد لتتعلمه، لكنك تعرف أصلًا ما يكفي عن Node لتصنع شيئًا فعلًا! فلنفعل ذلك! ستنشئ موقعًا معلوماتيًا بسيطًا جدًا يحتوي على 4 صفحات: index وabout وcontact-me و404. وتذكّر أن محتوى هذه الصفحات ليس مهمًا إلى هذا الحد. فلا داعي لقضاء وقت طويل في ملئها أو محاولة جعلها جميلة.

إذا علقتَ في أي وقت، فلا تتردد في العودة إلى [درس Getting Started](https://www.theodinproject.com/lessons/nodejs-getting-started).

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. أنشئ مجلد مشروع وأنشئ الملفات التالية داخل ذلك المجلد:
    - `index.html`
    - `about.html`
    - `contact-me.html`
    - `404.html`

1. أنشئ ملف خادم node.js باسم `index.js` وأضف الشيفرة اللازمة لتقديم الصفحة الصحيحة بحسب عنوان url.
    - [localhost:8080](http://localhost:8080) ينبغي أن يأخذ المستخدمين إلى `index.html`
    - [localhost:8080/about](http://localhost:8080/about) ينبغي أن يأخذ المستخدمين إلى `about.html`
    - [localhost:8080/contact-me](http://localhost:8080/contact-me) ينبغي أن يأخذ المستخدمين إلى `contact-me.html`
    - ينبغي أن تظهر `404.html` في أي وقت يحاول فيه المستخدم الذهاب إلى صفحة غير مدرجة أعلاه.

</div>
