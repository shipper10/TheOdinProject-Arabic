### دليل: تثبيت Ruby على Linux {#guide-install-ruby-on-linux}

#### الخطوة 1: تثبيت التحديثات والحزم والمكتبات {#step-1-install-updates-packages-and-libraries}

قبل أن نتمكن من تثبيت Ruby، نحتاج إلى تثبيت بعض الحزم الأساسية.

1. سنستخدم الطرفية لتثبيت جميع البرامج.

   إذا كنت تستخدم Ubuntu أو Xubuntu، فاضغط <kbd>Ctrl</kbd> + <kbd>Alt</kbd> + <kbd>T</kbd> لفتح الطرفية (وقد يعمل هذا أو لا يعمل في نكهات Ubuntu الأخرى؛ عليك أن تجرّب).

   **نصيحة سريعة:** في Linux، يمكنك النسخ من الطرفية بـ <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>C</kbd> واللصق بـ <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>V</kbd>.

1. ستتم بقية عملية التثبيت داخل نافذة الطرفية.

   أولًا، علينا التأكد من أن توزيعة Linux لديك محدّثة.  شغّل هذه الأوامر واحدًا تلو الآخر.  ولأن هذه الأوامر تستخدم `sudo`، فسيتعين عليك إدخال كلمة المرور لتعمل.  وعند كتابتها قد لا ترى أي استجابة مرئية، لكن كن مطمئنًا إلى أن كلمة المرور تُدخَل.  وحين تنتهي من كتابتها، اضغط <kbd>Enter</kbd>.

   ```bash
   sudo apt update
   sudo apt upgrade
   ```

   عندما يطلب منك ذلك، اضغط <kbd>Y</kbd> ثم <kbd>Enter</kbd>.

1. بعد ذلك، عليك تثبيت بعض الحزم المطلوبة التي لا تأتي مثبّتة مسبقًا.  احرص على نسخ هذا الأمر ولصقه.

   ```bash
   sudo apt install gcc make libssl-dev libreadline-dev zlib1g-dev libsqlite3-dev libyaml-dev
   ```

   عندما يطلب منك ذلك، اضغط <kbd>Y</kbd> ثم <kbd>Enter</kbd>.  وقد تحتاج أو لا تحتاج إلى كتابة كلمة المرور بعد الضغط على <kbd>Enter</kbd>.

#### الخطوة 2: تثبيت rbenv {#step-2-install-rbenv}

لتثبيت Ruby، سنستخدم أداة تسمى `rbenv` تسهّل تثبيت إصدارات Ruby وإدارتها.

1. أولًا، عليك استنساخ مستودع rbenv:

   ```bash
   git clone https://github.com/rbenv/rbenv.git ~/.rbenv
   ```

1. شغّل الأمر التالي، الذي يتولى ضبط rbenv:

   ```bash
   ~/.rbenv/bin/rbenv init
   ```

   الآن أغلق نافذة الطرفية وافتح واحدة جديدة لتحديثها.

1. بعد ذلك، عليك تثبيت `ruby-build` للمساعدة في ترجمة ملفات Ruby التنفيذية.  شغّل هذين الأمرين في الطرفية لإنشاء مجلد لإضافة ruby-build ثم تنزيلها إلى المجلد المناسب.

   ```bash
   mkdir -p "$(rbenv root)"/plugins
   git clone https://github.com/rbenv/ruby-build.git "$(rbenv root)"/plugins/ruby-build
   ```

1. أخيرًا، شغّل الأمر التالي من الطرفية للتحقق من أن `rbenv` ثُبّت بصورة صحيحة:

   ```bash
   rbenv -v
   ```

   ينبغي أن تحصل على ناتج فيه رقم إصدار **مشابه** لهذا:

   ```bash
   rbenv 1.2.0-14-gc6cc0a1
   ```

   إذا لم تحصل على رقم إصدار إطلاقًا (أي شيء لا يبدأ بـ `rbenv 1...`)، فيرجى طلب المساعدة في [خادم Discord لدينا](https://discordapp.com/channels/505093832157691914/505093832157691916) (بالإنجليزية).

#### الخطوة 3: تثبيت Ruby {#step-3-install-ruby}

حان الوقت أخيرًا لتثبيت Ruby باستخدام `rbenv`!

1. داخل الطرفية، شغّل هذا الأمر:

   ```bash
   rbenv install 3.4.13 --verbose
   ```

   سيستغرق هذا الأمر 10-15 دقيقة ليكتمل.  وسيعرض الخيار `--verbose` ما يجري لتتأكد من أن العملية لم تتعطل.  وأثناء التثبيت، استغل الوقت لمشاهدة [فيديو الماعز القافزة المضحك](https://youtu.be/X2CYWg9-2N0) (بالإنجليزية) أو لإحضار كوب ماء.

   قد تحصل على رسالة الخطأ هذه:

   ```bash
   ruby-build: definition not found: x.x.x

   See all available versions with `rbenv install --list`.

   If the version you need is missing, try upgrading ruby-build:

     git -C /home/itorja/.rbenv/plugins/ruby-build pull
   ```

   إذا حدث ذلك، فنشغّل الأمر المقترح:

   ```bash
   git -C "$(rbenv root)"/plugins/ruby-build pull
   ```

1. بعد تثبيت Ruby، عليك إخبار rbenv بالإصدار الذي يستخدمه افتراضيًا.  داخل الطرفية، شغّل:

   ```bash
   rbenv global 3.4.13
   ```

1. الآن تحقق من إصدار Ruby الذي يستخدمه نظامك بتشغيل:

   ```bash
   ruby -v
   ```

   ينبغي أن يعيد الأمر أعلاه شيئًا مشابهًا لما يلي، حيث يمثّل x الإصدار المتاح وقت تثبيتك Ruby:

   ```bash
   ruby 3.4.13pxx (20xx-xx-xx revision xxxxx) [x86_64-linux]
   ```

أحسنت!  اربت على كتفك!  لقد انتهى الجزء الصعب، وحان وقت الانتقال إلى الدرس التالي!

[العودة إلى درس تثبيت Ruby](https://www.theodinproject.com/lessons/ruby-installing-ruby#assignment)
