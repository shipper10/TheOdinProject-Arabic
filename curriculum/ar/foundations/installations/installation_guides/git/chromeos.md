### دليل: إعداد Git في ChromeOS {#guide-setting-up-git-in-chromeos}

#### الخطوة 0: المتطلبات المسبقة {#step-0-prerequisites}

قبل تثبيت Git، يجب أن تكون بيئة التطوير على Linux مفعّلة على جهاز Chromebook.  وإن لم تُعدّها بعد، فاتبع [دليل Google لتشغيل Linux على ChromeOS](https://support.google.com/chromebook/answer/9145439) (بالإنجليزية).

#### الخطوة 1: تحديث النظام {#step-1-update-the-system}

شغّل هذه الأوامر في الطرفية لتحديث نظام Linux:

```bash
sudo apt update
sudo apt upgrade
```

<div class="lesson-note lesson-note--tip" markdown="1">

#### كتابة كلمات المرور في الطرفية {#typing-passwords-in-the-terminal}

عند استخدام أمر في الطرفية يتطلب إدخال كلمة المرور للمصادقة (مثل sudo)، ستلاحظ أن الأحرف لا تظهر أثناء كتابتها.  وقد يبدو أن الطرفية لا تستجيب، لكن لا تقلق!

هذه ميزة أمان لحماية المعلومات السرية، كما تستخدم حقول كلمات المرور في المواقع نجومًا أو نقاطًا.  وبعدم عرض الأحرف التي تكتبها، تحافظ الطرفية على أمان كلمة مرورك.

يمكنك إدخال كلمة المرور كالمعتاد ثم الضغط على Enter لإرسالها.

</div>

#### الخطوة 2: تثبيت Git {#step-2-install-git}

يمكنك الآن تثبيت Git باستخدام مدير الحزم المعتاد:

```bash
sudo apt install git
```

#### الخطوة 3: التحقق من إصدار Git {#step-3-verify-git-version}

تأكد من أن إصدار Git لديك **2.28 على الأقل** بتشغيل هذا الأمر:

```bash
git --version
```

إذا كان رقم الإصدار أقل من 2.28، فقد تحتاج إلى إضافة مستودع Git PPA للحصول على إصدار أحدث:

```bash
sudo add-apt-repository ppa:git-core/ppa
sudo apt update
sudo apt install git
```

[العودة إلى درس إعداد Git](https://www.theodinproject.com/lessons/foundations-setting-up-git#assignment)
