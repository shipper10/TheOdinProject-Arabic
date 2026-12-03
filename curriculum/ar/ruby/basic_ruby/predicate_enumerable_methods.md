### مقدمة {#introduction}

في الدرس السابق، تعلمت عن بعض دوال enumerable المفيدة جدًا مثل `#each` و`#map` و`#select`. وفي هذا الدرس، سنتعلم عن *مزيد* من دوال enumerable! هورا! الحفلة لا تنتهي أبدًا هنا في The Odin Project!

ونركز هذه المرة على مجموعة فرعية محددة من دوال enumerable: **دوال enumerable المسندة (predicate enumerable methods)**. ينبغي أن تتذكر من درس الدوال أن دالة المسند يُشار إليها بعلامة استفهام (`?`) في نهاية اسم الدالة وتُرجع إما `true` أو `false`. ومرة أخرى، لن نمر على جميع دوال enumerable المسندة، لذا احرص على الاطلاع على [توثيق Ruby](https://docs.ruby-lang.org/en/3.4/) (بالإنجليزية) لترى ما الذي تقدمه أيضًا [Enumerable](https://docs.ruby-lang.org/en/3.4/Enumerable.html) (بالإنجليزية).

وفي جميع أمثلة هذا الدرس، لك مطلق الحرية في التجريب في irb أو أي بيئة REPL مناسبة عبر الإنترنت لتكوّن إحساسًا أفضل بكيفية عملها.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- وصف ما هي دالة enumerable المسندة.
- شرح كيف تعمل الدالة `#include?`.
- شرح كيف تعمل الدالة `#any?`.
- شرح كيف تعمل الدالة `#all?`.
- شرح كيف تعمل الدالة `#none?`.

### الدالة include? {#the-include-method}

تعمل الدالة `#include?` تمامًا كما تتوقع. فإذا أردنا معرفة ما إذا كان عنصر معين موجودًا في مصفوفة، يمكننا استخدام الدالة `#include?`. وتُرجع هذه الدالة `true` إذا كان العنصر الذي تمرره وسيطًا إلى `#include?` موجودًا في المصفوفة أو التجزئة؛ وإلا فستُرجع `false`.

أولًا، لنستكشف كيف كنا سنحقق ذلك بالدالة `#each`:

```ruby
numbers = [5, 6, 7, 8]
element = 6
result = false

numbers.each do |number|
  if number == element
    result = true
    break
  end
end

result
# => true

element = 3
result = false

numbers.each do |number|
  if number == element
    result = true
    break
  end
end

result
#=> false
```

<div class="lesson-note" markdown="1">

#### الخروج من الحلقة {#breaking-out-of-the-loop}

إن لاحظت، فهناك عبارة `break` في الشرط `if` كي تتوقف الحلقة عن التنفيذ بمجرد العثور على العدد. وإلا فإنها ستظل تمر على جميع الأعداد في المصفوفة، وهذا غير مطلوب لأننا عثرنا بالفعل على العنصر.

</div>

وباستخدام `#include?`، يمكن تبسيط هذه الشيفرة كثيرًا:

```ruby
numbers = [5, 6, 7, 8]

numbers.include?(6)
#=> true

numbers.include?(3)
#=> false
```

ولمثال آخر، لنعد إلى المصفوفتين `friends` و`invited_friends` من الدرس السابق:

```ruby
friends = ['Sharon', 'Leo', 'Leila', 'Brian', 'Arun']

invited_list = friends.select { |friend| friend != 'Brian' }

invited_list.include?('Brian')
#=> false
```

### الدالة any? {#the-any-method}

ربما تستطيع أيضًا تخمين ما تفعله الدالة `#any?`. فهي تُرجع `true` إذا كان *أي* عنصر في مصفوفتك أو تجزئتك يطابق الشرط داخل الكتلة؛ وإلا فستُرجع `false`.

لنفترض أننا نريد معرفة ما إذا كان هناك أي عدد أكبر من 500 أو أصغر من 20 في مصفوفة أعداد. أولًا، لنرَ كيف يمكننا تحقيق ذلك باستخدام `#each`.

```ruby
numbers = [21, 42, 303, 499, 550, 811]
result = false

numbers.each do |number|
  if number > 500
    result = true
    break
  end
end

result
#=> true

numbers = [21, 42, 303, 499, 550, 811]
result = false

numbers.each do |number|
  if number < 20
    result = true
    break
  end
end

result
#=> false
```

وباستخدام `#any?`، يمكن تبسيط هذه الشيفرة كثيرًا:

```ruby
numbers = [21, 42, 303, 499, 550, 811]

numbers.any? { |number| number > 500 }
#=> true

numbers.any? { |number| number < 20 }
#=> false
```

### الدالة all? {#the-all-method}

الدالة `all?` أيضًا بديهية إلى حد كبير. فهي لا تُرجع `true` إلا إذا طابقت *جميع* العناصر في مصفوفتك أو تجزئتك الشرط الذي وضعته داخل الكتلة؛ وإلا فستُرجع `false`.

لنفترض أننا نريد فحص ما إذا كانت جميع الكلمات في قائمتنا أطول من 3 أحرف أو 6 أحرف. أولًا، لنرَ كيف يمكننا تحقيق ذلك باستخدام `#each`:

```ruby
fruits = ["apple", "banana", "strawberry", "pineapple"]
matches = []
result = false

fruits.each do |fruit|
  if fruit.length > 3
    matches.push(fruit)
  end
end

result = fruits.length == matches.length
result
#=> true

fruits = ["apple", "banana", "strawberry", "pineapple"]
matches = []
result = false

fruits.each do |fruit|
  if fruit.length > 6
    matches.push(fruit)
  end
end

result = fruits.length == matches.length
result
#=> false
```

وباستخدام `#all?`، يمكن تبسيط هذه الشيفرة كثيرًا:

```ruby
fruits = ["apple", "banana", "strawberry", "pineapple"]

fruits.all? { |fruit| fruit.length > 3 }
#=> true

fruits.all? { |fruit| fruit.length > 6 }
#=> false
```

ملاحظة خاصة ينبغي وضعها في بالك أثناء تصحيح الأخطاء: ستُرجع `#all?` القيمة `true` افتراضيًا ما لم تُرجع الكتلة `false` أو `nil`. لذا إذا استدعيت `#all?` على مصفوفة أو تجزئة فارغة (أي لا توجد عناصر لتقيّمها الكتلة)، فستُرجع `true`.

### الدالة none? {#the-none-method}

كما قد تتوقع، تُرجع `#none?` القيمة `true` فقط إذا لم يطابق الشرط في الكتلة *أيًّا* من العناصر في مصفوفتك أو تجزئتك؛ وإلا فستُرجع `false`.

أولًا، لنرَ كيف يمكن تحقيق ذلك باستخدام `#each`. ستلاحظ أن هذا النهج مشابه جدًا لما فعلناه مع `#all?`.

```ruby
fruits = ["apple", "banana", "strawberry", "pineapple"]
result = false

fruits.each do |fruit|
  if fruit.length > 10
    result = false
    break
  end

  result = true
end

result
#=> true

fruits = ["apple", "banana", "strawberry", "pineapple"]
result = false

fruits.each do |fruit|
  if fruit.length > 6
    result = false
    break
  end

  result = true
end

result
#=> false
```

وباستخدام `#none?`، يمكن تبسيط هذا كثيرًا:

```ruby
fruits = ["apple", "banana", "strawberry", "pineapple"]

fruits.none? { |fruit| fruit.length > 10 }
#=> true

fruits.none? { |fruit| fruit.length > 6 }
#=> false
```

### الدالة one? {#the-one-method}

لدى Ruby دوال لفحص ما إذا كانت جميع العناصر في مصفوفة أو أي منها أو لا شيء منها يطابق شرطًا. لكن ماذا لو احتجت إلى تطابق واحد بالضبط، لا أكثر ولا أقل؟ Ruby تغطي هذا بالدالة `#one?`، التي تُرجع true إذا قُيِّمت الكتلة إلى true لعنصر واحد بالضبط.

```ruby
fruits = ["apple", "banana", "strawberry", "pineapple"]

fruits.one? { |fruit| fruit.length > 9 }
#=> true

fruits.one? { |fruit| fruit.length > 2 }
#=> false
```

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

  1. اقرأ [How to Use Ruby Any, All, None, and One](https://www.rubyguides.com/2018/10/any-all-none-one/) (بالإنجليزية) للاطلاع على شروح بديلة لدوال enumerable المسندة.
  1. أكمل تمارين دوال enumerable المسندة من [مستودع ruby-exercises](https://github.com/TheOdinProject/ruby-exercises) (بالإنجليزية) الذي استنسخته سابقًا.

</div>
