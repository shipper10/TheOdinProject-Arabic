### دليل: تثبيت VSCode على WSL2 {#guide-install-vscode-on-wsl2}

#### الخطوة 1: تثبيت VSCode {#step-1-install-vscode}

اتبع تعليمات [تثبيت Visual Studio Code على Windows](https://code.visualstudio.com/docs/setup/windows) (بالإنجليزية).

**ملاحظة مهمة**: مثبّت Windows الافتراضي في الصفحة المذكورة يفترض أنك تستخدم جهازًا بمعمارية x64.  وإذا كنت تستخدم جهازًا بمعمارية ARM64، فعليك النقر على الرابط الموجود أسفل الجدول واختيار الإصدار الصحيح من المثبّت لجهازك.

#### الخطوة 2: حذف ملف المثبّت {#step-2-delete-the-installer-file}

1. افتح **File Explorer** (مستكشف الملفات).
1. انتقل إلى مجلد **Downloads** (التنزيلات).
1. اسحب `VSCodeUserSetup-{version}.exe` إلى سلة المحذوفات.

#### الخطوة 3: تثبيت إضافة WSL {#step-3-install-wsl-extension}

1. افتح Visual Studio Code.
1. انتقل إلى تبويب الإضافات (extensions).
1. ابحث عن [إضافة WSL](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-wsl) وثبّتها.

#### الخطوة 4: التأكد من أن WSL2 يفتح VSCode بصورة صحيحة {#step-4-ensure-that-wsl2-can-correctly-open-vscode}

1. افتح طرفية WSL2 جديدة.
1. شغّل الأمر التالي لفتح نافذة VSCode جديدة في WSL2:

   ```bash
   code
   ```

وبعد لحظات ينبغي أن تُفتح نافذة VSCode جديدة، وأن يعرض VSCode إشعارًا بأنه يُفتح في WSL2.

ومن الآن فصاعدًا، هكذا ينبغي أن تفتح VSCode لتضمن أنه يستخدم WSL2 لا نظام Windows أو نظام ملفاته.

[العودة إلى درس محررات النصوص](https://www.theodinproject.com/lessons/foundations-text-editors#assignment)
