### مقدمة {#introduction}

إعداد مُرسِل بريدي مهمة سهلة نسبيًا. فهي تشبه كثيرًا بناء متحكم وعروض جديدة.  وبعد أن تنشئ اثنين منها، ينبغي أن يصبح الأمر طبيعيًا.

<div class="lesson-note" markdown="1">

#### إعداد WSL لـ Letter Opener {#wsl-setup-for-letter-opener}

   إذا واجهت مشكلات في استخدام الجوهرة `letter_opener` على WSL، فيمكنك إصلاحها بتعريف مخطط URI للملفات الخاص بـ WSL في `config/development.rb`:

   ```ruby
   LetterOpener.configure do |config|
     config.file_uri_scheme = 'file://wsl.localhost/Ubuntu'
   end
   ```

   ويمكنك التحقق مرة أخرى من مخطط URI للملفات لديك باستخدام الأمر التالي في طرفية WSL:

   ```bash
   wslpath -m /
   ```

   وسيتعين عليك أيضًا إنشاء متغير بيئة اسمه BROWSER يحتوي على مسار المتصفح الذي تختاره، وإضافته إلى ~/.bashrc. على سبيل المثال:

   ```bash
   export BROWSER=/mnt/c/Program\ Files/Google/Chrome/Application/chrome.exe
   ```

   ينبغي أن يشير هذا المتغير إلى متصفحك، أي أن يحتوي على مسار المتصفح.

</div>

### المهمة {#assignment}

ستنفض الغبار عن [مشروع Flight Booker](/lessons/ruby-on-rails-flight-booker) وتجعله يرسل بريد تأكيد «لقد حجزت تذكرتك» إلى كل الركاب (Passengers) عند إنشائهم ضمن عملية الحجز. احرص على إرسال بريد واحد إلى كل راكب في الحجز (Booking)، لا بريد واحد للحجز كله. (وبدلًا من ذلك، يمكنك استخدام أحد مشاريعك الأخرى، ما دام فيه مستخدمون يسجلون.)

<div class="lesson-content__panel" markdown="1">

1. حدّد ملف المشروع وحمّله.
1. قم ببعض تمارين الضغط وقفز الرافعة.  فقد قضيت وقتًا أطول من اللازم أمام الحاسوب مؤخرًا.
1. أنشئ مُرسِلك البريدي الجديد باستخدام `$ rails generate mailer PassengerMailer`.
1. ثبّت [جوهرة Letter Opener](https://github.com/ryanb/letter_opener) (بالإنجليزية) لفتح رسائلك في المتصفح بدلًا من إرسالها في بيئة التطوير.
1. اتبع الخطوات المذكورة في [دليل Rails](http://guides.rubyonrails.org/action_mailer_basics.html) (بالإنجليزية) لإنشاء الإجراء الذي يرسل بريد التأكيد.
1. ابنِ نسختين من بريد تأكيد التذكرة: `.html.erb` و`.text.erb`.
1. اختبر أن البريد يُرسل بإنشاء حجز رحلة جديد (ينبغي أن تفتحه `letter_opener` في المتصفح لك إذا أعددتها على نحو صحيح).
1. جرّب حيلة أخرى -- استدعِ المُرسِل البريدي مباشرة من طرفية Rails (Rails Console) باستخدام شيء مثل:

   ```ruby
   > PassengerMailer.confirmation_email(Passenger.first).deliver_now!
   ```

1. نقاط إضافية: انشره على مزود استضافة وجرّبه. سيلزم بعض الإعداد الإضافي لتشغيل مزود بريد إلكتروني مثل [SendGrid](https://sendgrid.com/) (بالإنجليزية) وجعله يرسل الرسائل لك في بيئة الإنتاج.

(تنبيه: لاستخدام مزود بريد إلكتروني، سيتعين عليك على الأرجح تقديم معلومات بطاقتك الائتمانية، وهم يفعلون ذلك لردع مرسلي البريد المزعج. لا يلزمك دفع ثمن الخدمة، لكن يجب عليك تقديم معلوماتك.)

</div>

### مصادر إضافية {#additional-resources}

يحتوي هذا القسم على روابط مفيدة لمحتوى ذي صلة. وهو غير مطلوب، فاعتبره مكمّلًا.

- [Setting up email: Rails, Heroku, SendGrid, Figaro](http://howilearnedrails.wordpress.com/2014/02/25/setting-up-email-in-a-rails-4-app-with-action-mailer-in-development-and-sendgrid-in-production-using-heroku/comment-page-1/#comment-79) (بالإنجليزية)
