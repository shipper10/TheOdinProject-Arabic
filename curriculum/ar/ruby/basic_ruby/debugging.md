### مقدمة {#introduction}

تعقّب الأخطاء والسلوك غير المتوقع في شيفرتك وإصلاحها جزء لا مفر منه من كونك مطورًا. ويُعرف فن إيجاد أسباب المشكلات ثم إصلاحها في الشيفرة بـ**تصحيح الأخطاء (debugging)**. و[أصل مصطلح «debugging»](https://en.wikipedia.org/wiki/Debugging#Etymology) (بالإنجليزية) حكاية كلاسيكية من علوم الحاسوب تستحق القراءة إن لم تكن قد قرأتها.

في هذا الدرس، سنغطي جميع التقنيات الرئيسية التي يمكنك استخدامها لتصحيح شيفرتك حين تواجه مشكلة.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- ما هو أثر المكدس (stack trace).
- استخدام أثر المكدس لتصحيح شيفرتك.
- استخدام `puts` و`p` وPry وتكامل جوهرة debug مع VSCode لتصحيح شيفرتك.
- كيف ينبغي أن تقرر من أين تبدأ في تصحيح الأخطاء.

### قراءة أثر المكدس (Stack trace) {#reading-the-stack-trace}

عندما ينهار برنامج Ruby لديك بعد مصادفة خطأ وقت التشغيل (runtime error) أو استثناء (exception)، فإنه ينتج جدارًا من النص يُعرف بـ**أثر المكدس (stack trace)** ويُخرَج بعد ذلك في طرفيتك. ويبدو أثر المكدس هكذا:

![مثال على أثر مكدس](https://cdn.statically.io/gh/TheOdinProject/curriculum/a2cfa47e944fa8127ccf5faa6e1c7c328de42428/ruby/basic_ruby/debugging/imgs/00.png)

لا تدع أثر المكدس يخيفك. فأنت لا تحتاج إلى قراءته كله ولا حتى إلى معرفة معنى معظمه.

يطبع أثر المكدس كل سطر من شيفرة برنامجك نُفِّذ قبل أن ينهار. وغالبًا ما يوفر السطر الأول من أثر المكدس أكثر المعلومات فائدة عن الخطأ الذي واجهه برنامجك:

![السطر الأول من أثر المكدس](https://cdn.statically.io/gh/TheOdinProject/curriculum/a2cfa47e944fa8127ccf5faa6e1c7c328de42428/ruby/basic_ruby/debugging/imgs/01.png)

أولًا، سيخبرك هذا السطر من أثر المكدس بالسطر المحدد الذي تسبب في خطأ وقت التشغيل. في المثال أعلاه، حدث الخطأ في السطر 31 من الملف `bottles.rb`. ويوفر هذا السطر أيضًا شرحًا موجزًا للخطأ واسم الخطأ. (وهو في هذه الحالة [`NameError`](https://docs.ruby-lang.org/en/3.4/NameError.html) (بالإنجليزية)). ونعم، في Ruby، [الأخطاء (الاستثناءات) هي أيضًا كائنات](https://docs.ruby-lang.org/en/3.4/Exception.html) (بالإنجليزية).

ها قد عرفت. في هذه المرحلة، تعرف أين في شيفرتك يُطلَق الاستثناء، وتعرف نوع الخطأ الذي تتعامل معه. وقد تعرف حتى ما الإصلاحات التي ينبغي تنفيذها في شيفرتك.

لكن ماذا لو لم تعرف كيف تصلح شيفرتك؟ حينها حان وقت الغوص في تصحيح الأخطاء!

### التصحيح باستخدام puts {#debugging-with-puts}

عملية تصحيح الأخطاء تدور كلها حول التأكد من الافتراضات المتعلقة بشيفرتك إلى أن تجد شيئًا يخالف افتراضاتك. فمثلًا، هل يُرجع متغير أو دالة ما تتوقعه؟ وهل تعطي عملية حسابية أو تكرار على مصفوفة أو تجزئة المخرجات التي تتوقعها؟

وأسهل وأسرع طريقة للتأكد من افتراضاتك أثناء تصحيح الأخطاء هي استخدام عبارات `puts` لإخراج قيمة إرجاع المتغيرات والدوال والعمليات الحسابية والتكرارات، أو حتى أسطر كاملة من الشيفرة، إلى طرفيتك.

لنفترض أننا، لأي سبب *كان*، نحتاج إلى كتابة دالة تأخذ سلسلة نصية وتتحقق مما إذا كانت السلسلة **isogram** (كلمة لا تحتوي على أحرف مكررة) أم لا. لعلها حالة احتجاز رهائن تتطلب مصحّح أخطاء محترفًا؟ لنلقِ نظرة على مسودة أولى:

```ruby
def isogram?(string)
  original_length = string.length
  string_array = string.downcase.split
  unique_length = string_array.uniq.length
  original_length == unique_length
end

isogram?("Odin")

#=> false
```

حسنًا، هذا لم ينجح. لم نكن نتوقع ذلك. لماذا؟ لأن السلسلة *Odin* isogram لكننا حصلنا على `false`. ولم تُطلق الدالة استثناءً، لذا ليس لدينا حتى سطر نبدأ منه تصحيح الأخطاء. فماذا الآن؟

نعرف أن `original_length == unique_length` تُرجع `false` لأنها آخر عبارة، فلماذا لا نضع `puts` في السطر الذي قبلها لنرى ما هي `unique_length`. وكبديل لـ `puts`، يُستخدم `p` أيضًا شائعًا في تصحيح الأخطاء؛ فـ `p` مزيج من `puts` و`inspect` (المزيد عن ذلك أدناه). ولإظهار الفروق بشكل أفضل بين ما تطبعه Ruby في الطرفية وما تُرجعه، تستخدم أمثلة هذا القسم صيغة IRB الكاملة، وهي بالضبط ما سترى عند كتابة هذه الأوامر في جلسة IRB في طرفيتك.

```ruby
irb(main):001:1* def isogram?(string)
irb(main):002:1*   original_length = string.length
irb(main):003:1*   string_array = string.downcase.split
irb(main):004:1*   unique_length = string_array.uniq.length
irb(main):005:1*
irb(main):006:1*   p unique_length
irb(main):007:1*
irb(main):008:1*   original_length == unique_length
irb(main):009:0> end
=> :isogram?
irb(main):010:0> isogram?("Odin")
1
=> false
```

*مثير للاهتمام*. إن استخدام `p` على `unique_length` يطبعها في وحدة التحكم ويُظهر لنا أن شيئًا ما خاطئ في الطريقة التي استدعينا بها `#uniq` على `string_array`، لأننا نعرف أن لدينا `4` أحرف فريدة في مدخلاتنا لكننا حصلنا على `1` مخرجًا. وللتحقق، لنضع عبارة `p` أخرى قبل عبارة `unique_length`:

```ruby
irb(main):001:1* def isogram?(string)
irb(main):002:1*   original_length = string.length
irb(main):003:1*   string_array = string.downcase.split
irb(main):004:1*
irb(main):005:1*   p string_array
irb(main):006:1*
irb(main):007:1*   unique_length = string_array.uniq.length
irb(main):008:1*
irb(main):009:1*   p unique_length
irb(main):010:1*
irb(main):011:1*   original_length == unique_length
irb(main):012:0> end
=> :isogram?
irb(main):013:0> isogram?("Odin")
["odin"]
1
=> false
```

بالفعل، لم نستخدم `#split` بشكل صحيح، إذ تنشئ مصفوفة تحتوي على السلسلة المعطاة بدلًا من مصفوفة من أحرف السلسلة. لماذا؟ افتراضيًا، إذا لم نقدم وسائط، فإن [الدالة #split](https://docs.ruby-lang.org/en/3.4/String.html#method-i-split) (بالإنجليزية) ستقسّم السلسلة باستخدام `whitespace` فاصلًا. جرّب تشغيل الشيفرة أعلاه في IRB باستخدام `#split('')` أو في REPL مناسب عبر الإنترنت بدلًا من ذلك، وسترى الفرق.

تم حل أزمة الرهائن! لم يكن الأمر سيئًا إلى هذا الحد، أليس كذلك؟

#### التصحيح باستخدام puts وnil {#debugging-with-puts-and-nil}

استخدام `puts` طريقة رائعة لتصحيح الأخطاء، لكن هناك تحذيرًا **ضخمًا** بشأن استخدامها: فاستدعاء `puts` على أي شيء هو `nil` أو سلسلة نصية أو مجموعة فارغة سيطبع ببساطة سطرًا فارغًا في طرفيتك.

وهذه إحدى الحالات التي يعطي فيها استخدام `p` معلومات أكثر. وكما ذُكر أعلاه، فإن `p` مزيج من puts و[الدالة #inspect](https://docs.ruby-lang.org/en/3.4/Object.html#method-i-inspect) (بالإنجليزية)، والأخيرة تطبع في الأساس تمثيلًا نصيًا لأي شيء تُستدعى عليه. ولتوضيح ذلك، جرّب ما يلي في REPL:

```ruby
puts "Using puts:"
puts []
p "Using p:"
p []
```

### التصحيح باستخدام Pry-byebug {#debugging-with-pry-byebug}

[Pry](https://github.com/pry/pry) (بالإنجليزية) جوهرة (gem) Ruby توفر لك REPL تفاعليًا أثناء تشغيل برنامجك. وREPL الذي توفره Pry يشبه IRB كثيرًا لكن فيه وظائف مضافة. والجوهرة الموصى بها في Ruby لتصحيح الأخطاء هي [Pry-byebug](https://github.com/deivid-rodriguez/pry-byebug) (بالإنجليزية) وهي تتضمن Pry اعتمادية. وتضيف Pry-byebug تصحيحًا خطوة بخطوة والتنقل في المكدس.

لاستخدام Pry-byebug، ستحتاج أولًا إلى تثبيتها في طرفيتك بتشغيل `gem install pry-byebug`. ويمكنك بعد ذلك إتاحتها في برنامجك بطلبها في أعلى ملفك بـ `require 'pry-byebug'`. وأخيرًا، لاستخدام Pry-byebug، تحتاج فقط إلى استدعاء `binding.pry` في أي نقطة من برنامجك.

لتتابع هذه الأمثلة، احفظ الشيفرة في ملف Ruby (مثل `script.rb`) ثم شغّل الملف في طرفيتك (مثل `ruby script.rb`)

```ruby
require 'pry-byebug'

def isogram?(string)
  original_length = string.length
  string_array = string.downcase.split

  binding.pry

  unique_length = string_array.uniq.length
  original_length == unique_length
end

isogram?("Odin")
```

عندما تُنفَّذ شيفرتك وتصل إلى `binding.pry`، ستفتح جلسة شبيهة بـ IRB في طرفيتك. ويمكنك بعد ذلك استخدام تلك الجلسة للتحقق من قيم أي شيء ضمن نطاق الموضع الذي ضمّنت فيه `binding.pry`. لكن ضع في اعتبارك أن أي شيفرة مكتوبة *بعد* عبارة `binding.pry` لن تكون قد قُيِّمت أثناء جلسة Pry.

فمثلًا، هنا `original_length` و`string_array` ضمن النطاق. لكن `unique_length` ليست ضمن النطاق، لأنها مكتوبة بعد `binding.pry` ولم تُقيَّم بعد.

وهكذا، فإن إضافة سطر `binding.pry` في شيفرتنا مشابه لإنشاء نقطة توقف (breakpoint) في JavaScript.

ولترى هذه النقطة عمليًا، جرّب تشغيل ما يلي:

```ruby
require 'pry-byebug'

def yell_greeting(string)
  name = string

  binding.pry

  name = name.upcase
  greeting = "WASSAP, #{name}!"
  puts greeting
end

yell_greeting("bob")
```

أثناء الجلسة، إذا فحصت قيمة `name`، فستلاحظ أنك تحصل على القيمة `bob` بدلًا من `BOB`. فما القيمة التي تظن أن `greeting` ستُرجعها؟ نعم، ستكون `nil`. وهذا لأن `name = name.upcase` و`greeting = "WASSAP, #{name}!"` حدثتا بعد استدعاء `binding.pry` ولم تُقيَّما أبدًا.

وباستخدام المثال نفسه أعلاه، يمكنك استخدام أحد أوامر pry-byebug لمعرفة ما ستُرجعه `name = name.upcase`. ولن تحتاج إلى إنهاء الجلسة أو إضافة `binding.pry` أخرى تحتها. أدخل `next` للانتقال إلى السطر التالي.

```ruby
[1] pry(main)> name
=> "bob"
[2] pry(main)> greeting
=> nil
[3] pry(main)> next

     5: def yell_greeting(string)
     6:   name = string
     7:
     8:   binding.pry
     9:
    10:   name = name.upcase
 => 11:   greeting = "WASSAP, #{name}!"
    12:   puts greeting
    13: end

[4] pry(main)> name
=> "BOB"

```

وتتوقف بعد تقييم السطر التالي. والآن تُرجع `name` القيمة `BOB`. واستدعاء `next` مرة أخرى سيقيّم السطر الذي يليه. جرّب ذلك لتعرف ما ستُرجعه `greeting`. [لدى Pry-byebug عدة أوامر أخرى](https://github.com/deivid-rodriguez/pry-byebug) (بالإنجليزية). جرّب بها لتكوّن إحساسًا بما تفعله.

كما ترى، يحقق استخدام Pry-byebug للتصحيح النتيجة نفسها التي يحققها التصحيح بـ `puts`: فهو يتيح لك التأكد من الافتراضات التي لديك عن أجزاء معينة من شيفرتك. وإذا كانت شيفرتك معقدة، فمن المرجح أن تتيح لك Pry-byebug التصحيح بشكل أسرع بفضل بيئة وقت التشغيل التفاعلية فيها. وفي مثل هذه السيناريوهات، سيكون التعامل مع Pry-byebug أسهل من الاضطرار إلى إضافة عبارات `puts` في كل مكان وإعادة تشغيل شيفرتك في كل مرة.

وهناك الكثير الكثير مما يمكنك فعله بـ Pry-byebug، لكن هذا خارج نطاق هذا الدرس. اطّلع على المهام والموارد الإضافية لتعرف أين يمكنك تعلم المزيد عن هذه الجوهرة المفيدة.

### كيف تبدأ تصحيح الأخطاء {#how-to-start-debugging}

تسوء البرامج عمومًا لسببين رئيسيين:

1. يواجه البرنامج خطأً ولا يعمل. فمثلًا، قد يتسبب خطأ مطبعي في إطلاق خطأ في الصيغة (syntax error) يتسبب في انهيار البرنامج. وفي هذه الحالة، توفر Ruby أثر مكدس.

1. يعمل البرنامج لكنه لا يعمل بالطريقة التي تتوقعها. فمثلًا، تتوقع أن تُرجع دالة `2`، لكنها في الواقع تُرجع `6` عند تشغيلها. وفي هذه الحالة، لا يوجد أثر مكدس.

بديهيًا، إذا كان أثر المكدس متاحًا، فهو أول مكان ينبغي أن تنظر فيه عند تصحيح الأخطاء. وإذا لم يكن هناك أثر مكدس، فإن `puts` وPry هما أسهل الأدوات وأسرعها التي يمكنك استخدامها لتعود إلى العمل.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اتبع الدرس التطبيقي [Ruby Debugging](https://www.rubyguides.com/2015/07/ruby-debugging/) (بالإنجليزية) من Ruby Guides، الذي يغطي المواضيع نفسها التي مررنا بها لكن بعمق أكبر.
1. اقرأ قسم [Exceptions and Stack Traces](https://launchschool.com/books/ruby/read/more_stuff#readingstacktraces) (بالإنجليزية) من كتاب Launch School الإلكتروني *Introduction to Programming with Ruby*.
1. افحص [إضافات VSCode](https://code.visualstudio.com/docs/editor/extension-marketplace) (بالإنجليزية) وتأكد من تثبيت إضافتي [Ruby LSP](https://marketplace.visualstudio.com/items?itemName=Shopify.ruby-lsp) و[VSCode rdbg Ruby Debugger](https://marketplace.visualstudio.com/items?itemName=KoichiSasada.vscode-rdbg) (بالإنجليزية).
1. الآن وقد أصبحت على دراية بالأساسيات، سنستمتع قليلًا مع VSCode! اطّلع على [توثيق VSCode rdbg Ruby Debugger](https://github.com/ruby/vscode-rdbg) (بالإنجليزية) وأنشئ الإعداد داخل VSCode بالذهاب إلى `Run and Debug` والنقر على `create a launch.json file` ثم اختيار `Ruby (rdbg)`. الآن، الإعداد الذي تريد استخدامه هو `Debug current file with rdbg` الذي تراه في أعلى الشريط الجانبي للتصحيح (Debug). ويمكنك أيضًا استدعاء آخر إعداد تصحيح مستخدم بالمفتاح `F5`. وملفات `launch.json` تحتاج إلى إنشائها لكل مشروع على حدة. وإذا واجهت صعوبة في معرفة كيفية الوصول إلى ملف `launch.json` لتغيير الإعداد، فألقِ نظرة على [جزء Debugging with VScode launch configurations](https://code.visualstudio.com/docs/editor/debugging#_launch-configurations) (بالإنجليزية). لكننا نشجعك على قراءة المقالة كاملة!
1. الآن وقد ثُبّت كل شيء وأُعدّ، لننشئ ملفًا جديدًا يمكنك تسميته `script.rb`. بعد ذلك انسخ والصق المثال الأول تمامًا في قسم [التصحيح باستخدام pry-byebug](#debugging-with-pry-byebug). تخلص من السطر `require pry-byebug` وغيّر `binding.pry` إلى `debugger`. احفظ الملف.
1. انقر الزر `Run and Debug` وافتح المجلد الذي يوجد فيه سكربتك وضع نقطة توقف في VSCode في مكان ما داخل الدالة وشغّل المصحح! ينبغي أن يبدو هذا كله مألوفًا جدًا لك، فعندما تصل إلى نقطة التوقف في VSCode ينبغي أن تبدو مشابهة لنقاط التوقف التي استخدمتها في [درس أدوات مطوري JavaScript](https://www.theodinproject.com/lessons/foundations-javascript-developer-tools) (بالإنجليزية). لكن *واو*، بمجرد وصولنا إلى نقطة التوقف `debugger` حصلنا على REPL تفاعلي نجرّب فيه! أفضل ما في العالمين! جرّب به، ولا تتردد في الرجوع إلى [توثيق Debugging with VScode](https://code.visualstudio.com/docs/editor/debugging) (بالإنجليزية) إن علقت.
1. مع أن مصحح أخطاء VSCode أداة مفيدة يمكنها تبسيط تصحيح الأخطاء، فإن كثيرًا من الشركات لن تستخدمه، وستريد منك أن تكون ملمًّا بالتصحيح باستخدام المفاهيم التي ركز عليها هذا الدرس: أثر المكدس و`puts` و`debug` و`pry-byebug`. لنتدرب عليها بإكمال تمارين تصحيح الأخطاء من [مستودع ruby-exercises](https://github.com/TheOdinProject/ruby-exercises/tree/main/ruby_basics#readme) (بالإنجليزية) الذي استنسخته سابقًا.

</div>
