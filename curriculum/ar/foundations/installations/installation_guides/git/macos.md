### دليل: إعداد Git في macOS {#guide-setting-up-git-in-macos}

#### الخطوة 1: تثبيت Homebrew {#step-1-install-homebrew}

أولًا، ستحتاج إلى تثبيت Homebrew.  ولتثبيته، عليك أولًا التأكد من استيفاء [متطلبات Homebrew على macOS](https://docs.brew.sh/Installation#macos-requirements) (بالإنجليزية).  وبعد استيفاء المتطلبات، انسخ ما يلي والصقه في الطرفية:

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

<div class="lesson-note lesson-note--warning" markdown=1>

#### «الخطوات التالية» المحتملة بعد تثبيت Homebrew {#potential-next-steps-after-homebrew-installation}

إذا نظرت إلى مخرجات الطرفية بعد تثبيت Homebrew، فسترى عبارة "Installation Successful!".  وفي مكان أبعد في الطرفية، قد ترى أيضًا قسمًا بعنوان "Next steps".

قد تبدو قراءة الطرفية مخيفة بعض الشيء، لكنها فرصة رائعة للتغلب على هذا الشعور.  فإذا رأيت هذا القسم، فاتبع الخطوات التالية كما هي مذكورة في الطرفية (انسخ الأوامر المعطاة والصقها) لإضافة Homebrew إلى `PATH`، مما يتيح لك استخدام البادئة `brew` للأوامر.

</div>

#### الخطوة 2: تحديث Git {#step-2-update-git}

يأتي macOS مزودًا بإصدار من Git، لكن ينبغي أن تحدّث إلى أحدث إصدار.  اكتب في الطرفية

```bash
brew install git
```

سيثبّت هذا أحدث إصدار من Git.  سهل، أليس كذلك؟

#### الخطوة 3: التحقق من الإصدار {#step-3-verify-version}

إذا كنت قد ثبّتَّ Git و/أو حدّثته للتو في الخطوة السابقة، فأغلق أولًا نافذة الطرفية تلك.

**افتح نافذة طرفية جديدة** ثم تأكد من أن إصدار Git لديك **2.28 على الأقل** بتشغيل هذا الأمر:

```bash
git --version
```

إذا كان رقم الإصدار أقل من 2.28، فاتبع التعليمات مجددًا.  وإذا ظهر لك خطأ `no formulae found in taps`:

1. شغّل `brew doctor`.
1. سترى مخرجات مثل التالية.  ملاحظة: قد تختلف المخرجات الفعلية للأمر `brew doctor` بحسب إصدار macOS الذي تستخدمه وأي مشكلات أخرى في تثبيتك.  وفي النهاية، عليك تشغيل كل مقطع أوامر يقدمه Homebrew بعد تشغيل `brew doctor` لإصلاح تثبيت Homebrew، بما في ذلك `brew cleanup` في النهاية.
![مثال على مخرجات brew doctor](https://cdn.statically.io/gh/TheOdinProject/curriculum/284f0cdc998be7e4751e29e8458323ad5d320303/foundations/installations/setting_up_git/imgs/00.png)
1. شغّل `brew install git`، ثم **افتح نافذة طرفية جديدة**، ثم تحقق من إصدار Git لديك، والذي ينبغي أن يكون الآن الأحدث.

[العودة إلى درس إعداد Git](https://www.theodinproject.com/lessons/foundations-setting-up-git#assignment)
