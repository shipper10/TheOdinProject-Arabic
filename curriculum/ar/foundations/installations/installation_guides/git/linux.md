### دليل: إعداد Git في Linux {#guide-setting-up-git-in-linux}

#### الخطوة 1: تحديث النظام {#step-1-update-the-system}

شغّل هذه الأوامر في الطرفية لتحديث نظام Linux:

```bash
sudo apt update
sudo apt upgrade
```

<div class="lesson-note lesson-note--tip" markdown="1">

#### كتابة كلمات المرور في الطرفية {#typing-passwords-in-the-terminal}

عند استخدام أمر في الطرفية يتطلب إدخال كلمة المرور للمصادقة (مثل `sudo`)، ستلاحظ أن الأحرف لا تظهر أثناء كتابتها.  وقد يبدو أن الطرفية لا تستجيب، لكن لا تقلق!

هذه ميزة أمان لحماية المعلومات السرية، كما تستخدم حقول كلمات المرور في المواقع نجومًا أو نقاطًا.  وبعدم عرض الأحرف التي تكتبها، تحافظ الطرفية على أمان كلمة مرورك.

يمكنك إدخال كلمة المرور كالمعتاد ثم الضغط على <kbd>Enter</kbd> لإرسالها.

</div>

#### الخطوة 2: تثبيت Git {#step-2-install-git}

من المرجح أن Git مثبّت لديك مسبقًا، لكن للتأكد من أن لدينا أحدث إصدار، شغّل الأوامر التالية:

```bash
sudo add-apt-repository ppa:git-core/ppa
sudo apt update
sudo apt install git
```

#### الخطوة 3: التحقق من إصدار Git {#step-3-verify-git-version}

تأكد من أن إصدار Git لديك **2.28 على الأقل** بتشغيل هذا الأمر:

```bash
git --version
```

إذا كان رقم الإصدار أقل من 2.28، فاتبع التعليمات من البداية مجددًا.

[العودة إلى درس إعداد Git](https://www.theodinproject.com/lessons/foundations-setting-up-git#assignment)
