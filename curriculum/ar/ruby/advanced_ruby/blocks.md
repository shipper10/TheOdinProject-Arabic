### مقدمة {#introduction}

أنت على دراية بالفعل بكتل Ruby (blocks) من درس [الدوال الأساسية في Enumerable](https://www.theodinproject.com/paths/full-stack-ruby-on-rails/courses/ruby-programming/lessons/basic-enumerable-methods) (بالإنجليزية) السابق. لكن للكتل عمقًا أكبر مما غطيناه، لذا سيغوص هذا الدرس أعمق. فالكتل جزء أساسي من Ruby إلى درجة أنه ينبغي أن تعرفها معرفة تامة.

مراجعة سريعة جدًا للأساسيات التي ينبغي أن تكون مألوفة لديك...

يمكن التصريح عن الكتلة بوصفها كتلة من سطر واحد أو كتلة متعددة الأسطر. والعرف في Ruby هو استخدام `{}` للكتل ذات السطر الواحد و`do..end` للكتل متعددة الأسطر. ويمكنك تمرير معاملات إلى كتلة بتعريفها داخل أنبوبين (pipes)، أي `|arg1, arg2|`. وستعرف الصيغتين بالفعل من عملك مع دوال enumerable.

```ruby
# Single-line block
[1,2,3].each { |num| puts num }

# Multi-line block
[1,2,3].each do |num|
  puts num
end
```

ومع أنك تعرف كيف تكتب الكتل في سياق دوال enumerable، فهناك في الواقع طرق أخرى مثيرة للاهتمام لاستخدامها في Ruby. فمثلًا، يمكنك كتابة دوالك الخاصة التي تقبل كتلًا بل وتخزين الكتل في متغيرات. وبنهاية هذا الدرس، سيكون لديك تقدير جديد للكتلة العظيمة.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- شرح ما هي الكتلة.
- وصف أوجه التشابه بين الكتل والدوال.
- وصف الطريقتين للتصريح عن كتلة.
- شرح لماذا قد تقرر استخدام كتلة بدلًا من دالة.
- شرح `yield`.
- شرح كيف تُمرَّر الوسائط إلى كتلة من داخل دالة.
- شرح كيفية التحقق مما إذا كانت كتلة قد مُرِّرت إلى دالة.
- وصف الـ procs.
- وصف الـ lambdas.
- شرح الفروق وأوجه التشابه بين الكتل والـ procs والـ lambdas.

### Yield {#yield}

`yield` كلمة مفتاحية يمكن استدعاؤها داخل دالة للتخلي عن التنفيذ لصالح الكتلة المرافقة. لنتخيل أنك تكتب دالة بسيطة لمكتبتك تتيح لمستخدمي تلك المكتبة تسجيل بعض المعلومات في الطرفية. والمتطلب الأساسي الوحيد لديك أن يكون المستخدمون قادرين على تحديد كيفية عرض تلك المعلومات. فأحيانًا قد يريدون فقط `puts` لشيء ما، وأحيانًا أخرى قد يريدون فحص شيء ما بـ `p`. ولو حاولت كتابة هذا باستخدام دالة فقط، فسيكون ذلك صعبًا جدًا في الواقع. فسيتعين عليك مراعاة كل خيار ممكن قد يريد مستخدم مكتبتك استدعاءه ثم إنشاء التوثيق لشرحه. أما مع الكتل، فيمكننا ببساطة التخلي عن التحكم في الدالة لصالح الكتلة باستخدام `yield` والسماح للمستخدم بتحديد كيف يريد طباعتها.

```ruby
def logger
  yield
end

logger { puts 'hello from the block' }
#=> hello from the block

logger do
  p [1,2,3]
end
#=> [1,2,3]
```

هذا المثال ليس مثيرًا جدًا، لكن ينبغي أن ترى أن الكتل تتيح مرونة هائلة في كيفية تصرف الدوال في البيانات.

لنرَ إن كان بإمكاننا جعله أكثر إثارة. الآن يريد مستخدموك دالة تتيح لهم كتابة ما يشاؤون، ويُطبع مرتين في الطرفية. كيف يمكنك معالجة هذا المتطلب؟ مع `yield`، الأمر سهل! يمكنك استدعاء `yield` داخل دالة بقدر ما تشاء من المرات، وستتصرف بالطريقة نفسها في كل مرة.

```ruby
def double_vision
  yield
  yield
end

double_vision { puts "How many fingers am I holding up?" }
#=> How many fingers am I holding up?
#=> How many fingers am I holding up?
```

يا للروعة يا Batman. هذا رائع.

ذكرنا سابقًا أن الكتل يمكنها قبول وسائط. لكن كيف تمررها إلى الكتلة؟ لا مشكلة! فقط مرّرها وسائط إلى `yield`، وستُمرَّر إلى الكتلة بوصفها معاملات. وإذا استدعيت `yield` أكثر من مرة، فيمكنك تمرير وسيط مختلف في كل مرة إذا أردت.

```ruby
def love_language
  yield('Ruby')
  yield('Rails')
end

love_language { |lang| puts "I love #{lang}" }
#=> I love Ruby.
#=> I love Rails.
```

كيف يمكن أن يكون هذا مفيدًا؟ لنفترض أنك تنشئ تطبيقًا مصرفيًا يتيح لمصرف طباعة قائمة معاملات في كشف حساب. وفي مثالنا سنستخدم الطرفية، لكن يمكن أن تكون جدول بيانات أو أي شيء آخر. لكن لديك مشكلة. فأنت تريد أن يعمل تطبيقك لأي مصرف، لكن المصارف المختلفة تريد طباعة المعاملات بتنسيقات مختلفة. كيف يمكنك تصميمه بحيث يختار كل مصرف تنسيقًا مختلفًا بينما لا تضطر إلى كتابة الشيفرة إلا مرة واحدة؟

يمكننا الجمع بين قوة `yield` ودالة enumerable المسماة `#each`. في المثال أدناه، نكتب دالة تمر على قائمة معاملات، وتمرّر كل واحدة منها (yield) إلى كتلة. ويستطيع مستدعي الدالة (المصرف) استدعاءها بأي كتلة يريدها. وبهذه الطريقة، يمكنه تحديد كيف ستُطبع المعاملات في كشف حسابه، وتستطيع أنت التركيز على تقديم معاملات مصرفية خالية من الأخطاء.

```ruby
@transactions = [10, -15, 25, 30, -24, -70, 999]

def transaction_statement
  @transactions.each do |transaction|
    yield transaction # You just yield the transaction amount.
  end
end

transaction_statement do |transaction|
  p "%0.2f" % transaction # The bank that calls the method can define how it is handled.
end
#=> ["10.00", "-15.00", "25.00", "30.00", "-24.00", "-70.00", "999.00"]
```

وإذا أراد مصرف آخر طباعة معاملاته بطريقة أخرى فلا مشكلة، يمكنه تقديم كتلته الخاصة.

ماذا لو أردت بدلًا من ذلك ألا يحدد المستدعي كيفية طباعة المعاملة بل التنسيق فقط؟ مثل أي استدعاء دالة في Ruby، للكتل قيمة إرجاع. لذا عندما تستدعي `yield`، فإنها تُرجع آخر قيمة نُفِّذت من الكتلة. وباستخدام المثال أعلاه، إذا نقلت `p` من الكتلة إلى داخل استدعاء `#each`، فستكون دالتك هي المتحكمة في كيفية طباعة المعاملات. فربما تسمح فقط بالتصدير إلى ملف .csv مثلًا.

```ruby
@transactions = [10, -15, 25, 30, -24, -70, 999]

def transaction_statement
  @transactions.each do |transaction|
    p yield transaction # `p` is called within our method now instead of within the block
  end
end

transaction_statement do |transaction|
  "%0.2f" % transaction
end
#=> ["10.00", "-15.00", "25.00", "30.00", "-24.00", "-70.00", "999.00"]
```

وإذا أردت جمع القيمة المُرجَعة من الكتلة، فيمكنك ببساطة إسنادها إلى متغير أو جمعها في بنية بيانات.

```ruby
@transactions = [10, -15, 25, 30, -24, -70, 999]

def transaction_statement
  formatted_transactions = []
  @transactions.each do |transaction|
    formatted_transactions << yield(transaction)
  end

  p formatted_transactions
end

transaction_statement do |transaction|
  "%0.2f" % transaction
end
#=> ["10.00", "-15.00", "25.00", "30.00", "-24.00", "-70.00", "999.00"]
```

ويمكنك أيضًا كتابة عبارات إرجاع صريحة من كتلة. وهذا يعمل بالطريقة نفسها التي يعمل بها الإرجاع الصريح في دالة. وقد يكون هذا مفيدًا إذا احتجت إلى نوع من [عبارة الحماية (guard clause)](https://medium.com/tech-at-power/never-let-your-guard-down-533605891528) (بالإنجليزية).

في الأمثلة أعلاه، القيمة التي نمررها (yield) إلى الكتلة في `transaction_statement` تلتقطها الكتلة وتُسند إلى المعامل المسمى (المتغير داخل الأنبوبين، وفي هذه الحالة `|transaction|`). وهذا يعمل بالطريقة نفسها التي يعمل بها في دوال enumerable مثل `#each` و`#map`.

وإذا لم تمرر قيمة مع `yield` وكانت الكتلة تتوقع واحدة، فسيُسند إلى الوسيط `nil`.

```ruby
def say_something
  yield # No arguments are passed to yield
end

say_something do |word| # But the block expects one argument to be passed in
  puts "And then I said: #{word}"
end
#=> And then I said:
```

وإذا كان لديك معاملان لكنك مررت 3 وسائط، فإن الأخير لا يُسند إلى معامل ولا يمكنك الإشارة إليه في الكتلة.

```ruby
def mad_libs
  yield('cool', 'beans', 'burrito') # 3 arguments are passed to yield
end

mad_libs do |adjective, noun| # But the block only takes 2 parameters
  puts "I said #{adjective} #{noun}!"
end
#=> I said cool beans!
```

وإذا كنت تعمل مع تجزئات، فقد تحتاج إلى تمرير المفتاح والقيمة، فقط تأكد من أن كتلتك تسمّي معاملين.

```ruby
def awesome_method
  hash = {a: 'apple', b: 'banana', c: 'cookie'}

  hash.each do |key, value|
    yield key, value
  end
end

awesome_method { |key, value| puts "#{key}: #{value}" }
#=> a: apple
#=> b: banana
#=> c: cookie
```

سننهي استكشافنا لـ `yield` بطرح سؤال. ماذا يحدث إذا استدعيت `yield`، لكن الدالة المستدعية لا تتضمن كتلة؟ سنغطي ذلك في القسم التالي.

### التحكم في الكتل {#block-control}

في كثير من الأحيان، يكون الشخص الذي يكتب دالة والشخص الذي يستدعيها شخصين مختلفين. فإذا كنت تكتب دالة تستخدم `yield`، فكيف يمكنك التأكد من أن المستدعي سيضمّن كتلة؟ وماذا يحدث إن لم يفعل؟

```ruby
def simple_method
  yield
end

simple_method
# => `simple_method': no block given (yield) (LocalJumpError)
```

نعم، خطأ. فكيف يمكنك إذن كتابة دالة تعمل سواء مرّر المستدعي كتلة إليها أم لا؟

هنا تأتي `block_given?`

يمكنك استخدام هذه الدالة فحصًا شرطيًا داخل دالتك لترى ما إذا كان المستدعي قد ضمّن كتلة. فإذا كان الأمر كذلك، تُرجع `block_given?` القيمة `true`، وإلا فتُرجع `false`. وهذا يتيح لك كتابة دالتك بحيث تتصرف بشكل مختلف بحسب ما إذا كانت تستقبل كتلة أم لا.

```ruby
def maybe_block
  if block_given?
    puts "block party"
  end
  puts "executed regardless"
end

maybe_block
# => executed regardless

maybe_block {} # {} is just an empty block
# => block party
# => executed regardless
```

ربما صادفت هذا بالفعل في بعض دوال enumerable. فالدالة [#count](https://docs.ruby-lang.org/en/3.4/Enumerable.html#method-i-count) (بالإنجليزية) دالة يمكن استدعاؤها مع كتلة أو بدونها. فإذا استُدعيت دون وسيط، فإنها تُرجع ببساطة حجم ما استُدعيت عليه. وعند استدعائها مع وسيط، تعدّ كم مرة يظهر ذلك الوسيط في الكائن الذي استُدعيت عليه. ومع كتلة، تمرّر إلى الكتلة (yield) وتوفر عدد المرات التي تُرجع فيها الكتلة استجابة صحيحة (truthy). وإذا بدّلت لعرض الشيفرة المصدرية للدالة `#count` على موقع توثيق Ruby، فسترى أنها مكتوبة بلغة C، لكن حتى مع إلقاء نظرة على صيغة C غير المألوفة، ينبغي أن تستطيع أن تعرف أنها تفحص ما إذا كانت كتلة قد أُعطيت. أما مع Ruby فلدينا صيغة أكثر أناقة فحسب.

### اللامدا (Lambdas) {#lambdas}

اللامدا طريقة لكتابة كتلة وحفظها في متغير. وهذا قد يكون مفيدًا إذا كنت تستدعي دوال مختلفة لكن تمرر الكتلة نفسها إلى كل منها. فهو يجنّبك الاضطرار إلى كتابة الشيفرة نفسها مرارًا وتكرارًا.

هناك طريقتان لإنشاء lambda. إحداهما استخدام الكلمة المفتاحية `lambda` مثل `lambda { "inside the lambda" }`. والطريقة الأخرى للتصريح عن lambda هي استخدام صيغة «stabby lambda»، أي `-> {}`. وتبدو هذه غريبة قليلًا لكنك تعتاد عليها. وصيغة stabby lambda هي الأكثر استخدامًا، لذا ستكون هي ما نستخدمه في الأمثلة الأخرى.

```ruby
my_lambda = lambda { puts "my lambda" }

my_other_lambda = -> { puts "hello from the other side" }
```

ولاستدعاء lambda تستدعي الدالة `#call` فقط.

```ruby
my_lambda = -> { puts "high five" }
my_lambda.call
# => high five
```

وإذا أردت قبول وسائط في lambda لديك، فأمامك خياران، ويعتمد الخيار الذي تستخدمه على كيفية تصريحك عن lambda. فإذا استخدمت صيغة stabby lambda وهي `->` فإنك تستخدم `()` لتسمية معاملاتك. وإذا استخدمت الكلمة المفتاحية `lambda`، فإنك تستخدم الأنبوبين `||` داخل الكتلة.

```ruby
my_name = ->(name) { puts "hello #{name}" }

my_age = lambda { |age| puts "I am #{age} years old" }


my_name.call("tim")
#=> hello tim
my_age.call(78)
#=> I am 78 years old
```

ومن الأمور الغريبة التي ينبغي ملاحظتها في الـ lambdas أن هناك طرقًا عديدة يمكنك بها استدعاءها.

```ruby
my_name = ->(name) { puts "hello #{name}" }

my_name.call("tim")
my_name.("tim")
my_name["tim"]
my_name.=== "tim"
```

ومن الأفضل على الأرجح الالتزام باستخدام `#call`.

### البروكس (Procs) {#procs}

الـ proc مجرد كائن يمكنك استخدامه لتخزين الكتل وتمريرها كالمتغيرات. وإذا كنت تظن أن هذا يشبه lambda بعض الشيء، فأنت محق. ففي الواقع، لا توجد فئة lambda خاصة. فاللامدا في الحقيقة مجرد نوع من كائنات proc لكن بسلوكيات متميزة سنغطيها بعد قليل.

تصرّح عن proc جديد بالطريقة نفسها التي تنشئ بها أي كائن في Ruby، باستخدام `new`.

```ruby
a_proc = Proc.new { puts "this is a proc" }

a_proc.call
#=> this is a proc
```

أو يمكنك ببساطة استخدام 'proc'

```ruby
a_proc = proc { puts "this is a proc" }

a_proc.call
#=> this is a proc
```

وتُعلَن الوسائط داخل أنبوبين `||`

```ruby
a_proc = Proc.new { |name, age| puts "name: #{name} --- age: #{age}" }

a_proc.call("tim", 80)
#=> name: tim --- age: 80
```

### الـ Procs مقابل الـ Lambdas {#procs-vs-lambdas}

ليس هناك الكثير في إنشاء procs لم تره بالفعل مع lambdas. فلماذا نستخدم أحدهما بدلًا من الآخر؟ حسنًا، هناك بعض الفروق الرئيسية بين procs وlambdas قد تجعل اختيار أحدهما أنسب من الآخر.

#### الوسائط {#arguments}

يتصرف الـ proc كثيرًا مثل الكتلة فيما يتعلق بالوسائط. فالـ proc لا يهتم إن مررت وسائط أقل أو أكثر مما حددت. بل لا يهتم حتى إن لم تمرر أي وسائط على الإطلاق. وسيُسند `nil` إلى أي معاملات تسميها لكنك لا تمررها وسائط.

```ruby
a_proc = Proc.new { |a, b| puts "a: #{a} --- b: #{b}" }

a_proc.call("apple")
# => a: apple --- b:
```

وهذا أيضًا هو سبب إمكانية هذا:

```ruby
nested_array = [[1, 2], [3, 4], [5, 6]]
nested_array.select {|a, b| a + b > 10 }

# => [5, 6]
```

كما ترى، حددت `#select` وسيطين `|a, b|`، وفي كل تكرار نمرر عنصرًا واحدًا من nested_array إلى الكتلة. وفي التكرار الأول يكون هذا: `[1, 2]`، وتُفكَّك هذه المصفوفة الآن تلقائيًا (إلى a = 1 وb = 2) وتُقارن قيمها كما هو محدد. ثم ننتقل إلى جولات التكرار التالية التي نمرر فيها `[3, 4]` و`[5, 6]` واحدة تلو الأخرى. ويحدث هذا لأن الكتلة `{|a, b| if a + b > 10 }` تُعامَل على أنها proc غير lambda. وهذه الخاصية لا تقتصر على `#select` بل تنطبق أيضًا على دوال `enum` أخرى مثل `#map` و`#each` وغيرهما. ويمكنك قراءة المزيد عن هذا في [توثيق الفئة Proc](https://docs.ruby-lang.org/en/3.4/Proc.html) (بالإنجليزية).

أما الـ lambda، فعلى العكس، يهتم ويُطلق خطأً إذا لم تحترم عدد المعاملات المتوقعة.

```ruby
a_lambda = lambda { |a, b| puts "a: #{a} --- b: #{b}" }

a_lambda.call("apple")
# => wrong number of Arguments (given 1, expected 2) (ArgumentError)

a_lambda.call("apple", "banana", "cake")
# => wrong number of Arguments (given 3, expected 2) (ArgumentError)
```

#### الإرجاع {#returning}

عندما تكتب إرجاعًا صريحًا داخل lambda، فإنه يرجع من كتلة lambda إلى المستدعي.

```ruby
a_lambda = -> { return 1 }

a_lambda.call
# => 1
```

أما كائن proc، فيرجع من «الدالة المحتضنة» (الدالة التي *عرّفت* الـ proc).

```ruby
def my_method
  a_proc = Proc.new { return }
  puts "this line will be printed"
  a_proc.call
  puts "this line is never reached"
end

my_method
#=> this line will be printed
```

في هذا المثال، يُستدعى الـ proc داخل الدالة التي تعرّفه. والنتيجة هي الرجوع من الدالة نفسها.

لنلقِ نظرة على مثال أكثر تعقيدًا:

```ruby
def outer_method
  a_proc = Proc.new { return }
  puts "this line will be printed"

  inner_method(a_proc)
  puts "this line is never reached"
end

def inner_method(proc)
  proc.call
  puts "this line is also never reached"
end

outer_method
#=> this line will be printed
```

هنا يُمرَّر الـ proc إلى دالة أخرى وتستدعيه تلك الدالة. وعندما تستدعي `inner_method` الـ proc، فإنه سيرجع من `outer_method`. وقد ينتج عن هذا سلوك محيّر محتمل حيث يقفز مسار الشيفرة بشكل غامض عبر سياقات مختلفة، لذا إذا أردت تعريف كتلة تستخدم `return` وتمريرها إلى دوال أخرى، فإن lambda على الأرجح خيار أفضل.

لاحظ أن تعريف proc يستخدم `return` على المستوى الأعلى سيخرج من البرنامج كليًا:

```ruby
a_proc = Proc.new { return }

a_proc.call

puts "This line won't run."
```

<div class="lesson-note lesson-note--tip" markdown="1">

#### تجنب LocalJumpError في IRB {#avoiding-localjumperror-in-irb}

إذا شغّلت proc فيه return في المستوى الأعلى في IRB، فسيُطلق الخطأ `LocalJumpError`. لكن هذا السلوك خاص بطريقة عمل عملية IRB، وتشغيله من ملف سيعمل كما هو موصوف أعلاه.

</div>

### أوجه التشابه {#similarities}

الآن وقد غطينا بعض الفروق الكبيرة بين procs وlambdas، هناك بعض أوجه التشابه التي نحتاج إلى تغطيتها.

#### الوسائط الافتراضية {#default-arguments}

يدعم كل من procs وlambdas الوسائط الافتراضية بالطريقة نفسها التي تدعمها بها دوال Ruby:

```ruby
my_proc = Proc.new { |name="bob"| puts name }

my_proc.call
# => bob

my_lambda = ->(name="r2d2") { puts name }

my_lambda.call
# => r2d2
```

#### معاملات الدوال {#method-parameters}

يمكن استخدام كل من procs وlambdas وسائط لدالة.

```ruby
def my_method(useful_arg)
  useful_arg.call
end

my_lambda = -> { puts "lambda" }
my_proc = Proc.new { puts "proc" }

my_method(my_lambda)
# => lambda

my_method(my_proc)
# => proc
```

### التقاط الكتل {#capturing-blocks}

الآن وقد عرفنا كيف تعمل procs وlambdas، كيف يمكن تطبيق هذا على الكتل؟ كما تعلمنا، الكتل مثل دوال صغيرة مجهولة. لكن ماذا لو أردنا التقاط مرجع لتلك الكتلة لنفعل بها شيئًا؟ ربما نحتاج إلى استقبال الكتلة الآن في دالتنا وتخزينها في متغير نسخة لاستدعائها لاحقًا.

تتيح لنا Ruby التقاط الكتل في تعريف الدالة بوصفها وسيطًا خاصًا باستخدام `&`.

```ruby
def cool_method(&my_block)
  my_block.call
end

cool_method { puts "cool" }
```

وإذا كانت دالتك تسمّي معاملات أخرى، فينبغي أن يأتي المعامل `&` الذي يلتقط الكتلة دائمًا أخيرًا.

ويُعرف التقاط كتلة بـ `&` بالكتلة الصريحة (explicit block). وعندما لا تسمّيها في قائمة معاملاتك، فإنها تُعرف بالكتلة الضمنية (implicit block).

ومن الأمور الأخرى التي ينبغي ملاحظتها أنه حتى عندما تلتقط كتلة باستخدام `&`، فلا يزال بإمكانك استخدام `yield` بدلًا من `#call` للتمرير إلى الكتلة. لكن هذا سيجعل الدالة غير واضحة نوعًا ما، لذا لا يُوصى به.

فكيف يعمل هذا؟ حسنًا، في الواقع صيغة الالتقاط `&` لا يلزم استخدامها على الكتل فقط. فما يحدث عند استخدام `&` هو أن Ruby تستدعي دالة اسمها `#to_proc` على أي شيء مُسند إلى ذلك المتغير. وفي المثال أعلاه، يُسند استخدام `&` الكتلة إلى `my_block` ثم يستدعي `#to_proc` عليها، مما ينشئ كائن proc. ولهذا يمكنك استخدام `#call` عليه.

ربما رأيت أو استخدمت شيفرة كالتالية

```ruby
arr = ["1", "2", "3"]

arr.map(&:to_i)
# => [1, 2, 3]
```

ما يحدث في الخلفية أن `#to_proc` تُستدعى على الرمز `:to_i`. ويمكنك الاطلاع على [ما تفعله #to_proc](https://docs.ruby-lang.org/en/3.4/Symbol.html#method-i-to_proc) (بالإنجليزية) في توثيق Ruby. فهي تُرجع كائن proc يستجيب للدالة المعطاة المشار إليها بالرمز. وهكذا، هنا، تمرّر `#map` كل قيمة في المصفوفة إلى كائن proc، الذي يستدعي `#to_i` عليها.

(نعم، يمكن تمرير أسماء دوال مثل `#to_i` باستخدام الرموز. وهذا خارج نطاق هذا الدرس، لكن اطّلع على [توثيق #send](https://docs.ruby-lang.org/en/3.4/Object.html#method-i-send) (بالإنجليزية) إن كنت مهتمًا، وعلى مقالة Stack Overflow هذه عن [كيف تُستخدم #send و#to_i معًا](https://stackoverflow.com/questions/14881125/what-does-to-proc-method-mean) (بالإنجليزية) لكي يعمل `arr.map(&:to_i)`.)

ويعمل `&` أيضًا في الاتجاه الآخر. فيمكنك وضعه قبل كائن proc فيحوّله إلى كتلة ويمرر الكتلة إلى الدالة المستدعاة.

```ruby
def cool_method
  yield
end

my_proc = Proc.new { puts "proc party" }

cool_method(&my_proc)
# => proc party
```

ولو حاولت استدعاء `cool_method(my_proc)` دون `&` فستحصل على خطأ لأن الدالة لم تكن تتوقع وسائط لكنك زوّدتها بواحد. وبالمثل، إذا كانت لديك دالة تسمّي معاملًا وحاولت استدعاءها بـ proc محوَّل إلى كتلة، فستحصل على خطأ.

```ruby
def cool_method(an_arg)
  an_arg.call
end

a_proc = Proc.new { puts "procodile hunter" }

cool_method(&a_proc) # Converting the proc object to a block

# => ArgumentError (wrong number of arguments (given 0, expected 1))
```

وكما قلنا سابقًا، فإن استخدام `&` على proc عند استدعاء دالة يحوّله إلى كتلة قبل تمريره إلى الدالة. فهو لم يعد وسيطًا مسمى للدالة، ولهذا نحصل على `ArgumentError` في المثال أعلاه.

### الخلاصة {#wrapping-up}

تُستخدم الكتل في كل مكان في Ruby. وستجد حالات استخدام كثيرة، وسترى استخدامها على نطاق واسع في مكتبات الشيفرة. فهي تتيح لمستدعي الدوال تمرير بعض المعلومات السياقية التي قد يصعب تمريرها لولاها دون وجود دوال كثيرة للتعامل مع السيناريوهات المختلفة.

وبعد استيعاب المعلومات في هذا الدرس، ستصبح سيد الكتل والـ procs والـ lambdas، قادرًا على صياغة شيفرة Ruby جميلة بسهولة.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. تقدم هذه المقالة [ملخصًا جيدًا للكتل والـ procs والـ lambdas](https://www.rubyguides.com/2016/02/ruby-procs-and-lambdas/) (بالإنجليزية).
1. اقرأ هذه [المقالة عن الـ lambdas في Ruby](https://www.honeybadger.io/blog/using-lambdas-in-ruby/) (بالإنجليزية) التي تغطي أيضًا الكثير مما استخدمناه هنا. وقد أعجبنا كثيرًا القسم الصغير عن استخدام الـ lambdas بوصفها تجزئات ومصفوفات محسوبة. حالة استخدام رائعة.

</div>
