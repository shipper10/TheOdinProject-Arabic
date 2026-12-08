### دليل: تثبيت PostgreSQL على macOS {#guide-install-postgresql-on-macos}

#### الخطوة 1: تأكد من أن النظام محدّث {#step-1-make-sure-the-system-is-up-to-date}

قبل تشغيل الأوامر باستخدام homebrew، ستحتاج إلى التأكد من أن كل شيء محدّث.  شغّل الأوامر التالية واحدًا تلو الآخر:

```bash
brew update
brew upgrade
```

إذا لم تتعرف طرفيتك على `brew`، فعليك تثبيت homebrew.  يمكنك إيجاده مع تثبيتات أخرى في [ملحق التثبيتات](https://www.theodinproject.com/guides/installations).

#### الخطوة 2: تثبيت PostgreSQL عبر PostgresApp {#step-2-install-postgresql-via-postgresapp}

تثبيت PostgreSQL عبر Postgres.app بسيط.  زر [Postgres.app](https://postgresapp.com/) (بالإنجليزية) واتبع التعليمات الموضحة.  والأهم أن تضبط `$PATH` لتتمكن من الوصول إلى الأدوات المرافقة لـ PostgreSQL.  وبعد تثبيت Postgres.app يمكننا تثبيت خادم PostgreSQL.  ونريد تثبيت أحدث إصدار متاح من PostgreSQL.

بعد تثبيت PSQL عبر Postgres.app، يمكنك تشغيل هذا الأمر لتحديث المسار للوصول إلى كل الأدوات:

```bash
sudo mkdir -p /etc/paths.d &&
echo /Applications/Postgres.app/Contents/Versions/latest/bin | sudo tee /etc/paths.d/postgresapp
```

بعد تشغيل هذا الأمر وإعادة تشغيل الطرفية، يمكنك تشغيل `which psql` ونتوقع هذا الناتج:

```bash
/Applications/Postgres.app/Contents/Versions/latest/bin/psql
```

إذا لم ترَ ناتجًا مشابهًا، فتعال إلى [خادم Discord لدينا](https://discord.gg/fbFCkYabZB) (بالإنجليزية) لتحصل على بعض المساعدة!

<div class="lesson-note lesson-note--warning" markdown="1">

#### أمان Postgres.app {#postgresapp-security}

يرجى ملاحظة أن Postgres.app يثبّت الخوادم دون أي إعدادات أمان، وسيقبل جميع الاتصالات المحلية دون كلمة مرور.  وهذا مقبول في بيئة التطوير لدينا، لكن انتبه إلى أن هذا لن يكون أسلوبًا جيدًا عند نقل الأمور إلى بيئة الإنتاج.

</div>

ينشئ Postgres.app افتراضيًا دورًا وقاعدة بيانات للمستخدم تطابق مستخدم macOS لديك.  يمكنك تأكيد ذلك بتشغيل هذا الأمر بعد تثبيت Postgres.app وتحديث المسار:

```bash
psql
```

ينبغي أن ترى موجّه PostgreSQL يظهر هكذا:

```bash
<your_user>=#
```

ولأن Postgres.app ضبط المصادقة الموثوقة لجميع الاتصالات المحلية، فلسنا بحاجة إلى إعداد أي مصادقة بكلمة مرور لبيئة التطوير المحلية.  تذكّر فقط أن `role_name` لديك هو المستخدم الذي يظهر في موجّه `psql` أعلاه.  يمكنك كتابة `\q` للخروج.

وبعد الانتهاء من ذلك، يمكننا الانتقال إلى اختباره!

[العودة إلى درس تثبيت PostgreSQL](https://www.theodinproject.com/lessons/ruby-on-rails-installing-postgresql#assignment)
