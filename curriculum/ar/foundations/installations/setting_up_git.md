### مقدمة {#introduction}

[Git](https://git-scm.com/) نظام شائع جدًا للتحكم في الإصدارات (version control). ستعتاد هذا البرنامج جيدًا خلال رحلتك مع TOP، فلا تقلق كثيرًا بشأن فهمه في هذه المرحلة. فهناك دروس كثيرة تركّز على Git لاحقًا في المنهج.

[GitHub](https://github.com/) خدمة تتيح لك رفع شيفرتك واستضافتها وإدارتها باستخدام Git من خلال واجهة ويب أنيقة.

وعلى الرغم من أن اسمي GitHub وGit يبدوان متشابهين، فإنهما ليسا الشيء نفسه، ولم تنشئهما حتى الشركة نفسها.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- ما هو Git.
- ما هو GitHub.
- تثبيت Git وإعداده.
- إنشاء حساب على GitHub.
- ربط Git بحسابك على GitHub.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

#### تثبيت Git {#install-git}

1. بحسب نظام التشغيل الذي تستخدمه، اتبع دليل تثبيت Git المناسب أدناه (الأدلة حاليًا بالإنجليزية):
   - [Linux](https://github.com/TheOdinProject/curriculum/tree/main/foundations/installations/installation_guides/git/linux.md "Linux Git installation")
   - [macOS](https://github.com/TheOdinProject/curriculum/tree/main/foundations/installations/installation_guides/git/macos.md "macOS Git installation")
   - [ChromeOS](https://github.com/TheOdinProject/curriculum/tree/main/foundations/installations/installation_guides/git/chromeos.md "ChromeOS Git installation")

#### إعداد Git وGitHub {#configure-git-and-github}

1. اذهب إلى [GitHub.com](https://github.com/) وأنشئ حسابًا! أثناء إعداد الحساب، سيطلب منك عنوان بريد إلكتروني. يجب أن يكون بريدًا حقيقيًا، وسيُستخدم افتراضيًا لتعريف مساهماتك. وإذا كنت حريصًا على خصوصيتك، أو لا ترغب ببساطة في أن يكون بريدك الإلكتروني متاحًا للعموم، فتأكد من تحديد المربعين التاليين في صفحة [Email Settings](https://github.com/settings/emails) بعد تسجيل الدخول:

   ![إعدادات البريد الإلكتروني الخاص في GitHub](https://cdn.statically.io/gh/TheOdinProject/curriculum/725b80d126105d2f717697f97e7eaefb5f886c7b/foundations/installations/setting_up_git/imgs/01.png)

   سيمنع تفعيل هذين الخيارين كشف بريدك الإلكتروني الشخصي عن غير قصد أثناء العمل مع Git وGitHub.

   وقد تلاحظ أيضًا عنوان بريد إلكتروني تحت الخيار **Keep my email addresses private**. هذا هو عنوان بريدك الخاص على GitHub. **إذا كنت تنوي استخدامه، فدوّنه الآن لأنك ستحتاج إليه عند إعداد Git في الخطوة التالية.**

   1. (اختياري) فعّل المصادقة الثنائية (2FA) في GitHub، وهي طبقة أمان إضافية تُستخدم عند تسجيل الدخول إلى المواقع أو التطبيقات. مع المصادقة الثنائية، عليك تسجيل الدخول باسم المستخدم وكلمة المرور وتقديم شكل آخر من المصادقة لا يعرفه أو لا يملك الوصول إليه سواك.

      اذهب إلى [وثائق GitHub 2FA](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/configuring-two-factor-authentication#configuring-two-factor-authentication-using-a-totp-app) (بالإنجليزية)، ثم اتبع تعليمات الإعداد. بالنسبة إلى الخطوة 1، نوصي باستخدام Google Authenticator، وهو تطبيق لكلمات المرور المؤقتة لمرة واحدة المعتمدة على الوقت (TOTP). اذهب إلى [مساعدة حساب Google](https://support.google.com/accounts/answer/1066447)، وانقر على `Android` أو `iPhone & iPad`، ثم اتبع تعليمات التنزيل والإعداد.

      <div class="lesson-note lesson-note--warning" markdown=1>

      #### فقدان بيانات اعتماد 2FA أو الوصول إلى رموز استرداد الحساب {#losing-2fa-credentials-or-access-to-account-recovery-codes}

      لأسباب أمنية، لن يتمكّن دعم GitHub من استعادة الوصول إلى الحسابات التي فُعّلت فيها المصادقة الثنائية إذا فقدتَ بيانات اعتماد المصادقة الثنائية أو فقدتَ الوصول إلى وسائل استرداد حسابك.

      </div>

   1. **(اختياري) اربط حسابك على GitHub بملفك الشخصي على Discord:** في Discord، انقر على أيقونة الترس الموجودة على يمين اسم المستخدم لفتح `User Settings`. في الشريط الجانبي الأيسر، اذهب إلى `Connected Apps` > `Connections`، ثم انقر على أيقونة GitHub. في التبويب الجديد الذي يُفتح، انقر على "Allow Access"، ثم عد إلى Discord وتأكد من تفعيل "Display on profile". سيتيح هذا للآخرين رؤية ما تعمل عليه، والعكس صحيح أيضًا!

1. لكي يعمل Git بصورة صحيحة، علينا أن نعرّفه بمن نكون ليتمكّن من ربط مستخدم Git المحلي (أنت) بـ GitHub. وعند العمل ضمن فريق، يتيح هذا للناس رؤية ما أودعتَه (commit) ومن أودع كل سطر من الشيفرة.

   ستُهيّئ الأوامر أدناه Git. احرص على إدخال معلوماتك الخاصة داخل علامات الاقتباس (مع إبقاء علامات الاقتباس نفسها!) - وإذا اخترت إبقاء بريدك الإلكتروني خاصًا على GitHub، فاستخدم بريدك الخاص المميّز على GitHub من الخطوة 1. ولتسهيل الاستخدام طوال المنهج، ستُنفَّذ جميع أوامر إعداد Git بصورة عامة (globally) باستخدام الخيار `--global`. وهذا يعني أن هذه الإعدادات ستُطبَّق تلقائيًا على جميع مستودعات Git لديك على هذا الحاسوب.

   ```bash
   git config --global user.name "Your Name"
   git config --global user.email yourname@example.com
   ```

   فمثلًا، إذا جعلتَ بريدك خاصًا على GitHub، فسيبدو الأمر الثاني على هذا النحو:

   ```bash
   git config --global user.email 123456789+odin@users.noreply.github.com # Remember to use your own private GitHub email here.
   ```

   غيّر GitHub مؤخرًا الفرع الافتراضي في المستودعات الجديدة من `master` إلى `main`. غيّر الفرع الافتراضي في Git باستخدام هذا الأمر:

   ```bash
   git config --global init.defaultBranch main
   ```

   للتحقق من أن الأمور تعمل بصورة صحيحة، أدخل هذين الأمرين وتحقق مما إذا كانت المخرجات تطابق اسمك وعنوان بريدك الإلكتروني.

   ```bash
   git config --get user.name
   git config --get user.email
   ```

   <div class="lesson-note" markdown="1">

   #### لمستخدمي macOS {#for-macos-users}

   نفّذ هذين الأمرين لإخبار Git بتجاهل ملفات .DS_Store، وهي ملفات تُنشأ تلقائيًا عند استخدام Finder لتصفّح مجلد. ملفات .DS_Store غير مرئية للمستخدم وتحتوي على سمات مخصصة أو بيانات وصفية (مثل الصور المصغّرة) للمجلد، وإذا لم تضبط Git على تجاهلها، فستظهر ملفات .DS_Store المزعجة في عمليات الإيداع (commits) لديك. تذكّر أن تنسخ كل أمر من هذين الأمرين وتلصقه في طرفيتك.

   ```bash
   echo .DS_Store >> ~/.gitignore_global
   git config --global core.excludesfile ~/.gitignore_global
   ```

   </div>

1. أنشئ مفتاح SSH، وهو معرّف آمن تشفيريًا. إنه أشبه بكلمة مرور طويلة جدًا تُستخدم لتعريف جهازك. يستخدم GitHub مفاتيح SSH ليتيح لك الرفع إلى مستودعك دون الحاجة إلى كتابة اسم المستخدم وكلمة المرور في كل مرة.

   <div class="lesson-note" markdown="1">

   #### مفاتيح SSH متعددة {#multiple-ssh-keys}

   إذا كنت قد أعددت زوج مفاتيح SSH مع GitHub على جهاز آخر قبل البدء في The Odin Project، فإن GitHub يسمح لك بربط عدة أزواج من المفاتيح بحسابك. يمكنك ببساطة اتباع هذه التعليمات مرة أخرى لإعداد زوج مفاتيح آخر وتسجيله في GitHub.

   </div>

   أولًا، علينا أن نرى ما إذا كان لديك بالفعل مفتاح SSH يعتمد خوارزمية Ed25519. اكتب هذا في الطرفية وقارن المخرجات بالمعلومات أدناه:

   ```bash
   ls ~/.ssh/id_ed25519.pub
   ```

   إذا ظهرت رسالة في وحدة التحكم تحتوي على النص "No such file or directory"، فهذا يعني أنه ليس لديك مفتاح SSH من نوع Ed25519 بعد، وستحتاج إلى إنشاء واحد. أما إذا لم تظهر هذه الرسالة في مخرجات وحدة التحكم، فيمكنك المتابعة مباشرةً إلى الخطوة التالية.

   لإنشاء مفتاح SSH جديد، نفّذ الأمر التالي داخل طرفيتك.

   ```bash
   ssh-keygen -t ed25519
   ```

   عندما يطلب منك موقعًا لحفظ المفتاح المُنشأ، اضغط <kbd>Enter</kbd> فقط.

   بعد ذلك سيطلب منك عبارة مرور (passphrase). تُستخدم عبارة المرور هذه لتشفير مفتاح SSH الخاص المخزَّن على حاسوبك، وسيُطلب منك إدخالها في كل مرة تستخدم فيها SSH مع هذه المفاتيح. وإذا لم تستخدم عبارة مرور، فسيكون المفتاح الخاص قابلًا للقراءة من أي شخص لديه وصول إلى حاسوبك، وسيتمكّن من تعديل جميع مستودعاتك على GitHub. أدخل واحدة إن رغبت، لكنها ليست إلزامية. وإذا اخترت عدم استخدام عبارة مرور، فاضغط <kbd>Enter</kbd> دون كتابة أي شيء.

1. الآن عليك أن تخبر GitHub بمفتاح SSH الخاص بك لتتمكّن من دفع (push) شيفرتك دون كتابة كلمة مرور في كل مرة.

   أولًا، ستنتقل إلى المكان الذي يستقبل فيه GitHub مفتاح SSH الخاص بنا. سجّل الدخول إلى GitHub وانقر على صورة ملفك الشخصي في الزاوية العلوية اليمنى. ثم انقر على `Settings` في القائمة المنسدلة.

   بعد ذلك، في الجهة اليسرى، انقر على `SSH and GPG keys`. ثم انقر على الزر الأخضر في الزاوية العلوية اليمنى الذي مكتوب عليه `New SSH Key`. سمِّ مفتاحك باسم وصفي بما يكفي لتتذكّر من أي جهاز جاء مفتاح SSH هذا، مثل `linux-ubuntu`. أبقِ هذه النافذة مفتوحة أثناء تنفيذ الخطوات التالية.

   الآن عليك نسخ مفتاح SSH العام الخاص بك. ولفعل ذلك، سنستخدم أمرًا يُسمّى [`cat`](http://www.linfo.org/cat.html) لقراءة الملف وعرضه في وحدة التحكم. (لاحظ أن امتداد الملف `.pub` مهم في هذه الحالة.)

   ```bash
   cat ~/.ssh/id_ed25519.pub
   ```

   حدّد المخرجات الكاملة للأمر وانسخها. إذا اتبعت التعليمات أعلاه، فالأرجح أن تبدأ المخرجات بـ `ssh-ed25519` وتنتهي بـ `username@hostname`.

   الآن عد إلى GitHub في نافذة متصفحك والصق المفتاح الذي نسخته في حقل المفتاح. أبقِ نوع المفتاح `Authentication Key` ثم انقر على `Add SSH key`. لقد انتهيت! لقد أضفتَ مفتاح SSH بنجاح!

1. اختبر مفتاحك باتباع [توجيهات GitHub لاختبار اتصال SSH](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/testing-your-ssh-connection?platform=linux) (بالإنجليزية). تأكد من أن بصمة المفتاح (fingerprint) الظاهرة في الطرفية تطابق [إحدى بصمات GitHub العامة الأربع](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints).

   ينبغي أن ترى هذه الاستجابة في طرفيتك: `Hi username! You've successfully authenticated, but GitHub does not provide shell access.` لا تدع عدم توفير GitHub للوصول إلى shell يقلقك. إذا رأيت هذه الرسالة، فقد أضفتَ مفتاح SSH بنجاح ويمكنك المتابعة. وإذا لم تتطابق المخرجات كما ينبغي، فحاول تنفيذ هذه الخطوات مرة أخرى أو تعال إلى [خادم Discord الخاص بنا](https://discord.gg/fbFCkYabZB) لطلب المساعدة.

#### انتهينا! {#all-done}

أخبرنا كيف سارت الأمور! لقد أكملتَ قسم التثبيتات الأساسية، أحسنت! وبينما تتقدّم في المنهج، ستكون هناك أدوات أخرى تحتاج إلى تثبيتها، فترقّب ذلك!

ربما شعرتَ أنك غارق فوق طاقتك، وربما لم تفهم الكثير مما كنت تفعله. هذا طبيعي بنسبة 100%. اصبر وتحمّل. أنت قادر على ذلك! ونحن بجانبك.

</div>
