### دليل: تثبيت Chrome على Linux {#guide-install-chrome-on-linux}

#### الخطوة 1: تنزيل Google Chrome {#step-1-download-google-chrome}

1. افتح **الطرفية (Terminal)**
1. شغّل الأمر التالي لتنزيل أحدث حزمة **Google Chrome** بصيغة `.deb`

   ```bash
   wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
   ```

<div class="lesson-note" markdown="1">

#### اختصارات لوحة المفاتيح للنسخ واللصق {#copy-and-paste-keyboard-shortcuts}

لعلك لاحظت أن اختصار لوحة المفاتيح المعتاد: <kbd>Ctrl</kbd> + <kbd>V</kbd> للصق شيء ما لا يعمل في الطرفية.  وللصق النص في الطرفية يمكنك استخدام الاختصار: <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>V</kbd> بدلًا منه.  ومن المفيد أيضًا أن تعرف أن الاختصار: <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>C</kbd> ينسخ أي نص محدد من الطرفية، ويمكنك لصقه لاحقًا.

</div>

#### الخطوة 2: تثبيت Google Chrome {#step-2-install-google-chrome}

1. أدخل الأمر التالي في الطرفية لتثبيت حزمة **Google Chrome** بصيغة `.deb`

   ```bash
   sudo apt install ./google-chrome-stable_current_amd64.deb
   ```

1. أدخل كلمة المرور، إن طُلبت منك

<div class="lesson-note lesson-note--tip" markdown="1">

#### ملاحظة عن كتابة كلمات المرور في الطرفية {#a-note-on-typing-passwords-in-the-terminal}

عند استخدام أمر في الطرفية يتطلب إدخال كلمة المرور للمصادقة (مثل `sudo`)، ستلاحظ أن الأحرف لا تظهر أثناء كتابتها.  وقد يبدو أن الطرفية لا تستجيب، لكن لا تقلق!

هذه ميزة أمان لحماية المعلومات السرية، كما تستخدم حقول كلمات المرور في المواقع نجومًا أو نقاطًا.  وبعدم عرض الأحرف التي تكتبها، تحافظ الطرفية على أمان كلمة مرورك.

يمكنك إدخال كلمة المرور كالمعتاد ثم الضغط على <kbd>Enter</kbd> لإرسالها.

</div>

<div class="lesson-note lesson-note--tip" markdown="1">

#### التنزيل يتم دون عزل (unsandboxed) {#download-is-performed-unsandboxed}

يمكنك [تجاهل أي ملاحظات تقول `N: Download is performed unsandboxed (...)`](https://www.reddit.com/r/linux4noobs/comments/ux6cwx/comment/i9x2twx/) (بالإنجليزية).

</div>

#### الخطوة 3: حذف ملف المثبّت {#step-3-delete-the-installer-file}

```bash
rm google-chrome-stable_current_amd64.deb
```

#### الخطوة 4: استخدام Google Chrome {#step-4-using-google-chrome}

يمكنك تشغيل Chrome بطريقتين:

- انقر **Google Chrome** من قائمة التطبيقات
- **أو** استخدم الأمر `google-chrome` من الطرفية

  ```bash
  google-chrome
  ```

<div class="lesson-note lesson-note--tip" markdown="1">

#### Google Chrome كعملية في الخلفية {#google-chrome-as-a-background-process}

سيستخدم Chrome هذه الطرفية لإخراج رسائل مختلفة ولن يسمح لك بتشغيل أوامر أخرى.  لا تقلق بشأن تلك الرسائل.  وإذا أردت استخدام الطرفية نفسها التي شغّلت فيها Chrome لأوامر أخرى، فاستخدم `google-chrome &` بدلًا من ذلك.

</div>

[العودة إلى درس التثبيتات](https://www.theodinproject.com/lessons/foundations-installations#google-chrome-installation)
