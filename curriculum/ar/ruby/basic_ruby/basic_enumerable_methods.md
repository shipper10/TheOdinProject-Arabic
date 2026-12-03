### مقدمة {#introduction}

تعلمت في الدروس السابقة عن الحلقات والمصفوفات والتجزئات. وستكتشف قريبًا أنك ستضطر إلى كثير من التكرار (iteration، أي الدوران أو تكرار شيء عدة مرات) على المجموعات بصفتك مطورًا، لدرجة أنك ستصاب بالدوار. هل تذكر نهج **DRY (لا تكرر نفسك)** في البرمجة الذي تحدثنا عنه في درس الدوال؟ حسنًا، تُبقي Ruby التكرار جافًّا (DRY) عبر شيء يسمى الـ enumerables.

**الـ Enumerables** مجموعة من الدوال المدمجة المريحة في Ruby وهي مضمنة في كل من المصفوفات والتجزئات. هناك بعض أنماط التكرار التي ستجد نفسك تفعلها مرارًا وتكرارًا، مثل تحويل عناصر مجموعاتك والبحث فيها واختيار مجموعات فرعية منها. وقد صُممت الـ enumerables لتسهيل تنفيذ أنماط التكرار هذه (ومن ثم تسهيل حياتك مطورًا) إلى حد كبير جدًا.

سنمرّ على دوال enumerable التي ستستخدمها وتراها في الغالب في الحياة العملية. وهذه بالتأكيد ليست قائمة شاملة، لذا احرص على الاطلاع على [توثيق Ruby](https://docs.ruby-lang.org/en/3.4/) (بالإنجليزية) لترى ما الذي تقدمه أيضًا [الوحدة Enumerable](https://docs.ruby-lang.org/en/3.4/Enumerable.html) (بالإنجليزية).

وفي جميع أمثلة هذا الدرس، لك مطلق الحرية في التجريب في irb أو أي بيئة REPL مناسبة عبر الإنترنت لتكوّن إحساسًا أفضل بكيفية عملها.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- شرح كيف تعمل الدالتان `#each` و`#each_with_index` وكيف تختلفان.
- شرح كيف تعمل الدالة `#map`.
- شرح كيف تعمل الدالة `#select`.
- شرح كيف تعمل الدالة `#reduce`.
- وصف الفروق بين استخدام `do...end` و`{...}`.
- شرح ما هي دالة الانفجار (bang method) ولماذا تُعدّ أو لا تُعدّ من أفضل الممارسات.

### الحياة قبل الـ Enumerables {#life-before-enumerables}

لنفترض أنك أردت إعداد قائمة مدعوين لحفلة عيد ميلادك باستخدام المصفوفة `friends` لديك، لكنك لا تريد دعوة صديقك Brian لأنه مجنون قليلًا في الحفلات ويشرب دائمًا أكثر من اللازم.

باستخدام الحلقات التي تعلمتها حتى الآن، قد تفعل شيئًا كهذا:

```ruby
friends = ['Sharon', 'Leo', 'Leila', 'Brian', 'Arun']
invited_list = []

for friend in friends do
  if friend != 'Brian'
  invited_list.push(friend)
  end
end

invited_list #=> ["Sharon", "Leo", "Leila", "Arun"]
```

**تحذير:** الكلمة `do` اختيارية في حلقة for في Ruby وقد تسبب مشكلات إذا استُخدمت في IRB

هذا ليس صعبًا جدًا، لكن تخيّل أن عليك فعل ذلك لكل حفلة تقيمها من الآن حتى نهاية الزمان! وقد يكون أسهل أن تتوقف عن مخالطة Brian.

وباستخدام الدالة `#select` من دوال enumerable (التي سنتناولها بتفصيل أكبر لاحقًا)، يمكنك تغيير الشيفرة أعلاه إلى هذه:

```ruby
friends = ['Sharon', 'Leo', 'Leila', 'Brian', 'Arun']

friends.select { |friend| friend != 'Brian' }
 #=> ["Sharon", "Leo", "Leila", "Arun"]
```

أو، بشكل أفضل وأكثر مباشرة:

```ruby
friends = ['Sharon', 'Leo', 'Leila', 'Brian', 'Arun']

friends.reject { |friend| friend == 'Brian' }
 #=> ["Sharon", "Leo", "Leila", "Arun"]
```

لقد اختصرت للتو برنامجًا كان من 8 أسطر إلى سطرين. مذهل! تخيّل كل الوقت الذي ستوفره الآن في فرز قوائم مدعويك.

### الدالة each {#the-each-method}

الدالة `#each` هي جدّ دوال enumerable. إنها تشبه Chuck Norris قليلًا: تستطيع فعل أي شيء. لكن كما سترى في هذا الدرس، فإن مجرد قدرتك على استخدام `#each` لفعل أي شيء تقريبًا لا يعني أنها دائمًا الأداة الأفضل أو الأكفأ لهذه المهمة.

استدعاء `#each` على مصفوفة سيمرّ على تلك المصفوفة ويمرّر (yield) كل عنصر إلى كتلة شيفرة (code block)، حيث يمكن تنفيذ مهمة:

```ruby
friends = ['Sharon', 'Leo', 'Leila', 'Brian', 'Arun']

friends.each { |friend| puts "Hello, " + friend }

#=> Hello, Sharon
#=> Hello, Leo
#=> Hello, Leila
#=> Hello, Brian
#=> Hello, Arun

#=> ["Sharon", "Leo", "Leila", "Brian" "Arun"]
```

لنحلل هذه الصيغة:

- `friends` هي المصفوفة التي تحتوي على سلاسل نصية بأسماء أصدقائك.
- `.each` هي دالة enumerable التي تستدعيها على مصفوفتك `friends`.
- `{ |friend| puts "Hello, " + friend }` هي **كتلة (block)**، وتُنفَّذ الشيفرة داخل هذه الكتلة لكل عنصر في مصفوفتك. ولأن لدينا 5 أصدقاء في مصفوفتنا، ستُنفَّذ هذه الكتلة 5 مرات، مرة لكل عنصر من العناصر الخمسة.
- داخل الكتلة، ستلاحظ وجود `|friend|`، وتُعرف باسم **متغير الكتلة (block variable)**. وهذا هو العنصر من مصفوفتك الذي تمر عليه الكتلة حاليًا. يمكنك استخدام أي اسم متغير تراه مفيدًا هنا؛ ففي هذا المثال كان بإمكاننا استخدام `|x|`، لكن `|friend|` أكثر وصفًا لماهية كل عنصر. وفي التكرار الأول، ستكون قيمة `|friend|` هي `'Sharon'`؛ وفي التكرار الثاني ستكون قيمتها `'Leo'`؛ وفي الثالث `'Leila'`؛ وهكذا حتى تصل إلى نهاية المصفوفة.

ماذا لو كانت الكتلة التي تريد تمريرها إلى دالة تتطلب منطقًا أكثر مما يتسع له سطر واحد؟ تبدأ بالنقصان في قابلية القراءة وتبدو غير عملية. وللكتل متعددة الأسطر، فإن أفضل الممارسات المقبولة عمومًا هي تغيير الصيغة لاستخدام `do...end` بدلًا من `{...}`:

```ruby
my_array = [1, 2]

my_array.each do |num|
  num *= 2
  puts "The new number is #{num}."
end

#=> The new number is 2.
#=> The new number is 4.

#=> [1, 2]
```

وتعمل `#each` أيضًا مع التجزئات بوظيفة إضافية قليلة. فبشكل افتراضي، سيمرّر كل تكرار المفتاح والقيمة إلى الكتلة كلًا على حدة أو معًا (بوصفهما مصفوفة) بحسب كيفية تعريفك لمتغير الكتلة:

```ruby
my_hash = { "one" => 1, "two" => 2 }

my_hash.each { |key, value| puts "#{key} is #{value}" }

#=> one is 1
#=> two is 2
#=> { "one" => 1, "two" => 2}
```

```ruby
my_hash.each { |pair| puts "the pair is #{pair}" }

#=> the pair is ["one", 1]
#=> the pair is ["two", 2]
#=> { "one" => 1, "two" => 2}
```

ربما لاحظت في أمثلة الشيفرة أعلاه أن `#each` تُرجع المصفوفة أو التجزئة الأصلية بصرف النظر عما يحدث داخل كتلة الشيفرة. وهذا أمر مهم ينبغي وضعه في الحسبان عند تصحيح شيفرتك لأنه قد يسبب بعض الالتباس.

خذ هذه الشيفرة مثالًا:

```ruby
friends = ['Sharon', 'Leo', 'Leila', 'Brian', 'Arun']

friends.each { |friend| friend.upcase }

#=> ['Sharon', 'Leo', 'Leila', 'Brian', 'Arun']
```

قد تتوقع أن تُرجع هذه `['SHARON', 'LEO', 'LEILA', 'BRIAN', 'ARUN']`، لكنك مخطئ، بل مخطئ تمامًا. فهي في الواقع تُرجع المصفوفة الأصلية التي استدعيت عليها `#each`. أنت *ما زلت* غير مدعو يا Brian.

### الدالة each_with_index {#the-eachwithindex-method}

هذه الدالة تكاد تطابق `#each`، لكنها توفر بعض الوظائف الإضافية بتمرير **متغيري كتلة** بدلًا من واحد أثناء المرور على مصفوفة. فقيمة المتغير الأول هي العنصر نفسه، بينما قيمة المتغير الثاني هي فهرس ذلك العنصر داخل المصفوفة. وهذا يتيح لك فعل أشياء أكثر تعقيدًا قليلًا.

فمثلًا، إذا أردنا طباعة كلمة واحدة من كل كلمتين فقط من مصفوفة سلاسل نصية، فيمكننا تحقيق ذلك هكذا:

```ruby
fruits = ["apple", "banana", "strawberry", "pineapple"]

fruits.each_with_index { |fruit, index| puts fruit if index.even? }

#=> apple
#=> strawberry
#=> ["apple", "banana", "strawberry", "pineapple"]
```

وكما هو الحال مع الدالة `#each`، فإن `#each_with_index` تُرجع المصفوفة الأصلية التي استُدعيت عليها.

### الدالة map {#the-map-method}

هل تذكر عندما حاولنا استخدام `#each` لكتابة أسماء جميع أصدقائك بأحرف كبيرة؟ للتذكير، هذه هي الشيفرة التي جربناها:

```ruby
friends = ['Sharon', 'Leo', 'Leila', 'Brian', 'Arun']

friends.each { |friend| friend.upcase }

#=> ['Sharon', 'Leo', 'Leila', 'Brian', 'Arun']
```

كما نرى، تُرجع `#each` المصفوفة الأصلية، لكن هذا ليس ما نريده. نحن نريد أحرفًا كبيرة!

لنعدّل شيفرة `#each` لدينا لنجعلها تعمل:

```ruby
friends = ['Sharon', 'Leo', 'Leila', 'Brian', 'Arun']
shouting_at_friends = []

friends.each { |friend| shouting_at_friends.push(friend.upcase) }
#=> ['Sharon', 'Leo', 'Leila', 'Brian', 'Arun']

shouting_at_friends #=> ['SHARON', 'LEO', 'LEILA', 'BRIAN', 'ARUN']
```

إنها تعمل! لكن الأمر استغرق جهدًا إضافيًا لا بأس به. فقد اضطررنا إلى إضافة مصفوفة أخرى تستطيع تخزين العناصر المحوَّلة. وبدأت هذه الشيفرة تبدو أثقل وأشبه بشكل مريب بمثال حلقة `for` في القسم الأول الذي نحاول الابتعاد عنه.

ولحسن الحظ، لدينا دالة enumerable المسماة `#map` لتنقذنا من بؤسنا!

تحوّل الدالة `#map` (وتسمى أيضًا `#collect`) كل عنصر من مصفوفة وفقًا للكتلة التي تمررها إليها وتُرجع العناصر المحوَّلة في مصفوفة جديدة. وقد تبدو `#map` محيّرة في البداية، لكنها مفيدة للغاية. وسنمر على عدة أمثلة وحالات استخدام، ينبغي أن تساعدك على فهم كيف ومتى يمكنك استخدام قوة enumerable هذه في الخير.

أولًا، لنستخدم `#map` لتحسين شيفرتنا التي تحوّل أسماء جميع أصدقائنا إلى أحرف كبيرة:

```ruby
friends = ['Sharon', 'Leo', 'Leila', 'Brian', 'Arun']

friends.map { |friend| friend.upcase }
#=> `['SHARON', 'LEO', 'LEILA', 'BRIAN', 'ARUN']`
```

عدنا إلى سطرين من الشيفرة! أليس هذا جميلًا؟

ربما بدأت تجوع الآن من كل هذا التعلم المكثف وتريد تغيير طلبك من McDonald's من الحجم المتوسط إلى الحجم الكبير جدًا. مع `#map` و[`#gsub`](https://docs.ruby-lang.org/en/3.4/String.html#method-i-gsub) (بالإنجليزية)، هذا سهل جدًا:

```ruby
my_order = ['medium Big Mac', 'medium fries', 'medium milkshake']

my_order.map { |item| item.gsub('medium', 'extra large') }
#=> ["extra large Big Mac", "extra large fries", "extra large milkshake"]
```

وربما قررت أن الوقت قد حان لترتيب أمورك المالية، وتريد خصم دفعات إيجارك من راتبك على مدى الأشهر القليلة الماضية لتتأكد من أنك لم تنفق كل ما تبقى من مالك على وجبات Big Mac الكبيرة جدًا:

```ruby
salaries = [1200, 1500, 1100, 1800]

salaries.map { |salary| salary - 700 }
#=> [500, 800, 400, 1100]
```

كلما أردت إرجاع مصفوفة جديدة بنتائج تشغيل كتلة الشيفرة لديك، فإن `#map` هي الدالة المناسبة لك!

### الدالة select {#the-select-method}

لقد رأيت بالفعل الدالة `#select` وهي تعمل في بداية هذا الدرس في سعينا إلى جعل Brian منبوذًا.

تمرّر الدالة `#select` (وتسمى أيضًا `#filter`) كل عنصر في مصفوفة إلى كتلة وتُرجع مصفوفة جديدة تحتوي فقط على العناصر التي قُيِّم الشرط الذي وضعته في الكتلة بالنسبة إليها إلى `true`.

أولًا، لنستكشف كيف كنا سننجز الشيء نفسه باستخدام `#each`:

```ruby
friends = ['Sharon', 'Leo', 'Leila', 'Brian', 'Arun']
invited_list = []

friends.each do |friend|
  if friend != 'Brian'
    invited_list.push(friend)
  end
end

invited_list
 #=> ["Sharon", "Leo", "Leila", "Arun"]
```

وباستخدام دالتنا الجديدة اللامعة `#select`، يمكن تبسيط هذه الشيفرة إلى سطرين:

```ruby
friends = ['Sharon', 'Leo', 'Leila', 'Brian', 'Arun']

friends.select { |friend| friend != 'Brian' }

 #=> ["Sharon", "Leo", "Leila", "Arun"]
```

الآن وقد استبعدنا Brian، يمكننا إرسال الدعوات! لنفترض أن الأصدقاء الذين دعوتهم إلى حفلتك ردّوا عليك، وأن ردودهم كلها مسجلة في تجزئة. لنستخدم `#select` لنرى من سيأتي. تذكّر أنك عندما تستخدم دالة enumerable مع تجزئة، فعليك إعداد متغيري كتلة للمفتاح والقيمة معًا:

```ruby
responses = { 'Sharon' => 'yes', 'Leo' => 'no', 'Leila' => 'no', 'Arun' => 'yes' }
responses.select { |person, response| response == 'yes'}
#=> {"Sharon"=>"yes", "Arun"=>"yes"}
```

يبدو أن Sharon وArun فقط يستطيعان الحضور. ستحتاج إلى مزيد من الناس لحفلة جيدة. يبدو أن الوقت قد حان لتتصل على مضض بـ Brian، الذي تعرف أنه سيحضر دفعة من مشروب IPA الرهيب الذي يصنعه في المنزل. لعل دفعته الأخيرة تحسنت؟

### الدالة reduce {#the-reduce-method}

الدالة `#reduce` (وتسمى أيضًا `#inject`) هي ربما أصعب enumerable فهمًا على المبرمجين الجدد. فكرتها العامة أنها تأخذ مصفوفة أو تجزئة وتختزلها إلى كائن واحد. وينبغي أن تستخدم `#reduce` حين تريد الحصول على مخرج من قيمة واحدة.

ومن الأمثلة الكلاسيكية التي تفيد فيها `#reduce` الحصول على مجموع مصفوفة أعداد. أولًا، لنستكشف كيف كنا سنحقق ذلك باستخدام `#each`:

```ruby
my_numbers = [5, 6, 7, 8]
sum = 0

my_numbers.each { |number| sum += number }

sum
#=> 26
```

هذا ليس سيئًا من حيث عدد أسطر الشيفرة، لكننا اضطررنا إلى إضافة متغير محلي مؤقت (`sum`) خارج enumerable. وسيكون أفضل بكثير لو استطعنا فعل كل هذا داخل enumerable:

```ruby
my_numbers = [5, 6, 7, 8]

my_numbers.reduce { |sum, number| sum + number }
#=> 26
```

واو! ماذا؟! يحدث هنا الكثير، فلنمر على ما تفعله خطوة بخطوة.

يُعرف متغير الكتلة الأول في enumerable المسمى `#reduce` (وهو `sum` في هذا المثال) بـ**المجمِّع (accumulator)**. فنتيجة كل تكرار تُخزَّن في المجمِّع ثم تُمرَّر إلى التكرار التالي. والمجمِّع هو أيضًا القيمة التي تُرجعها الدالة `#reduce` في نهاية عملها. وبشكل افتراضي، القيمة الابتدائية للمجمِّع هي العنصر الأول في المجموعة، لذا ستكون لدينا في كل خطوة من خطوات التكرار ما يلي:

 1. التكرار 0: sum = 5 + 6 = 11
 1. التكرار 1: sum = 11 + 7 = 18
 1. التكرار 2: sum = 18 + 8 = 26

ويمكننا أيضًا تعيين قيمة ابتدائية مختلفة للمجمِّع بتمرير قيمة مباشرةً إلى الدالة `#reduce`.

```ruby
my_numbers = [5, 6, 7, 8]

my_numbers.reduce(1000) { |sum, number| sum + number }
#=> 1026
```

لننظر الآن إلى مثال أكثر تفصيلًا يوضح مدى قوة هذه الدالة. هذا المثال أكثر تعقيدًا بكثير، فلا تيأس إن لم تفهمه تمامًا في هذه المرحلة. فقط اعلم أن `#reduce` يمكنها أن توفر عليك أسطرًا كثيرة من الشيفرة في سيناريوهات معينة.

الآن بعد أن عرفت من سيأتي إلى حفلتك، عليك أن تقرر إلى أين تذهبون. أنت في الواقع لا تحب اتخاذ القرارات كثيرًا، فتطرح الأمر للتصويت بين أصدقائك.

الخيارات هي St. Mark's Bistro، وهو مكان راقٍ يناسب شخصًا متطورًا مثلك. والخيار الآخر هو Bob's Dirty Burger Shack، الذي تعرف أنه مكان Brian المفضل. وبما أنه سيأتي إلى الحفلة الآن، فمن الأفضل إدراجه خيارًا لتجنب أي جدال. وتُجمع أصوات أصدقائك في المصفوفة `votes`.

```ruby
votes = ["Bob's Dirty Burger Shack", "St. Mark's Bistro", "Bob's Dirty Burger Shack"]

votes.reduce(Hash.new(0)) do |result, vote|
  result[vote] += 1
  result
end
#=> {"Bob's Dirty Burger Shack"=>2, "St. Mark's Bistro"=>1}
```

حسنًا، ماذا حدث هنا؟ بخلاف أن Brian أفسد حفلتك. مرة أخرى.

أولًا، مررنا قيمة ابتدائية أكثر إثارة للاهتمام بكثير للمجمِّع لدينا هذه المرة. فعندما نمرر وسيطًا إلى `Hash.new`، يصبح ذلك القيمة الافتراضية عند الوصول إلى مفاتيح غير موجودة في التجزئة. فمثلًا، يمكننا قول ما يلي:

```ruby
hundreds = Hash.new(100)
hundreds["first"]         #=> 100
hundreds["mine"]          #=> 100
hundreds["yours"]         #=> 100
```

وبمجرد أن تعيّن قيمة مفتاح لتساوي شيئًا آخر، تُستبدل القيمة الافتراضية:

```ruby
hundreds = Hash.new(100)
hundreds["new"]           #=> 100
hundreds["new"] = 99
hundreds["new"]           #=> 99
```

الآن بعد أن عرفنا أن هذه التجزئة الجديدة ذات القيمة الافتراضية `0` هي المجمِّع لدينا (الذي يسمى `result` في كتلة الشيفرة)، لنرَ ما يحدث في كل تكرار:

 1. التكرار 0:
    - result = {}
    - تذكّر أن هذه التجزئة لديها بالفعل قيم افتراضية `0`، لذا فإن `result["Bob's Dirty Burger Shack"] == 0` و`result["St. Mark's Bistro"] == 0`
 1. التكرار 1:
    - تنفّذ الدالة `result["Bob's Dirty Burger Shack"] += 1`
    - result = {"Bob's Dirty Burger Shack" => 1}
 1. التكرار 2:
    - تنفّذ الدالة `result["St. Mark's Bistro"] += 1`
    - result = {"Bob's Dirty Burger Shack" => 1, "St. Mark's Bistro" => 1}
 1. التكرار 3:
    - تنفّذ الدالة `result["Bob's Dirty Burger Shack"] += 1`
    - result = {"Bob's Dirty Burger Shack" => 2, "St. Mark's Bistro" => 1}

لاحظ أن هذا المثال يُرجع تجزئة بعدة أزواج `key => value`. فمع أن النتيجة أكثر تعقيدًا، فإن `#reduce` لا تزال تُرجع كائنًا واحدًا فقط، هو تجزئة.

### دوال الانفجار (Bang methods) {#bang-methods}

ذكرنا سابقًا أن دوال enumerable مثل `#map` و`#select` تُرجع مصفوفات جديدة لكنها لا تعدّل المصفوفات التي استُدعيت عليها. وهذا مقصود في التصميم لأننا لن نريد غالبًا تعديل المصفوفة أو التجزئة الأصلية ولا نريد أن نفقد تلك المعلومات عن طريق الخطأ. فمثلًا، لو كانت دوال enumerable تغيّر المصفوفة الأصلية، فإن استخدام `#select` لاستبعاد Brian من قائمة دعواتنا سيزيله *نهائيًا* من قائمة أصدقائنا. واو! هذا جذري بعض الشيء. فقد يكون Brian مجنونًا في الحفلات، لكنه يبقى صديقنا.

ولنرى هذا المبدأ عمليًا، لنعد إلى مثال سابق كتبنا فيه أسماء جميع أصدقائنا بأحرف كبيرة:

```ruby
friends = ['Sharon', 'Leo', 'Leila', 'Brian', 'Arun']

friends.map { |friend| friend.upcase }
#=> `['SHARON', 'LEO', 'LEILA', 'BRIAN', 'ARUN']`

friends
#=> ['Sharon', 'Leo', 'Leila', 'Brian', 'Arun']
```

ترى أنه عندما نستدعي مصفوفتنا الأصلية `friends` مرة أخرى، تبقى دون تغيير.

وإذا أردت تغيير مصفوفتك `friends` بدلًا من ذلك، فيمكنك استخدام دالة الانفجار `#map!`:

```ruby
friends = ['Sharon', 'Leo', 'Leila', 'Brian', 'Arun']

friends.map! { |friend| friend.upcase }
#=> `['SHARON', 'LEO', 'LEILA', 'BRIAN', 'ARUN']`

friends
#=> `['SHARON', 'LEO', 'LEILA', 'BRIAN', 'ARUN']`
```

الآن عندما نستدعي مصفوفتنا الأصلية `friends` مرة أخرى، تُرجع القيم المتغيرة من الدالة `#map!`. فبدلًا من إرجاع مصفوفة جديدة، عدّلت `#map!` مصفوفتنا الأصلية.

وكما تتذكر من درس الدوال، يمكن التعرف بسهولة على **دوال الانفجار** من علامات التعجب (`!`) في نهاية اسمها. وجميع دوال الانفجار **هدّامة (destructive)** وتعدّل الكائن الذي تُستدعى عليه. ولكثير من دوال enumerable التي تُرجع نسخًا جديدة من المصفوفة أو التجزئة التي استُدعيت عليها نسخة بدالة انفجار متاحة، مثل `#map!` و`#select!`.

ومن الأفضل تجنب استخدام هذه الدوال مع ذلك، إذ قد تحتاج أنت أو مطور مستقبلي يعمل على شيفرتك إلى النسخة الأصلية. هل تذكر ذلك المختل النفسي العنيف الذي ينبغي أن تتوقع أنه سينتهي به الأمر إلى صيانة شيفرتك؟ ضع ذلك في بالك عند اتخاذ قرار استخدام دوال الانفجار.

### قيم الإرجاع في الـ Enumerables {#return-values-of-enumerables}

إذن، إذا لم تكن فكرة جيدة استخدام دوال الانفجار لكننا نحتاج إلى إعادة استخدام نتيجة دالة enumerable في أرجاء برنامجنا، فماذا يمكننا أن نفعل بدلًا من ذلك؟

أحد الخيارات هو وضع نتيجة دالة enumerable في متغير محلي:

```ruby
friends = ['Sharon', 'Leo', 'Leila', 'Brian', 'Arun']

invited_friends = friends.select { |friend| friend != 'Brian' }

friends
#=> ['Sharon', 'Leo', 'Leila', 'Brian', 'Arun']

invited_friends
#=> ["Sharon", "Leo", "Leila", "Arun"]
```

والخيار الأفضل هو تغليف دالة enumerable في تعريف دالة:

```ruby
friends = ['Sharon', 'Leo', 'Leila', 'Brian', 'Arun']

def invited_friends(friends)
  friends.select { |friend| friend != 'Brian' }
end

friends
#=> ['Sharon', 'Leo', 'Leila', 'Brian', 'Arun']

invited_friends(friends)
 #=> ["Sharon", "Leo", "Leila", "Arun"]
```

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

  1. اقرأ مقالة Ruby Explained عن [Map, Select, and Other Enumerable Methods](https://www.eriktrautman.com/posts/ruby-explained-map-select-and-other-enumerable-methods) (بالإنجليزية).
  1. تابع هذا الدرس التطبيقي [How to Use The Ruby Map Method](https://www.rubyguides.com/2018/10/ruby-map-method/) (بالإنجليزية) من Ruby Guides.
  1. تابع مقالة [Reducing Enumerable](https://medium.com/@baweaver/reducing-enumerable-part-one-the-journey-begins-ddc1d4108490) (بالإنجليزية) لـ Brandon Weaver.
  1. اقرأ عن كيف يمكن لـ `do...end` مقابل `{...}` أن يؤثر في الأسبقية (precedence) في [do..end vs curly braces for blocks in Ruby](https://stackoverflow.com/questions/5587264/do-end-vs-curly-braces-for-blocks-in-ruby) (بالإنجليزية).
  1. أكمل تمارين enumerable الأساسية من [مستودع ruby-exercises](https://github.com/TheOdinProject/ruby-exercises) (بالإنجليزية) الذي استنسخته سابقًا.

</div>
