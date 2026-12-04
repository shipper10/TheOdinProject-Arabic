### مقدمة {#introduction}

ربما تساءلت كيف يهيكل المبرمجون مشاريعهم. هل يضعون شيفرتهم كلها في ملف واحد؟ وإن لم يفعلوا، فكيف يستخدمون الشيفرة عبر عدة ملفات؟ هل هناك قواعد متفق عليها؟ وأنماط شائعة؟ وما هي الطريقة الأصيلة في Ruby لفعل الأشياء؟

في هذا الدرس، سنريك كيف تهيكل مشاريع Ruby الخاصة بك لتبقى قابلة للإدارة ولتساعدك وتساعد الآخرين على التنقل بسهولة في الشيفرة التي كتبتها.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- فوائد تقسيم شيفرتك إلى ملفات منفصلة.
- كيفية الاستفادة من شيفرة موجودة في ملف منفصل.
- فضاء الأسماء (namespace) والنطاق (scope) للملفات المطلوبة بـ `require`.
- ما هي اعتماديات التطوير (development dependencies).
- ما هي الجواهر (gems).
- ما هو Bundler ولماذا هو مفيد.
- ما الذي يفعله `bundle init` وما هو `Gemfile`.
- كيف تستفيد إلى أقصى حد من إضافة `Ruby LSP` في VSCode.

### الارتباك والعُرف والراحة {#confusion-convention-convenience}

تذكّر كيف كانت المشاريع التي عملت عليها في الأساسيات (Foundations) مهيكلة. فقد كانت HTML وCSS وJS كلها في ملفات منفصلة وتظهر «واحدة» في المتصفح بفضل ربط CSS وJS في ملف (أو ملفات) HTML.

ولتنظيم مشاريعك في ملفات مختلفة فوائد عملية كثيرة. وأهمها جعل شيفرتك أكثر نمطية (modular)، مما يسهّل تعديلها وفهمها كلما ازدادت تعقيدًا.

تذكّر ذلك القول القديم عن كيفية إبقاء بيئتك المادية منظمة: «لكل شيء مكان وكل شيء في مكانه». وينطبق المبدأ نفسه على مشاريع البرمجيات.

وبالنسبة لمشاريع Ruby، فإن القواعد العامة هي:

- فئة واحدة لكل ملف. في كل مرة تنشئ فئة جديدة، ينبغي أن تنشئ لها ملفًا جديدًا تعيش فيه.
- من العرف أن تضع جميع ملفات Ruby في مجلد lib. فمثلًا:

  ```text
  project_name
  ├── lib
  │   └── lovely_file_of_yours.rb
  └── main.rb
  ```

### الاستفادة من عدة ملفات {#making-use-of-multiple-files}

إذا كنت ستقسّم شيفرتك على عدة ملفات، فستحتاج أولًا إلى معرفة كيف تتأكد من إمكانية استخدام شيفرة من ملف في ملف آخر. لنتأمل بنية الملفات هذه:

```text
├── lib
│   ├── sort
│   │   ├── bogo_sort.rb
│   │   ├── bubble_sort.rb
│   │   └── merge_sort.rb
│   └── sort.rb
└── main.rb
```

هناك طريقتان رئيسيتان لفعل ذلك: `require_relative` و`require`.

#### require_relative {#requirerelative}

لنفترض أنك في طرفيتك حاليًا في جذر المشروع (المجلد الذي يحتوي على `main.rb`). ولنفترض أن محتويات `main.rb` و`lib/sort.rb` هي التالية:

```ruby
# main.rb
require_relative 'lib/sort'
```

```ruby
# lib/sort.rb
require_relative 'sort/bubble_sort'
require_relative 'sort/bogo_sort'
require_relative 'sort/merge_sort'
```

لنبدأ بكيفية تعريف التوثيق لوظيفتها:

> `require_relative(string) → true or false`
>
> تحاول Ruby تحميل المكتبة المسماة `string` نسبةً إلى المجلد الذي يحتوي على الملف الطالب. وإذا لم يكن الملف موجودًا يُطلَق الخطأ `LoadError`. وتُرجع `true` إذا حُمّل الملف و`false` إذا كان الملف قد حُمّل من قبل.

الجزء المهم هنا هو *نسبةً إلى المجلد الذي يحتوي على الملف الطالب*. وهذا يعني أنه بصرف النظر عن المكان الذي تنفذ منه الشيفرة، فإن `require_relative` تبحث عن الملف المحدد من وجهة نظر الملف الذي كُتبت فيه. فـ `main.rb` ببساطة سيذهب إلى `lib` ليجد `sort` (اللاحقة `.rb` ضمنية)، و`sort.rb` سيذهب إلى `sort` ليجد أنواع الفرز الثلاثة المختلفة تلك. بسيط بما يكفي، أليس كذلك؟

#### require {#require}

`require` أصعب قليلًا. لنأخذ *بعضًا* من التوثيق هنا:

> إذا كانت الميزة (feature) مسارًا مطلقًا (مثلًا تبدأ بـ `'/'`)، فستُحمّل الميزة مباشرةً باستخدام المسار المطلق. وإذا كانت الميزة مسارًا نسبيًا صريحًا (مثلًا تبدأ بـ `'./'` أو `'../'`)، فستُحمّل الميزة باستخدام المسار النسبي من المجلد الحالي. وإلا فسيُبحث عن الميزة في مجلدات المكتبات المدرجة في `$LOAD_PATH`.

يبدو جزء المسار المطلق مفهومًا من تلقاء نفسه. وعندما تستخدم مسارًا نسبيًا، فإن الفرق بين استخدام `require` و`require_relative` هو أن `require` تحلّه من وجهة نظر المجلد الذي تشغّل منه شيفرتك. لنغيّر مثالنا، متخيلين مرة أخرى أن طرفيتك حاليًا في جذر المشروع حيث `main.rb`:

```ruby
# main.rb
require 'lib/sort'
```

```ruby
# lib/sort.rb
require 'sort/bubble_sort'
require 'sort/bogo_sort'
require 'sort/merge_sort'
```

آه. بالطبع، خطأ، فهي لا تستطيع العثور على `lib/sort`! هذه ليست مسارات نسبية... `require_relative` الفاخرة هذه تفترض ضمنيًا أن المسارات نسبية!

```ruby
# main.rb
require './lib/sort'
```

```ruby
# lib/sort.rb
require './sort/bubble_sort'
require './sort/bogo_sort'
require './sort/merge_sort'
```

الآن تقول إنها لا تستطيع العثور على `./sort/bubble_sort`! وذلك لأنها لا تبحث عنه من وجهة نظر `sort.rb` بل من وجهة نظر `main.rb`.

ماذا عن جزء `$LOAD_PATH`؟

```ruby
# main.rb
require 'csv'

require_relative 'lib/sort'
```

ستبحث `require 'csv'` عن ملف `csv.rb` في المتغير العام `$LOAD_PATH` في Ruby، الذي يحتوي افتراضيًا على المكتبة القياسية لـ Ruby. وهناك امتدادات ملفات أخرى قد تبحث عنها، لكن هذا غير مهم في هذه المرحلة، فقط تذكّر أن `require` تبحث عن بعض الامتدادات مثل `.rb` دون الحاجة إلى تصريحها صراحةً. وإضافةً إلى ذلك، إذا لم تجد ذلك الملف في `$LOAD_PATH`، فستبحث في الجواهر المثبتة (المزيد عنها لاحقًا) لترى إن كان الملف هناك.

وكلا النهجين (`require` و`require_relative`) سينفذان الملف، مما يتيح لك استخدام محتوياته. وإذا حاولت طلب شيء للمرة الثانية، فلن يحدث شيء وستُرجع تلك الـ `require` القيمة `false`.

والعرف أن `require_relative` تُستخدم لشيفرتك الخاصة بينما تُستخدم `require` للأشياء خارجها، مثل الجواهر التي يعتمد عليها تطبيقك.

وفائدة هذا النهج أنك لا تحتاج إلى حفظ كل الشيفرة الخاصة بجزء من تطبيقك في ملف واحد. لنفترض أن هذه هي بنية ملفاتك:

```text
├── lib
│   ├── flight.rb
│   ├── hotel.rb
│   └── airport.rb
└── main.rb
```

وهذه محتويات ملفاتك:

```ruby
# lib/airport.rb
class Airport
  def introduce
    puts "I'm at the airport!"
  end
end
```

```ruby
# lib/flight.rb
class Flight
  def introduce
     puts "I'm on the flight!"
  end
end
```

```ruby
# lib/hotel.rb
class Hotel
  def introduce
     puts "I'm at the hotel!"
  end
end
```

```ruby
# main.rb
require_relative 'lib/airport'
require_relative 'lib/flight'
require_relative 'lib/hotel'

Airport.new.introduce
#=> I'm at the airport!

Flight.new.introduce
#=> I'm on the flight!

Hotel.new.introduce
#=> I'm at the hotel!
```

فبدلًا من تعريف الفئتين `Flight` و`Hotel` داخل `airport.rb`، يمكننا فعل ذلك في ملفات منفصلة. ومن المعتاد طلب جميع الملفات في ملفك الأعلى، مثل `main.rb` هنا. وهذا يتيح لأي شخص أن يحصل على `main.rb` فقط ويحصل على شيفرتك بالكامل حيث يحتاجها. وبحسب احتياجاته، سيستخدم طريقة مناسبة لتحميل ذلك الملف.

ومن الأمور الأخرى التي ينبغي وضعها في الاعتبار أن المتغيرات المحلية لا تُحمَّل، فإذا كان في `airport.rb` متغير محلي `coolest_airports`، فإن محاولة الوصول إليه في `main.rb` ستُطلق خطأً. أما الثوابت فتُحمَّل، لذا يمكنك الوصول إليها.

#### فضاءات الأسماء (Namespaces) {#namespaces}

من الأمور المهمة التي ينبغي وضعها في الاعتبار أن جميع الشيفرة المطلوبة توضع في فضاء الأسماء نفسه. وهذا يعني أنه إذا كانت لديك الأسماء نفسها للدوال والوحدات والفئات وغيرها، فستُضاف معًا بالترتيب الذي طُلبت به. فمثلًا، لنفترض أنك وصديقك استخدمتما اسم الدالة نفسه وأنك تحاول استخدام شيفرته وشيفرتك (ولتبسيط الأمر، لنفترض أن جميع الملفات في المجلد نفسه):

```ruby
# not_so_green.rb
def food_opinion(food)
  "#{food} is awesome!"
end
```

```ruby
# scheals.rb
def food_opinion(food)
  "#{food} is awful!"
end
```

```ruby
# main.rb
require_relative 'not_so_green'
require_relative 'scheals'

puts food_opinion('Cereal')
#=> Cereal is awful!
```

وبما أن `food_opinion` معرَّفة مرتين، فإن التعريف الأخير هو الذي يفوز. ولضمان عدم استبدال الشيفرة، يغلّف مبرمجو Ruby شيفرتهم في وحدات (modules) تمنحهم فوائد فضاء الأسماء:

```ruby
# not_so_green.rb
module NotSoGreen
  def self.food_opinion(food)
    "#{food} is awesome!"
  end
end
```

```ruby
# scheals.rb
module Scheals
  def self.food_opinion(food)
    "#{food} is awful!"
  end
end
```

```ruby
# main.rb
require_relative 'not_so_green'
require_relative 'scheals'

puts NotSoGreen.food_opinion('Cereal')
#=> Cereal is awesome!
puts Scheals.food_opinion('Marmite')
#=> Marmite is awful!
puts food_opinion('Cereal')
#=> Errors out—there's no longer a free floating food_opinion method to use.
```

### الجواهر (Gems) وأنت {#gems-and-you}

الآن وقد عرفت كيف تعمل مع ملفاتك الخاصة، حان وقت تعلم كيف تعمل مع ملفات الآخرين.

الجواهر حزم تحتوي على مكتبات مساعدة بلغة Ruby كتبها شخص ما، أي في الأساس بعض الشيفرة. وبعض هذه الجواهر جزء من المكتبة القياسية لـ Ruby، لكن معظمها يتطلب تثبيتًا مستقلًا.

وإذا استخدمت جوهرة، فإنك تسمّي تلك الجوهرة اعتمادية (dependency)، أي أن شيفرتك تعتمد على تلك الجوهرة لتعمل بشكل صحيح. وبعض الاعتماديات لا تُستخدم إلا في سياقات معينة؛ فمثلًا، يمكن أن تكون لديك مجموعة من الجواهر تُستخدم فقط في بيئة التطوير أو الاختبار.

وكثير من الجواهر تعتمد على جواهر أخرى، وأحيانًا تختلف الإصدارات التي تعتمد عليها. ويمكنك *أن* تدير الجواهر واعتمادياتها بنفسك، فتمر بعملية تثبيتها وتحديثها وحل أي تعارضات قد تنشأ، لكن لدى مبرمجي Ruby أدوات لذلك!

RubyGems جزء من المكتبة القياسية لـ Ruby منذ الإصدار 1.9 ويُستخدم لجلب تلك الجواهر المذهلة إلى حاسوبك. هل تذكر ذلك الجزء عن أن `require` تمر على الجواهر المثبتة لتجد ملفًا تبحث عنه؟ هذا عمل RubyGems. وهناك أمر رائع آخر بشأنه: إنه جوهرة بحد ذاته! لنجرّبه.

أنشئ ملف Ruby جديدًا `main.rb` في مجلد اسمه `colorful`:

```ruby
require 'colorize'

puts 'Red goes faster!'.colorize(:red)

puts "I'm blue da ba dee da ba di!".colorize(:blue)

puts "It ain't easy bein' green...".colorize(:green)
```

ربما تتوق إلى رؤية كل تلك الألوان، فشغّل ملفك بـ `ruby main.rb` لتراها... أو بالأحرى، لترى `LoadError`. صحيح، تحتاج إلى تثبيت تلك الجوهرة أولًا! افعل ذلك بـ `gem install colorize` وسترى RubyGems وهي تعمل. أصبح نظامك الآن قادرًا على الوصول إلى الجوهرة `Colorize`!

مهلًا، *نظامك* أنت، فماذا عن الآخرين الذين يرغبون في استخدام شيفرتك؟ نعم، سيحتاجون هم أيضًا إلى `gem install` لها، لا مشكلة كبيرة.

لكن ماذا لو كانت لديك عشرات الجواهر؟ كيف تضمن أن الإصدارات التي تستخدمها هي نفسها التي ينزّلها الآخرون؟ يبدو هذا مملًّا إلى حد كبير. هنا يأتي Bundler. إنه جوهرة أخرى، وهو جزء من RubyGems لكنه يصدر بشكل مستقل.

يتيح لك Bundler التصريح بالجواهر التي يحتاجها مشروعك، وصولًا إلى إصداراتها. أما بالنسبة للآخرين، فيتيح لهم Bundler أخذ ذلك التصريح، وهو ملف بسيط يسمى `Gemfile`، واستخدامه لتثبيت تلك الجواهر بسرعة بـ `bundle install`.

ولأن تثبيت الجواهر عام (global)، فأنت بحاجة إلى طريقة لتشغيل إصدارات الجواهر المحددة تلك المصرّح بها في `Gemfile` فقط. ويمكنك فعل ذلك باستخدام `bundle exec` متبوعًا بالأمر الذي تريد تنفيذه، على الأرجح `bundle exec ruby foo.rb`.

لنتأكد من أن أي شخص يريد استخدام سكربتنا يستطيع ذلك:

```bash
bundle init # creates a default Gemfile in the current working directory
bundle add colorize # adds the colorize gem to the Gemfile and runs bundle install
```

أنشأ هذا ملفين: `Gemfile` و`Gemfile.lock`. لنلقِ نظرة على كليهما:

```ruby
# Gemfile

# frozen_string_literal: true

source "https://rubygems.org"

# gem "rails"

gem "colorize", "~> 1.1"
```

```ruby
# Gemfile.lock
GEM
  remote: https://rubygems.org/
  specs:
    colorize (1.1.0)

PLATFORMS
  ruby
  x86_64-linux # This might be different for you if you're using a different CPU and OS.

DEPENDENCIES
  colorize (~> 1.1)

BUNDLED WITH
   2.5.4
```

ليس فيهما الكثير، لكن كما ترى، يحتوي `Gemfile` على معلومات عن المكان الذي تُجلب منه الجواهر وما هي الجواهر المطلوبة.

و`"~> 1.1"` قيد إصدار (version constraint)، وتحديدًا قيد «متشائم» (pessimistic constraint). وهو يعتمد على الترقيم الدلالي للإصدارات (semantic versioning).

1. الرقم الأول هو الإصدار **الرئيسي (major)**.
1. والثاني هو الإصدار **الثانوي (minor)**.
1. والثالث، إن وُجد، هو رقم **الترقيع (patch)**.

يمكن للإصدارات الرئيسية أن تكسر أشياء من الإصدارات السابقة، مثل تغيير أسماء الدوال. ويمكن للإصدارات الثانوية أن تضيف أشياء وتغيّرها لكنها لا تستطيع كسر أي شيء. وتحدث الترقيعات عندما تُدخل إصلاحات أخطاء لا تكسر أي شيء.

لذا، إذا كان القائمون على جوهرة ما يصونونها بما يتوافق مع الترقيم الدلالي للإصدارات، فيمكنك الاعتماد على أن هذا القيد المتشائم لن يسمح أبدًا لمشروعك بإصدار جوهرة قد يكسر تطبيقك، فهو يعادل `gem "colorize", ">= 1.1", "< 2.0"`.

ويحتوي `Gemfile.lock` على معلومات عن آخر بيئة ينبغي أن تكون قادرة على تشغيل تطبيقك. وسيستخدمه Bundler لتثبيت الإصدارات نفسها من الجواهر حتى لو كان `Gemfile` قد يسمح بتثبيت إصدارات أحدث.

### .ruby-version {#ruby-version}

هناك أمر مهم آخر ينبغي تقديمه لمن سيشغّلون شيفرتك: إصدار Ruby المستهدف لمشروعك. ويمكنك فعل ذلك بسهولة بتشغيل `rbenv local 3.2.2` إذ ينشئ ملف `.ruby-version` يصرّح بالإصدار، وهو 3.2.2. جرّب الأمر باستخدام أحد إصدارات Ruby المثبتة لديك عبر rbenv. شغّل `rbenv versions` لترى قائمة إصدارات Ruby المثبتة لديك.

وتتعرف أدوات أخرى كثيرة على هذا الملف لمعرفة إصدار Ruby الذي يعمل به مشروعك، فمثلًا لن يستخدم `rbenv` إصدار Ruby ‏`global` بعد الآن وستغيّر إضافة `Ruby LSP` في VSCode سلوكها أيضًا.

### Ruby LSP في VSCode {#ruby-lsp-in-vscode}

في وقت سابق من المنهج، طُلب منك اختيار الخيار `Don't show again` عندما أخبرتك `Ruby LSP` بأنها لم تجد ملف قفل (lock file)، وربما رأيت أيضًا أخطاء تتعلق بـ `RuboCop`. وفي الدرس التالي، سنراجع `RuboCop` وكيف ينبغي أن يُضاف إلى ملف `Gemfile` في مشروعك.

وبعد ذلك، ستستمتع بكل فوائد استخدام `Ruby LSP` وتكامله مع `RuboCop`، وسيُعدّ مشروعك كأنه من محترف حقيقي.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اقرأ مقالة [Understanding require and Friends in Ruby](https://github.com/ericmathison/articles/blob/master/understanding-require-in-ruby.md) (بالإنجليزية) لـ Eric Mathison.
1. اطّلع على [RubyGems Basics](https://guides.rubygems.org/rubygems-basics/) (بالإنجليزية).
1. تصفّح سريعًا [دليل الأنماط (Patterns) من RubyGems](https://guides.rubygems.org/patterns/) (بالإنجليزية)، مع التركيز بشكل أكبر على [`Semantic versioning`](https://guides.rubygems.org/versioning/) و[`Declaring dependencies`](https://guides.rubygems.org/gemfile-and-gemspec/#:~:text=Declaring%20dependencies) و[`Loading code`](https://guides.rubygems.org/patterns/#:~:text=name%20you%20like.-,Loading%20code,-At%20its%20core).
1. تصفّح سريعًا [دليل البدء لـ Bundler](https://guides.rubygems.org/getting_started/) و[الأسئلة الشائعة](https://guides.rubygems.org/faq/) (بالإنجليزية).
1. اطّلع على [ملف README لإضافة Ruby LSP في VSCode](https://github.com/Shopify/ruby-lsp/tree/main/vscode#readme) (بالإنجليزية).

</div>
