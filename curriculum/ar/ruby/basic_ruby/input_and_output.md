### مقدمة {#introduction}

لإنشاء برامج سهلة الاستخدام وتفاعلية، ستحتاج إلى معرفة كيفية **إخراج** البيانات إلى الشاشة وكيفية الحصول على **مدخلات** من المستخدم. وفي هذا الدرس سنغطي أكثر الطرق شيوعًا لإنجاز هاتين المهمتين في Ruby. وكما في الدروس الأخرى، وفي هذا الدرس بالذات، سيكون من المفيد أن تتابع بالتجريب في irb أو بيئة REPL مناسبة عبر الإنترنت.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- التمييز بين الأمرين `print` و`puts`.
- وصف الدالة المستخدمة للحصول على مدخلات من المستخدم.

### أوامر الإخراج {#output-commands}

لإخراج المعلومات، مثل إلى بيئة irb أو REPL أو إلى سطر الأوامر، يمكننا استخدام الأمر `print`. ولإظهار الفروق بشكل أفضل بين ما تطبعه Ruby في الطرفية وما تُرجعه، تستخدم أمثلة هذا الدرس صيغة irb الكاملة، وهي بالضبط ما سترى عند كتابة هذه الأوامر في جلسة irb في طرفيتك.

```ruby
irb(main):001:0> print "Learning to code is FUN!"
Learning to code is FUN!=> nil

irb(main):002:0> print "1234"
1234=> nil
```

ويمكننا أيضًا استخدام الأمر `puts`:

```ruby
irb(main):001:0> puts "Learning to code is cool!!"
Learning to code is cool!!
=> nil

irb(main):002:0> puts "Hey, I want 2 key lime pies."
Hey, I want 2 key lime pies.
=> nil

irb(main):003:0> x = "My name is ALEX! :)"
=> "My name is ALEX! :)"

irb(main):004:0> puts x
My name is ALEX! :)
=> nil
```

كما ترى، الأمران `puts` و`print` متشابهان إلى حد كبير، لكنك ربما لاحظت بالفعل الفرق الصغير بينهما: فـ`puts` تضيف سطرًا جديدًا إلى الوسيط الممرَّر، بينما تُبقي `print` كل شيء على سطر واحد. ومن الأمور المهمة جدًا التي ينبغي ملاحظتها في كلا الأمرين أنه بعد طباعة أي وسيط يُمرَّر إليهما، فإن `puts` و`print` كلتيهما تُرجعان `nil`.

ولتوضيح الفرق بين `puts` و`print`، سنستخدم جزءًا نادر الاستخدام من صيغة Ruby: [الفاصلة المنقوطة](https://stackoverflow.com/questions/3953846/can-you-use-semicolons-in-ruby) (بالإنجليزية). باختصار، لا تكون الفواصل المنقوطة مطلوبة أبدًا في Ruby، لكنها تتيح لك تشغيل عدة أوامر Ruby على سطر واحد. ولا يُوصى عمومًا بهذا النوع من [لعبة اختصار الشيفرة (code golf)](https://en.wikipedia.org/wiki/Code_golf) (بالإنجليزية)، لكنه مفيد لهذا المثال. ففي REPL يمكن كتابة العبارتين على سطرين منفصلين دون الفاصلة المنقوطة والحصول على المخرجات المرغوبة. أما irb فتقرأ عبارة واحدة فقط في كل مرة، مما يجعل الفواصل المنقوطة ضرورية لتعمل هذه الشيفرة كما هو مقصود.

```ruby
irb(main):001:0> print "Hello World"; print "I love drinking coffee"
Hello WorldI love drinking coffee=> nil

irb(main):002:0> puts "Hello World"; puts "I love drinking coffee"
Hello World
I love drinking coffee
=> nil
```

### أوامر الإدخال {#input-commands}

لقبول مدخلات من المستخدم، يمكننا استخدام الأمر `gets`. فعندما نستخدم `gets`، يتوقف تنفيذ البرنامج وينتظر مدخلات المستخدم. وبعد أن يضغط المستخدم على <kbd>Enter</kbd>، يواصل البرنامج تنفيذه.

لنجرّب هذا. افتح irb واكتب `gets` ثم اكتب `The Odin Project`. ينبغي أن ترى شيئًا يشبه ما يلي:

```ruby
irb(main):001:0> gets
The Odin Project
=> "The Odin Project\n"
```

ما رأيك في ذلك؟ لنحلل هذه العملية قليلًا.

ستلاحظ أنه، خلافًا لـ`puts` و`print`، فإن `gets` **تُرجع** فعلًا مدخلات المستخدم بدلًا من إرجاع `nil`. وهذا يعني أنه يمكن إسناد المدخلات إلى متغير لتستخدمها وتعالجها وتقلبها وتلفّها وتعيد طباعتها.

وكما قد تتذكر من قسم السلاسل النصية في درس أنواع البيانات الأساسية، فإن `"\n"` هو محرف هروب يمثل سطرًا جديدًا. والأمر `gets` يُرجع دائمًا سطرًا جديدًا في نهاية المدخلات. وكثيرًا ما يستخدم هذا الأمر «فاصلًا» (separator) لقراءة التدفقات (streams) والملفات متعددة الأسطر، لكن هذا خارج نطاق هذا الدرس للمبتدئين. وفي الوقت الحالي، من المفيد أن تعرف أن `#chomp` دالة تُستخدم عادةً لقص الفواصل.

```ruby
irb(main):001:0> new_string = gets.chomp
This is a sentence.
=> "This is a sentence."

irb(main):002:0> puts new_string
This is a sentence.
=> nil
```

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اقرأ التمرين وأكمله من [درس «Hello, World» في learnrubyonline.org](https://www.learnrubyonline.org/en/Hello_World) (بالإنجليزية).
1. اقرأ الأقسام الأربعة الأولى من [Ruby - File I/0](https://www.tutorialspoint.com/ruby/ruby_input_output.htm) (بالإنجليزية) من TutorialsPoint حول `puts` و`gets` و`putc` و`print`.
1. اقرأ [مقالة Ruby guides هذه التي تصف الفروق بين `puts` و`print` و`p`](https://www.rubyguides.com/2018/10/puts-vs-print/) (بالإنجليزية).

</div>
