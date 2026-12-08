### مقدمة {#introduction}

في هذا الدرس سنتعلم كل شيء عن RSpec، وهو إطار عمل للاختبار في Ruby يوفر أدوات تساعدك على هيكلة الاختبارات الآلية وكتابتها.

في عالم Ruby هناك [عدة خيارات مختلفة](https://www.ruby-toolbox.com/categories/testing_frameworks.html) (بالإنجليزية) عندما يتعلق الأمر بأطر عمل الاختبار.  لكن RSpec هو الأكثر شعبية بفارق كبير، إذ تجاوزت تنزيلاته وقت كتابة هذا الدرس نصف مليار تنزيل منذ إنشائه.

وتعود شعبية RSpec في معظمها إلى صياغته الغنية والتعبيرية التي تجعل كتابة اختبارات مقروءة وقابلة للصيانة أمرًا يسيرًا.

صُمّم هذا الدرس ليكون دليلًا عبر جميع ميزات RSpec الأساسية التي ستحتاج إلى معرفتها للبدء في كتابة اختباراتك الآلية.  وللاستفادة القصوى من هذا الدرس، يرجى اتباع جميع الأمثلة خطوة بخطوة.

### مخرجات التعلّم {#learning-outcomes}

- كيف تثبّت RSpec
- ما مجموعة الأمثلة (example group) وكيف تعرّفها؟
- ما فائدة كتلة `it`؟
- ما التوقّع (expectation)؟
- ما المطابِق (matcher)؟
- ما المراحل الثلاث للاختبار؟
- متى ينبغي استخدام مرحلة التفكيك (teardown)؟

### إعداد المشروع وتثبيت RSpec {#project-setup-and-installing-rspec}

لنبدأ، نحتاج إلى إنشاء مشروع جديد يمكننا فيه تثبيت RSpec والبدء في استخدامه.

شغّل طرفية، وأنشئ مجلدًا جديدًا ثم انتقل إليه:

~~~bash
$ mkdir odin_rspec
$ cd odin_rspec
~~~

أنشئ مجلد lib وملف `todo_list.rb`

~~~bash
$ mkdir lib && touch lib/todo_list.rb
~~~

افتح ملف `todo_list.rb` في محرر النصوص المفضل لديك والصق الشيفرة التالية فيه.  ستكون هذه هي الشيفرة التي سنكتب لها اختبارات طوال الجزء الأول من هذا الدرس.

~~~ruby
# lib/todo_list.rb

class TodoList

  attr_reader :tasks

  def initialize(name, tasks = [])
    @name = name
    @tasks = tasks
  end

  def name
    "#{@name} (#{remaining_tasks})"
  end

  def add_task(task)
    @tasks << task
  end

  def complete_task(task)
    tasks.delete(task)
  end

  def completed?
    tasks.empty?
  end

  private

  def remaining_tasks
    if tasks.size == 1
      "1 task"
    else
      "#{tasks.size} tasks"
    end
  end

end
~~~

الآن وقد جهزنا الشيفرة التي سنكتب لها اختبارات، حان وقت تثبيت RSpec وإعداده.  عد إلى الطرفية، وتأكد من أنك في المجلد الجذر لمشروع `odin_rspec` وأنشئ ملف `Gemfile`

~~~ruby
$ touch Gemfile
~~~

الجواهر (Gems) هي مكتبات Ruby كتبها مبرمجون آخرون وتتيح لنا إضافة وظائف جاهزة إلى مشاريعنا بسهولة.  وفي حالتنا نريد إضافة RSpec إلى مشروعنا.

الصق ما يلي في `Gemfile`:

~~~ruby
source 'https://rubygems.org'

gem 'rspec', '3.10'
~~~

وعد إلى الطرفية، سنشغّل bundle install لإتاحة جوهرة RSpec لمشروعنا:

~~~ruby
$ bundle install
~~~

بعد ذلك شغّل سكربت تثبيت RSpec، الذي سينشئ لنا ملفين.  وسنشرح وظيفتهما بعد قليل.

~~~ruby
$ rspec --init
  create   .rspec
  create   spec/spec_helper.rb
~~~

افتح ملف `.rspec` الذي أُنشئ للتو، وينبغي ألا يحتوي حاليًا إلا على هذه الشيفرة:

~~~ruby
--require spec_helper
~~~

أضف ما يلي إلى الملف ثم احفظه:

~~~ruby
--require spec_helper
--format documentation
--order rand
~~~

آخر ما علينا فعله هو إنشاء الملف الذي ستعيش فيه اختبارات صنفنا `TodoList`.

وفي RSpec تُسمى هذه الملفات عادةً ملفات *spec* لأن اسم الملف ينتهي بـ `_spec.rb`.

~~~ruby
$ touch spec/todo_list_spec.rb
~~~

وأخيرًا، للتحقق من أن كل شيء مُعدّ بصورة صحيحة، شغّل `$ rspec` الذي ينبغي أن يتضمن ناتجه ما يلي:

~~~ruby
0 examples, 0 failures
~~~

هذا كل شيء، لقد بدأنا العمل مع RSpec.  وهيكل المجلدات النهائي للمشروع يبدو هكذا:

~~~bash
.
├── .rspec
├── Gemfile
├── Gemfile.lock
├── lib
│   └── todo_list.rb
└── spec
    ├── todo_list_spec.rb
    └── spec_helper.rb
~~~

ملف `Gemfile` هو المكان الذي نسرد فيه الاعتماديات الخارجية اللازمة لتعمل مشروعنا بصورة صحيحة.  وفي مشروعنا لا نحتاج إلا إلى جوهرة RSpec لنتمكن من كتابة اختبارات RSpec وتشغيلها.

أما `Gemfile.lock` فقد وُلّد تلقائيًا بعد أن شغّلنا أمر bundle install سابقًا.  وهو يثبّت جواهرك عند إصدارات محددة لكي يستخدم المشروع دائمًا الإصدارات نفسها أيًّا كان الجهاز الذي يُثبَّت عليه المشروع.

هذا كل ما تحتاج إلى معرفته عن ملفات Gemfile حاليًا، لكننا سنضمّن رابطًا في الموارد الإضافية إن أردت التعرف عليها أكثر.

مجلد lib هو المكان الذي تعيش فيه شيفرتنا المصدرية التنفيذية الفعلية.  وفي حالتنا هو صنف قائمة المهام.

ومجلد spec هو المكان الذي نضع فيه كل ملفات الاختبار لدينا.  لا نريد خلط شيفرة الاختبار بالشيفرة المصدرية لأن ذلك سيصبح فوضويًا بسرعة كبيرة ويصعّب تمييز شيفرة الاختبار من الشيفرة المصدرية.  لذلك فمن أفضل الممارسات وضع شيفرة الاختبار في ملفات منفصلة داخل مجلد مختلف.

وأخيرًا، الأمر `rspec --init` الذي شغّلناه سابقًا ولّد لنا ملفين.  وأولهما ملف `.rspec`، وهو المكان الذي نضيف فيه ضبطًا إضافيًا لسطر الأوامر عند تشغيل الأمر `rspec` لتنفيذ اختباراتنا.  أشياء مثل صيغة المخرجات التي ينتجها RSpec في الطرفية وهل تُشغَّل الاختبارات بترتيب عشوائي أم لا مثلًا.

والملف الثاني هو ملف `spec_helper.rb`، وهو المكان الذي نضيف فيه الضبط الذي يجب مشاركته بين كثير من ملفات الاختبار.  لن نفعل شيئًا آخر بأي من هذين الملفين خلال هذا الدرس.  لكن للإتمام، من الجيد معرفة وظيفة كل منهما.

### بنية ملف اختبار RSpec {#structure-of-a-rspec-test-file}

افتح ملف `todo_list_spec.rb` الذي أنشأناه سابقًا.  أول ما علينا فعله هو استيراد (require) اعتماديتين.  الأولى هي ملف `spec_helper` الذي ولّده لنا RSpec.

والملف الثاني هو ملف `todo_list.rb` في lib لنتمكن من إنشاء نسخة من الصنف `TodoList` في ملف الاختبار لدينا فنستدعي دوالّه ونختبر ما تفعله.

~~~ruby
# spec/todo_list_spec.rb

require "spec_helper"
require "todo_list"
~~~

#### مجموعات الأمثلة {#example-groups}

لننشئ الآن مجموعة الأمثلة العليا.  تخدم مجموعات الأمثلة غرضين، فهي الطريقة التي ننظم بها ملف الاختبار بتجميع الاختبارات ذات الصلة معًا، وتتيح لنا *وصف* السلوك الذي نختبره داخلها.

نعرّف مجموعة أمثلة باستخدام الدالة `describe`.  وفي حالة مجموعة الأمثلة التالية نحن ننشئ مجموعة أمثلة لجميع الاختبارات المتعلقة بالصنف `TodoList`.

~~~ruby
# spec/todo_list_spec.rb

require "spec_helper"
require "todo_list"

RSpec.describe TodoList do

end
~~~

يمكن تعشيش مجموعات الأمثلة بعضها داخل بعض.  وهذا يتيح لنا مزيدًا من التفصيل في تجميع الاختبارات ذات الصلة.  وسنرى كيف يعمل ذلك بإنشاء مجموعة أمثلة متداخلة يمكننا فيها وضع جميع اختبارات الدالة `#name` في الصنف `TodoList`.

~~~ruby
# spec/todo_list_spec.rb

require "spec_helper"
require "todo_list"

RSpec.describe TodoList do

  describe "name" do

  end
end
~~~

تأخذ الدالة describe معاملًا يمكن أن يكون اسم صنف أو سلسلة نصية.  وعادةً تمرر اسم الصنف الذي تختبره إلى مجموعة الأمثلة الخارجية الأبعد وتستخدم السلاسل النصية لمجموعات الأمثلة المتداخلة.

وسنتناول لاحقًا لماذا قد تريد استخدام اسم صنف لبعض مجموعات الأمثلة وسلاسل نصية لغيرها.  وحاليًا، أهم ما ينبغي ملاحظته أن المعامل يُستخدم لتوفير تسمية تصف السلوك الذي سنختبره داخل مجموعة الأمثلة.

وفي حالتنا، تصف مجموعة الأمثلة العليا أن جميع الاختبارات داخلها ستكون للصنف `TodoList`.

وتصف مجموعة الأمثلة المتداخلة أن جميع الاختبارات داخلها ستكون للدالة `name` في الصنف `TodoList`.

وهيكلة ملفات الاختبار وتوفير تسميات وصفية كهذه يسهّل عليك قراءة ملف الاختبار وتحديد ما يُختبر فيه.

وتأخذ الدالة describe أيضًا كتلة ( `do..end`).  وكما رأينا، يمكن وضع مجموعات الأمثلة المتداخلة داخل الكتلة.  لكن يمكننا أيضًا وضع أمثلة فردية داخل الكتلة.  أو بعبارة أخرى، اختباراتنا الفعلية.

#### كتل it {#it-blocks}

تُستخدم كتل `it` لتعريف الأمثلة الفردية داخل مجموعات الأمثلة لدينا.  وكما الدالة describe تمامًا، فإن  `it` أيضًا دالة تقبل معاملًا يتيح لنا التعبير عما نتوقع حدوثه في ذلك الاختبار الفردي، مثل `it "returns the users name"`.

لكن بخلاف الدالة `describe`، يجب أن يكون المعامل **دائمًا** سلسلة نصية ولا يمكننا تعشيش أي شيء داخل كتلة `it`.  وذلك لأن كتل `it` محجوزة لشيفرة الاختبار الفعلية لدينا.

لننشئ بعض كتل `it` يمكننا استخدامها لاختبار الدالة `name` في قائمة المهام:

~~~ruby
# spec/todo_list_spec.rb

require "spec_helper"
require "todo_list"

RSpec.describe TodoList do

  describe "name" do
    it "returns the name with 0 tasks remaining" do
    end

    it "returns the name with 1 task remaining" do
    end

    it "returns the name with 2 tasks remaining" do
    end
  end
end
~~~

ولرؤية كل الهيكلة التي نفذناها وهي تعمل نحتاج إلى تنفيذ اختباراتنا.  ولتنفيذ الاختبارات افتح الطرفية وشغّل الأمر `$ rspec` من المجلد الجذر لمجلد مشروع `odin_rspec`.

المخرجات، كما في المقطع أدناه، تستخدم المعاملات التي مررناها إلى مجموعات الأمثلة وكتل `it` لإخراج هيكل اختباراتنا في الطرفية.

~~~bash
TodoList
  name
    returns the name with 1 task remaining
    returns the name with 0 tasks remaining
    returns the name with 2 tasks remaining

Finished in 0.00247 seconds (files took 0.1574 seconds to load)
3 examples, 0 failures
~~~

#### ترتيب الاختبارات {#test-order}

ربما لاحظت أن الاختبارات لا تظهر بالترتيب الذي كتبناها به.  فعندما أعددنا المشروع سابقًا، ضبطنا الاختبارات لتُنفَّذ بترتيب عشوائي بإضافة السطر `--order rand` إلى ملف `.rspec`.

فعلنا ذلك لأن كل اختبار من اختباراتنا ينبغي أن يكون حتميًا (deterministic)، أي أن يكون مستقلًا عن غيره وأن يُنفَّذ بالطريقة نفسها في كل مرة أيًّا كان ترتيبه.

ولو نُفِّذت الاختبارات بالترتيب نفسه في كل مرة، لأمكن كتابة اختبارات تعتمد على ذلك الترتيب لتنجح.  وهذا سيؤدي في النهاية إلى مجموعة اختبارات هشّة جدًا يصعب صيانتها.

#### الاختبارات المعلّقة {#pending-tests}

وتُظهر المخرجات أيضًا كتل `it` الثلاث لدينا باللون الأخضر.  وفي مصطلحات الاختبار يعني الأخضر أن الاختبار ناجح.  لكن هذا ليس دقيقًا تمامًا، فنحن لا نختبر أي شيء في أمثلتنا بعد.

افتراضيًا يعامل RSpec كتل `it` الفارغة على أنها اختبارات ناجحة.  لنضبطها بدلًا من ذلك على أنها معلّقة (pending) للإشارة إلى أنها لا تزال بحاجة إلى إكمال.

هناك [عدة طرق مختلفة لضبط كتل it على أنها معلقة في RSpec](https://relishapp.com/rspec/rspec-core/v/3-10/docs/pending-and-skipped-examples/skip-examples) (بالإنجليزية).  لكن لأغراضنا سنضيف x في بداية كل كتلة it لضبطها على أنها معلقة:

~~~ruby
# spec/todo_list_spec.rb

require "spec_helper"
require "todo_list"

RSpec.describe TodoList do

  describe "name" do
    xit "returns the name with 0 tasks remaining" do
    end

    xit "returns the name with 1 task remaining" do
    end

    xit "returns the name with 2 tasks remaining" do
    end
  end
end
~~~

شغّل مجموعة الاختبارات مرة أخرى باستخدام الأمر `$ rspec`.  ينبغي أن تحصل الآن على مخرجات تشبه مخرجات الطرفية التالية، مع تلوين كتل `it` الآن باللون الأصفر.  ويدل الأصفر على أن الاختبار معلّق ويحتاج إلى إكمال.

~~~bash
Pending: (Failures listed here are expected and do not affect your suite's status)

  1) TodoList name returns the name with 0 tasks remaining
     # Temporarily skipped with xit
     # ./spec/todo_list_spec.rb:6

  2) TodoList name returns the name with 2 tasks remaining
     # Temporarily skipped with xit
     # ./spec/todo_list_spec.rb:12

  3) TodoList name returns the name with 1 task remaining
     # Temporarily skipped with xit
     # ./spec/todo_list_spec.rb:9

Finished in 0.00179 seconds (files took 0.06131 seconds to load)
3 examples, 0 failures, 3 pending
~~~

### كتابة التوقعات {#making-expectations}

الآن وقد وضعنا البنية الأساسية، حان وقت كتابة بعض شيفرة الاختبار الفعلية.  لاختبار شيء في RSpec نضع *توقعات* عما تفعله الشيفرة.

ولتوضيح ذلك، لنكتب اختبار كتلة `it` الأولى.  أزل x من الدالة `it` لتتوقف عن كونها اختبارًا معلقًا وضع ما يلي داخل الكتلة:

~~~ruby
# spec/todo_list_spec.rb

it "returns the name with 0 tasks remaining" do
  todo_list = TodoList.new("My List")

  expect(todo_list.name).to eq("My List (0 tasks)")
end
~~~

ربما تخمّن ما تفعله هذه الشيفرة بمجرد قراءتها، فهي تتوقع أن يساوي اسم قائمة المهام التي أنشأناها `"My List (0 tasks)"`.

شغّل مجموعة الاختبارات بالأمر `$ rspec` في طرفيتك.  ينبغي أن ترى أن مخرجات الاختبار الذي ملأناه للتو صارت خضراء.  وهذا يعني أننا كتبنا للتو أول اختبار ناجح حقيقي لنا 🎉

~~~bash
TodoList
  name
    returns the name with 2 tasks remaining (PENDING: Temporarily skipped with xit)
    returns the name with 1 task remaining (PENDING: Temporarily skipped with xit)
    returns the name with 0 tasks remaining

Pending: (Failures listed here are expected and do not affect your suite's status)

  1) TodoList name returns the name with 2 tasks remaining
     # Temporarily skipped with xit
     # ./spec/todo_list_spec.rb:13

  2) TodoList name returns the name with 1 task remaining
     # Temporarily skipped with xit
     # ./spec/todo_list_spec.rb:10

Finished in 0.00179 seconds (files took 0.06131 seconds to load)
3 examples, 0 failures, 2 pending

Randomized with seed 3657
~~~

#### أجزاء التوقّع {#parts-of-an-expectation}

يتكوّن توقّع RSpec من جزأين متميزين.  الجزء الأول هو القيمة الفعلية التي نريد وضع التوقع عليها: `expect(todo_list.name).to`

والجزء الثاني هو المطابِق (matcher)، ويُستخدم للتحقق من أن القيمة الفعلية **تطابق** قيمتنا المتوقعة: `eq("My List (0 tasks)")`

ويشكّل هذان الجزءان معًا توقعًا كاملًا في RSpec:

~~~ruby
expect(actual_value).to eq(expected_value)
~~~

#### التوقعات السلبية {#negative-expectations}

افترض أنك تريد توقع ألا يساوي شيء شيئًا آخر.  RSpec يغطي ذلك.  يمكنك استخدام التوقع `expect(actual_value).not_to` الذي يفعل عكس `expect(actual_value).to` وسيفشل إذا **تطابق** التوقع.

ولرؤية ذلك عمليًا، لنضف توقعًا سلبيًا إلى حالة الاختبار الأولى التي أنشأناها للدالة name.  في هذا التوقع سنتوقع أن اسم قائمة المهام **لا** يساوي `"Barrys List (0 tasks)"`

~~~ruby
# spec/todo_list_spec.rb

it "returns the name with 0 tasks remaining" do
  todo_list = TodoList.new("My List")

  expect(todo_list.name).to eq("My List (0 tasks)")
  expect(todo_list.name).not_to eq("Barrys List (0 tasks)")
end
~~~

شغّل اختباراتك مرة أخرى بالأمر `$ rspec` .  ينبغي أن تظل حالة الاختبار الأولى ناجحة.

#### الاختبارات الفاشلة {#failing-tests}

رأينا حتى الآن الاختبارات المعلقة والناجحة، لكن كيف يبدو الاختبار الفاشل؟  لنكتشف ذلك.  أزل `x` من الدالة `it` الخاصة بحالة الاختبار الثانية التي كتبناها سابقًا وضع ما يلي داخل كتلتها:

~~~ruby
# spec/todo_list_spec.rb

it "returns the name with 1 task remaining" do
  todo_list = TodoList.new("My List")

  expect(todo_list.name).to eq("My List (1 task)")
end
~~~

نتوقع أن يعرض اسم قائمة المهام أن فيها مهمة واحدة.  شغّل الاختبارات لنعرف إن كان توقعنا صحيحًا: `$ rspec`

~~~bash
1) TodoList name returns the name with 1 task remaining
     Failure/Error: expect(todo_list.name).to eq("My List (1 task)")

       expected: "My List (1 task)"
            got: "My List (0 tasks)"

       (compared using ==)
     # ./spec/todo_list_spec.rb:15:in `block (3 levels) in <top (required)>'
~~~

وكما كنت تتوقع على الأرجح، فقد فشل هذا الاختبار فعلًا.  والمخرجات ملونة بالأحمر الذي يدل على اختبار فاشل.

وتعرض المخرجات أيضًا بعض المعلومات المفيدة التي تشير إلى ما حدث من خطأ.  وهناك جزءان مهمان في المخرجات تحديدًا سيساعدانك على تصحيح سبب الفشل.

الجزء الأول هو المخرجات التي تبين ما توقعه الاختبار وما حصل عليه بدلًا من ذلك.  وهذا عادةً كافٍ لإعلامك بما حدث من خطأ ومن أين تبدأ في إصلاح الاختبار.

~~~ruby
expected: "My List (1 task)"
got: "My List (0 tasks)"
~~~

وجزء آخر مفيد من المخرجات هو رقم السطر الذي فشل عنده.  ففي ملفات اختبار أكبر وأكثر تعقيدًا حيث لا يوفر الناتج المتوقع (expected) والفعلي (got) دلالة كافية على ما حدث من خطأ، سيكون هذا نقطة بداية مفيدة عند تتبع سبب فشل الاختبار

~~~ruby
# ./spec/todo_list_spec.rb:16:in `block (3 levels) in <top (required)>'
~~~

لنصلح هذا الاختبار بسرعة ليعمل.  نحتاج فقط إلى تمرير مصفوفة مهام تحتوي مهمة واحدة:

~~~ruby
# spec/todo_list_spec.rb

it "returns the name with 1 task remaining" do
  todo_list = TodoList.new("My List", ["task 1"])

  expect(todo_list.name).to eq("My List (1 task)")
end
~~~

شغّل الاختبارات مرة أخرى بالأمر `$ rspec`.  ينبغي أن يكون لدينا الآن اختباران ناجحان واختبار واحد معلق متبقٍّ.

### المطابِقات {#matchers}

استخدمنا حتى الآن المطابِق `eq` في توقعاتنا.  لكن لدى RSpec مجموعة واسعة من المطابِقات المختلفة التي يمكننا استخدامها لجعل الاختبارات أكثر تعبيرًا في شتى السيناريوهات.

وسنتناول هنا بعض المطابِقات التي يرجح أن تجدها الأكثر فائدة.  لكننا نشجعك على تصفح [توثيق مطابِقات RSpec](https://relishapp.com/rspec/rspec-expectations/docs/built-in-matchers) (بالإنجليزية) لترى المطابِقات الأخرى التي تحت تصرفك.

#### المطابِق Eq {#the-eq-matcher}

المطابِق `eq` هو الأكثر مرونة والأكثر استخدامًا.  ومن المرجح أن يكون المطابِق الذي تستخدمه أكثر من غيره.  فهو يقارن القيمة الفعلية بالقيمة المتوقعة ويعيد true إذا **تطابقتا**.  وإلا فيعيد false.

لنرَ هذا المطابِق وهو يعمل مرة أخرى بإنهاء اختبارات الدالة name في قائمة المهام:

~~~ruby
# spec/todo_list_spec.rb

it "returns the name with 2 tasks remaining" do
  todo_list = TodoList.new("My List", ["task 1", "task 2"])

  expect(todo_list.name).to eq("My List (2 tasks)")
end
~~~

شغّل جميع الاختبارات في الطرفية مرة أخرى بالأمر `$ rspec` لترى جميع اختبارات الدالة name في قائمة المهام لدينا وقد صارت ناجحة.

#### المطابِق Be {#the-be-matcher}

سنحتاج كثيرًا إلى اختبار دوال الاستفهام (predicate) في أصنافنا التي تعيد إما true أو false.  ويمكننا استخدام المطابِق `eq` لاختبار هذه الدوال.

لكن لدى RSpec مطابِقًا `be` أكثر تعبيرًا وهو الأنسب لهذه المهمة وسيجعل الاختبارات أجمل بكثير في القراءة إذ يمكنك توقع أن تكون النتيجة *true* أو *false* بدلًا من أن تساوي true أو تساوي false، وهو ما لا يُقرأ بالجودة نفسها.

ولتوضيح المطابِق `be`، سنكتب اختبارًا لدالة أخرى من دوال `TodoList`.  وتحديدًا الدالة `completed?`.

أولًا نحتاج إلى مجموعة أمثلة يمكننا فيها تجميع اختبارات الدالة `completed?` معًا.

~~~ruby
# spec/todo_list_spec.rb

require "spec_helper"
require "todo_list"

RSpec.describe TodoList do

  # omitted for brevity

  describe "completed?" do

  end
end
~~~

بعد ذلك سنكتب حالات الاختبار الفردية للدالة `completed?`.  هناك حالتان فقط تهمّاننا.

ماذا تعيد الدالة عندما تكون القائمة مكتملة وماذا تعيد عندما لا تكون القائمة مكتملة:

~~~ruby
# spec/todo_list_spec.rb

describe "completed?" do
  it "returns true when all tasks are completed" do
  end

  it "returns false when all tasks are not completed" do
  end
end
~~~

والآن لنرَ كيف نستخدم ذلك المطابِق `be` الذي ظللنا نروّج له بكتابة التوقع لحالة الاختبار الأولى:

~~~ruby
# spec/todo_list_spec.rb

it "returns true when all tasks are completed" do
  todo_list = TodoList.new("My List", [])

  expect(todo_list.completed?).to be(true)
end
~~~

ولإنهاء اختبارات الدالة `completed?`، سنكتب الاختبار لحالة عدم اكتمال قائمة المهام:

~~~ruby
# spec/todo_list_spec.rb

it "returns false when all tasks are not completed" do
  todo_list = TodoList.new("My List", ["Incomplete task"])

  expect(todo_list.completed?).to be(false)
end
~~~

وأخيرًا شغّل جميع الاختبارات مرة أخرى بالأمر `$ rspec` وينبغي أن يظل كل شيء ناجحًا.

#### المطابِق Include {#the-include-matcher}

يعمل المطابِق include مثل الدالة  `include?` التي استخدمتها فعلًا مع مجموعات Ruby.  فهو يُنجح التوقع إذا كانت القيمة الفعلية *تتضمن* القيمة المتوقعة.

ولرؤية كيف يعمل المطابِق include، سنكتب بعض الاختبارات لدالة أخرى من دوال قائمة المهام.  هذه المرة الدالة `add_task`.

اكتب الاختبار التالي وتأكد من أنه يعمل بتشغيل الاختبارات بالأمر   `$ rspec` في الطرفية.

~~~ruby
# spec/todo_list_spec.rb

require "spec_helper"
require "todo_list"

RSpec.describe TodoList do

  # omitted for brevity

  describe "add_task" do
    it "adds a task to the list" do
      todo_list = TodoList.new("My List", ["Existing task"])

      todo_list.add_task("New task")

      expect(todo_list.tasks).to include("New task")
    end
  end
end
~~~

في هذا الاختبار نضيف مهمة جديدة إلى قائمة مهام تحتوي مهمة موجودة أصلًا.  لكننا لا نهتم بالمهمة الموجودة.  نحن نهتم فقط بأن القائمة *تتضمن* المهمة الجديدة التي أضفناها.

والمطابِق `include` مثالي لمواقف كهذه، حيث لا نهتم إلا بجزء معين من القيمة الفعلية.

لعلك لاحظت أن اختبارات الدالة `add_task` تبدو مختلفة كثيرًا عن الاختبارات التي كتبناها سابقًا.  وهذه إشارة جيدة للنظر بتعمق في الأجزاء المختلفة من الاختبار الفردي.

### تشريح اختبار {#anatomy-of-a-test}

يتكون كل اختبار عمومًا من ثلاث مراحل متميزة، هي:

1. **الترتيب (Arrange)**
2. **التنفيذ (Act)**
3. **التحقق (Assert)**

لنكتب اختبارًا للدالة `complete_task` لنفحص كلًّا من هذه المراحل بمزيد من التفصيل:

~~~ruby
# spec/todo_list_spec.rb

require "spec_helper"
require "todo_list"

RSpec.describe TodoList do

  # omitted for brevity

  describe "complete_task" do
    it "marks a task as completed" do
      # arrange
      todo_list = TodoList.new("My List", ["Incomplete Task"])

      # act
      todo_list.complete_task("Incomplete Task")

      # assert
      expect(todo_list.tasks).not_to include("Incomplete Task")
    end
  end
end
~~~

1. **الترتيب (Arrange)** - أولًا نحتاج إلى ترتيب الظروف الصحيحة في مثالنا لنتمكن من اختبار السلوك الصحيح.  وفي مرحلة الترتيب في اختبار `complete_task` لدينا، هيّأنا قائمة مهام جديدة بمهمة غير مكتملة لنتمكن من اختبار سلوك الإكمال على هذه المهمة.  وتُعرف هذه المرحلة أيضًا عادةً بمرحلة الإعداد (setup).

2. **التنفيذ (Act)** - في المرحلة الثانية *ننفّذ*، أو بعبارة أخرى نستدعي السلوك الذي نختبره.  وفي مرحلة التنفيذ من اختبارنا نستدعي الدالة `complete_task`، ونمرر إليها اسم المهمة التي أنشأناها في مرحلة الترتيب لإكمالها.

3. **التحقق (Assert)** - في المرحلة الأخيرة نتحقق من أن السلوك فعل ما توقعناه.  وفي مرحلة التحقق من اختبارنا وضعنا توقعًا بأن قائمة المهام لم تعد تتضمن المهمة التي أكملناها للتو.

#### الأسلوب {#style}

دمجت بعض اختباراتنا السابقة مرحلتي التنفيذ والتحقق.  فمثلًا، في اختبارات الدالة `completed?` لدينا.  نفّذنا وتحققنا معًا في التوقع:

~~~ruby
# spec/todo_list_spec.rb

it "returns true when all tasks are completed" do
  # arrange
  todo_list = TodoList.new("My List", [])

  # act and assert
  expect(todo_list.completed?).to be(true)
end
~~~

يمكن إعادة كتابة هذا الاختبار لجعل المراحل المختلفة أوضح:

~~~ruby
# spec/todo_list_spec.rb

it "returns true when all tasks are completed" do
  # arrange
  todo_list = TodoList.new("My List", [])

  # act
  result = todo_list.completed?

  # assert
  expect(result).to be(true)
end
~~~

أيّ النسختين تستخدم متروك لك.  فكثيرون يجدون الصياغة الأوجز في النسخة الأولى أسهل قراءة.  ومن الشائع أيضًا فصل كل مرحلة بسطر جديد ليسهل تمييز المراحل المختلفة بعضها من بعض بنظرة سريعة.

#### مرحلة التفكيك {#teardown-phase}

هناك مرحلة إضافية نحتاجها أحيانًا عندما نحتاج إلى التراجع عن شيء فُعل في مرحلتي الترتيب أو التنفيذ فغيّر الحالة العامة (global state) في نظامنا.  وتُسمى هذه المرحلة مرحلة التفكيك (teardown).

ولرؤية كيف تعمل هذه المرحلة، أنشئ ملفًا جديدًا في مجلد lib باسم `counter.rb` والصق الشيفرة التالية فيه:

~~~ruby
# lib/counter.rb

$global_counter = 0

class Counter

  def count
    $global_counter
  end

  def increment!
    $global_counter += 1
  end

  def reset!
    $global_counter = 0
  end

end
~~~

بعد ذلك، أنشئ ملف اختبار جديدًا للصنف `Counter` في مجلد spec باسم `counter_spec.rb` وأدخل فيه شيفرة الاختبار التالية:

~~~ruby
# spec/counter_spec.rb

require "spec_helper"
require "counter"

RSpec.describe Counter do

  describe "increment!" do
    it "increments the counter by one" do
      counter = Counter.new

      counter.increment!

      expect(counter.count).to eq(1)
    end

    it "increments the counter by two" do
      counter = Counter.new

      counter.increment!
      counter.increment!

      expect(counter.count).to eq(2)
    end
  end

end
~~~

في ملف الاختبار لدينا اختباران للدالة `increment!`.  أحدهما للتحقق من أنها تزيد العدّاد بمقدار واحد، والآخر للتحقق من أنها تزيده بمقدار 2.

وإذا شغّلنا هذين الاختبارين الآن فسنرى أحد فشلين بحسب ترتيب تنفيذ الاختبارات.  تذكّر أن RSpec ينفّذ الاختبارات افتراضيًا بترتيب عشوائي.

فإذا شُغّل اختبار الزيادة بمقدار واحد أولًا، فسيفشل اختبار الزيادة بمقدار اثنين للسبب التالي:

~~~ruby
1) Counter increment! increments the counter by two
     Failure/Error: expect(counter.count).to eq(2)

       expected: 2
            got: 3
~~~

 وإذا شُغّل اختبار الزيادة بمقدار اثنين أولًا، فسيفشل اختبار الزيادة بمقدار واحد لهذا السبب:

~~~ruby
1) Counter increment! increments the counter by one
     Failure/Error: expect(counter.count).to eq(1)

       expected: 1
            got: 3
~~~

وإذا شغّلنا الاختبارات عدة مرات فسنرى كلا هذين الفشلين في النهاية مع تغيّر الترتيب العشوائي.

المشكلة أن كلا اختبارينا يتوقعان أن يبدأ العدّ من الصفر.  لكن كلا اختبارينا يغيّران أيضًا حالة نظامنا بزيادة `$global_count`.

وتغييرات الحالة هذه في النظام تظل عالقة و*تتسرب* بين اختبارينا.  أي أن العدّاد العام يكون صفرًا فقط للاختبار الأول الذي يُنفَّذ.

وهنا تأتي مرحلة التفكيك، فنحتاج إلى التنظيف بعد كل اختبار بإعادة العدّاد العام إلى الصفر بعد تنفيذ الاختبار.  وهذا سيضمن ألا تؤثر تغييرات الحالة التي أجراها اختبار في الاختبار الآخر.

ولحسن الحظ فإن صنف العدّاد لدينا فيه دالة `reset!` مفيدة يمكننا استخدامها لفعل ذلك.  أضف مراحل التفكيك التالية إلى اختبارات العدّاد:

~~~ruby
# spec/counter_spec.rb

require "spec_helper"
require "counter"

RSpec.describe Counter do

  describe "increment!" do
    it "increments the counter by one" do
      # arrange
      counter = Counter.new

      # act
      counter.increment!

      # assert
      expect(counter.count).to eq(1)

      # teardown
      counter.reset!
    end

    it "increments the counter by two" do
      # arrange
      counter = Counter.new

      # act
      counter.increment!
      counter.increment!

      # assert
      expect(counter.count).to eq(2)

      # teardown
      counter.reset!
    end
  end

end
~~~

والآن عندما نشغّل مجموعة الاختبارات، سينجح هذان الاختباران في كل مرة.  أيًّا كان ترتيب تنفيذهما.

وصنف العدّاد هذا كان مثالًا مصطنعًا لتوضيح مرحلة التفكيك.  لن تحتاج إلى استخدام مرحلة التفكيك كثيرًا لأنك لن تفعل عادةً شيئًا كهذا بمتغير عام في نظام حقيقي.

لكن لاحقًا في المنهج ستعمل مع أشياء تحفظ البيانات مثل قواعد البيانات ونظام الملفات.  وستفيدك مرحلة التفكيك عندما تحتاج إلى تنظيف البيانات المحفوظة بين اختباراتك.

### الخلاصة {#conclusion}

لقد قطعنا شوطًا طويلًا هنا، وصرت تعرف الآن كل اللبنات الأساسية لكتابة الاختبارات باستخدام RSpec.  وفي الدروس القادمة سنستكشف ما ينبغي أن نختبره.

لكن قبل ذلك، في الدرس التالي سنستكشف بضع ميزات أخرى في RSpec تتيح لنا مشاركة الشيفرة المشتركة بين اختباراتنا.

وسنستخدم مرة أخرى مشروع `odin_rspec` الذي أعددناه في هذا الدرس لتوضيح تلك الميزات، لذا احرص على الاحتفاظ بذلك المشروع.

### المهمة {#assignment}
<div class="lesson-content__panel" markdown="1">
1. TODO: Matcher exercises in the testing repo
</div>

### موارد إضافية {#additional-resources}
يحتوي هذا القسم على روابط مفيدة لمحتوى آخر.  وهو غير مطلوب، لذا اعتبره مكمّلًا.

- [https://www.rubyguides.com/2018/09/ruby-gems-gemfiles-bundler/](https://www.rubyguides.com/2018/09/ruby-gems-gemfiles-bundler/)
