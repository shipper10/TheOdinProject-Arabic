### دليل: تثبيت VSCode على Linux {#guide-install-vscode-on-linux}

#### الخطوة 1: تنزيل VSCode {#step-1-download-vscode}

افتح **الطرفية** ثم شغّل الأمر التالي لتنزيل أحدث حزمة **VSCode** بصيغة `.deb` (الخيار `-O` هو حرف "o" كبير، وليس صفرًا):

```bash
wget -O code-latest.deb 'https://code.visualstudio.com/sha/download?build=stable&os=linux-deb-x64'
```

#### الخطوة 2: تثبيت VSCode {#step-2-install-vscode}

أدخل الأوامر التالية في الطرفية لتثبيت حزمة **VSCode** بصيغة `.deb`:

```bash
sudo apt update
sudo apt upgrade
sudo apt install ./code-latest.deb
```

ثم أدخل كلمة المرور إذا طُلبت منك.

<div class="lesson-note lesson-note--tip" markdown="1">

#### إضافة مستودع VSCode من Microsoft (اختياري) {#adding-microsofts-vscode-repository-optional}

إذا فضّلت أن يتحدث VSCode تلقائيًا مع بقية تحديثات نظامك، فيمكنك إضافة مستودع VSCode الرسمي من Microsoft إلى مصادر apt لديك.  وهذا آمن تمامًا ولا بأس به.  وسيتيح المستودع تحديث VSCode كلما شغّلت `sudo apt update && sudo apt upgrade` مع حزم نظامك الأخرى.

</div>

<div class="lesson-note lesson-note--tip" markdown="1">

#### كتابة كلمات المرور في الطرفية {#typing-passwords-in-the-terminal}

عند استخدام أمر في الطرفية يتطلب إدخال كلمة المرور للمصادقة (مثل `sudo`)، ستلاحظ أن الأحرف لا تظهر أثناء كتابتها.  وقد يبدو أن الطرفية لا تستجيب، لكن لا تقلق!

هذه ميزة أمان لحماية المعلومات السرية، كما تستخدم حقول كلمات المرور في المواقع نجومًا أو نقاطًا.  وبعدم عرض الأحرف التي تكتبها، تحافظ الطرفية على أمان كلمة مرورك.

يمكنك إدخال كلمة المرور كالمعتاد ثم الضغط على Enter لإرسالها.

</div>

<div class="lesson-note lesson-note--tip" markdown="1">

#### تنبيه عن التنزيل دون عزل {#notice-about-unsandboxed-download}

إذا رأيت شيئًا مثل `N: Download is performed unsandboxed (...)`، فلا داعي للقلق، فإن [`N:` تعني فقط أنه إشعار لا تحذير](https://www.reddit.com/r/linux4noobs/comments/ux6cwx/comment/i9x2twx/) (بالإنجليزية).

</div>

#### الخطوة 3: حذف ملف المثبّت {#step-3-delete-the-installer-file}

شغّل الأمر التالي:

```bash
rm code-latest.deb
```

#### الخطوة 4: استخدام VSCode {#step-4-using-vscode}

يمكنك تشغيل VSCode بإحدى طريقتين:

- انقر **Visual Studio Code** من قائمة التطبيقات
- في الطرفية، شغّل الأمر التالي:

  ```bash
  code
  ```

[العودة إلى درس محررات النصوص](https://www.theodinproject.com/lessons/foundations-text-editors#assignment)
