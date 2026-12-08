### دليل: تثبيت nvm على macOS {#guide-install-nvm-on-macos}

في macOS 10.15 وما بعده، صار الصدفة (shell) الافتراضية هي zsh.  وأثناء التثبيت سيبحث nvm عن ملف `.zshrc` في المجلد الرئيسي للمستخدم.  وهذا الملف غير موجود افتراضيًا، لذا علينا إنشاؤه بتشغيل الأمر التالي في الطرفية:

```bash
touch ~/.zshrc
```

والآن يمكننا تشغيل الأمر التالي لتثبيت nvm:

```bash
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.4/install.sh | bash
```

أعد تشغيل الطرفية، أو انسخ ما يلي والصقه في الطرفية ثم اضغط <kbd>Enter</kbd>:

```bash
export NVM_DIR="$HOME/.nvm"
[ -s "$NVM_DIR/nvm.sh" ] && \. "$NVM_DIR/nvm.sh" # This loads nvm
[ -s "$NVM_DIR/bash_completion" ] && \. "$NVM_DIR/bash_completion" # This loads nvm bash_completion
```

اختبر تثبيت nvm بتشغيل الأمر التالي، والذي ينبغي أن يعطيك رقم الإصدار المثبّت:

```bash
nvm --version
```

لمزيد من المعلومات، اقرأ عن [التثبيت والتحديث من صفحة NVM على GitHub](https://github.com/nvm-sh/nvm#installation-and-update) (بالإنجليزية).

[العودة إلى درس تثبيت Node.js](https://www.theodinproject.com/lessons/foundations-installing-node-js#assignment)
