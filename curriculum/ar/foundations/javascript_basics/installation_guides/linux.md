### دليل: تثبيت nvm على Linux {#guide-install-nvm-on-linux}

#### الخطوة 0: المتطلبات المسبقة {#step-0-prerequisites}

أولًا، شغّل ما يلي في الطرفية للتأكد من أن قوائم حزم Ubuntu لديك محدّثة:

```bash
sudo apt update && sudo apt upgrade
```

والآن، لتثبيت nvm بصورة صحيحة ستحتاج إلى `curl`.  شغّل الأمر أدناه لتثبيت `curl`:

```bash
sudo apt install curl
```

#### الخطوة 1: تنزيل nvm وتثبيته {#step-1-downloading-and-installing-nvm}

شغّل هذا الأمر لتثبيت `nvm`:

```bash
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.4/install.sh | bash
```

#### الخطوة 2: تهيئة nvm {#step-2-initializing-nvm}

ينبغي أن تظهر في الطرفية بعض التوجيهات لكيفية تهيئة `nvm`.  وإن لم تظهر (أو لم ترغب في النسخ من الطرفية)، فشغّل هذين الأمرين:

```bash
export NVM_DIR="$([ -z "${XDG_CONFIG_HOME-}" ] && printf %s "${HOME}/.nvm" || printf %s "${XDG_CONFIG_HOME}/nvm")"
[ -s "$NVM_DIR/nvm.sh" ] && \. "$NVM_DIR/nvm.sh" # This loads nvm
```

يمكنك التحقق من تثبيت `nvm` بتشغيل الأمر:

```bash
command -v nvm
```

إذا أعاد هذا `nvm: command not found`، فأغلق الطرفية وأعد فتحها.

[العودة إلى درس تثبيت Node.js](https://www.theodinproject.com/lessons/foundations-installing-node-js#assignment)
