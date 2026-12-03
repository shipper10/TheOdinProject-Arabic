### مقدمة {#introduction}

قبل أن نبدأ التعلم، سنحتاج إلى تثبيت Ruby أولًا. وهذا القسم هو الذي قد تصادف فيه كثيرًا من الأخطاء.

قبل المتابعة، لنراجع بعض أفضل الممارسات التي ينبغي أن تضعها في بالك:

- انسخ الأوامر والصقها لتجنب الأخطاء المطبعية.
- اتبع التعليمات بدقة ولا تتخطَّ أي قسم.
- **لا تستخدم `sudo` إلا إذا طلب The Odin Project ذلك تحديدًا.** فعدم اتباع هذا قد يسبب كثيرًا من المتاعب، ولا تشغّل الأوامر أبدًا بصفة المستخدم `root`. وفي بعض الحالات قد ترى رسالة في الطرفية (terminal) تطلب منك استخدام `sudo` وتثبيت شيء بواسطة `apt`. تجاهل ذلك واتبع *تعليماتنا* الآن.

والآن لنبدأ!

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- تثبيت Ruby وتحديثها.
- تعيين إصدارات Ruby المحلية والعامة.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

#### تثبيت Ruby {#install-ruby}

1. بحسب نظام التشغيل الذي تستخدمه، اتبع دليل تثبيت Ruby المناسب أدناه:
   - [Linux](https://github.com/TheOdinProject/curriculum/tree/main/ruby/introduction/installation_guides/ruby/linux.md "Ruby installation for Linux")
   - [macOS](https://github.com/TheOdinProject/curriculum/tree/main/ruby/introduction/installation_guides/ruby/macos.md "Ruby installation for macOS")

#### تحديث Ruby {#updating-ruby}

إذا كنت قد ثبّتَّ Ruby للتو، فتهانينا! فإصدارك على الأرجح محدَّث تمامًا ويمكنك تخطي هذا القسم بأمان. لكن إن واصلت لفترة كافية، فستظهر في النهاية الحاجة إلى تحديث إصدار Ruby لديك. ولحسن الحظ، فإن تثبيت `rbenv` يجعل ذلك سهلًا إلى حد كبير. إليك تعليمات خطوة بخطوة لتحديث إصدار Ruby:

1. انتقل إلى المجلد `.rbenv/` في مجلدك الرئيسي (home).

   ```bash
     cd ~/.rbenv
   ```

1. اسحب أحدث التغييرات لمدير إصدارات Ruby لديك (`rbenv`).

   ```bash
     git pull
   ```

1. شغّل هذا الأمر.

   ```bash
     ~/.rbenv/bin/rbenv init
   ```

1. انتقل إلى مجلد الإضافة `ruby-build`. وهذه هي ما يستخدمه `rbenv` لتصريف Ruby من شيفرتها المصدرية (المكتوبة بلغة C).

   ```bash
     cd ~/.rbenv/plugins/ruby-build
   ```

1. اسحب أحدث التغييرات لـ `ruby-build`.

   ```bash
     git pull
   ```

1. يمكنك الآن الاطلاع على قائمة بجميع أحدث الإصدارات المتاحة لك للتثبيت.

   ```bash
     rbenv install --list-all
   ```

1. يمكنك الآن تثبيت إصدار Ruby الذي تريده بتشغيل:

   ```bash
     rbenv install x.y.z
   ```

   حيث في `x.y.z` يمثل `x` الإصدار الرئيسي (major) ويمثل `y` الإصدار الثانوي (minor) ويمثل `z` إصدار الترقيع (patch). ويسمى هذا [الترقيم الدلالي للإصدارات (semantic versioning)](https://semver.org/#summary) (بالإنجليزية)

   مثال:

   ```bash
     rbenv install 3.4.6
   ```

#### تعيين إصدارات Ruby المحلية والعامة {#setting-local-and-global-ruby-versions}

يسهّل `rbenv` تثبيت عدة إصدارات مختلفة من Ruby والتبديل بينها. فقد يكون لديك مشروع يعمل بـ Ruby 3.4 وآخر يعمل بـ Ruby 3.3، وسينسّق `rbenv` ذلك لك. ويسمى إصدار Ruby المعيَّن على مستوى المشروع الإصدار «المحلي» (local).

لتعيين إصدار Ruby المحلي، شغّل:

```bash
rbenv local x.y.z
```

ينشئ هذا ملف `.ruby-version` لتخزين الإصدار المحلي. ولمعرفة إصدار Ruby المحلي للمشروع/المجلد الحالي، شغّل:

```bash
rbenv local
```

ويمكنك أيضًا ضبط إصدار Ruby الافتراضي لديك. ويسمى هذا الإصدار «العام» (global). ولتعيين إصدار Ruby الافتراضي العام شغّل:

```bash
rbenv global x.y.z
```

ولمعرفة إصدار Ruby العام الحالي شغّل:

```bash
rbenv global
```

#### إضافات {#extras}

إذا كنت تستخدم Visual Studio Code بيئةَ تطوير متكاملة (IDE)، فيمكنك تثبيت الإضافة «Ruby LSP» التي ستوفر لك تلوينًا دلاليًا (semantic highlighting) ودعمًا للتنسيق.

استخدام الإضافة اختياري، لكن تثبيتها سريع؛ اذهب إلى تبويب «Extensions» في VS Code (<kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>X</kbd>) وابحث عن «Ruby LSP» وانقر على «install» عند أول نتيجة. تهانينا، لقد ثُبّتت الإضافة الآن.

وأهم الميزات التي يوفرها Ruby LSP ستعمل مباشرة دون إعداد. لكنه قد يزعجك بشأن إعداد المستودع الأحادي (monorepo) أو ملفات القفل (lockfiles) المفقودة أو rubocop، ويمكنك اختيار «Don't show again» في الوقت الحالي. وسنقدّم هذه المواضيع لاحقًا.

</div>
