### مقدمة {#introduction}

في هذا الدرس سنستكشف بعض الأدوات التي يوفرها RSpec لمشاركة الشيفرة بين عدة اختبارات.  وتحديدًا، سننظر في دوال المساعدة hook وlet وsubject.  وتُستخدم هذه الدوال كثيرًا في مجموعات اختبارات RSpec، لذا من المهم معرفة كيف تعمل ومتى تُستخدم.

وسنعمل مرة أخرى انطلاقًا من مشروع `odin_rspec` الذي أعددناه في الدرس السابق.  وللاستفادة القصوى من هذا الدرس، يرجى اتباع جميع الأمثلة خطوة بخطوة.

### مخرجات التعلّم {#learning-outcomes}

- ما خطاف before (before hook) وفي أي مرحلة من الاختبار ينبغي استخدامه؟
- ما خطاف after (after hook) وفي أي مرحلة من الاختبار ينبغي استخدامه؟
- ما فائدة متغير let؟
- ما فائدة subject؟

### الخطافات (Hooks) {#hooks}

سنجد كثيرًا شيفرة الترتيب والتنفيذ والتفكيك نفسها في عدة حالات اختبار.  ويوفر RSpec طريقة لمشاركة هذه الشيفرة باستخدام دوال الخطاف (hook) التي تتيح لنا تشغيل شيفرة قبل اختباراتنا وبعدها.

#### خطافات Before {#before-hooks}

تُشغَّل خطافات before **قبل** تنفيذ الاختبارات.  يمكننا وضع أي شيفرة نريدها فيها، لكن الأفضل استخدامها لمشاركة مرحلة الترتيب نفسها، وفي بعض الأحيان شيفرة مرحلة التنفيذ نفسها، بين عدة اختبارات.

ولرؤية ذلك عمليًا، أنشئ ملفًا جديدًا في مجلد lib في مشروع `odin_rspec` باسم `user.rb` والصق الشيفرة التالية فيه:

~~~ruby
# lib/user.rb

class User
  attr_reader :name, :email, :age

  def initialize(name, email, age)
    @name = name
    @email = email
    @age = age
  end

  def retired?
    age >= 65
  end
end
~~~

بعد ذلك، أنشئ ملف اختبار لصنف user في مجلد spec باسم `user_spec.rb` واكتب الاختبارات التالية للصنف `User` لفحص السمات name وemail وage:

~~~ruby
# spec/user_spec.rb

require "spec_helper"
require "user"

RSpec.describe User do

  describe "name" do
    it "returns the users name" do
      user = User.new("David", "david@example.com", 30)

      expect(user.name).to eq("David")
    end
  end

  describe "email" do
    it "returns the users email" do
      user = User.new("David", "david@example.com", 30)

      expect(user.email).to eq("david@example.com")
    end
  end

  describe "age" do
    it "returns the users age" do
      user = User.new("David", "david@example.com", 30)

      expect(user.age).to eq(30)
    end
  end

end
~~~

شغّل الاختبارات للتأكد من أن كل شيء متصل معًا بصورة صحيحة.  يمكننا تشغيل اختبارات صنف user هذا فقط بتمرير اسم ملف الاختبار إلى الأمر `rspec`: `$rspec spec/user_spec.rb` .

افحص ملف الاختبار مرة أخرى، نحتاج إلى إنشاء كائن user جديد بالسمات نفسها في مرحلة الترتيب لجميع الاختبارات.  وهذا تكرار كبير بين الاختبارات.

ولتقليل هذا التكرار، يمكننا بدلًا من ذلك استخدام خطاف before لتنفيذ شيفرة مرحلة الترتيب وجعل الاختبارات أكثر إيجازًا بكثير.

في حالتنا، يمكننا تضمين خطاف before ينشئ نسخة جديدة من `User` ويسندها إلى متغير نسخة `@user` يمكننا استخدامه في كل اختبار من اختباراتنا:

~~~ruby
# spec/user_spec.rb

require "spec_helper"
require "user"

RSpec.describe User do

  before do
    @user = User.new("David", "david@example.com", 30)
  end

  describe "name" do
    it "returns the users name" do
      expect(@user.name).to eq("David")
    end
  end

  describe "email" do
    it "returns the users email" do
      expect(@user.email).to eq("david@example.com")
    end
  end

  describe "age" do
    it "returns the users age" do
      expect(@user.age).to eq(30)
    end
  end

end
~~~

افتراضيًا، تُشغَّل خطافات before *قبل* كل اختبار في مجموعة الأمثلة نفسها.  ويمكننا رؤية ذلك بوضوح أكبر بتضمين عبارة puts في خطاف before لدينا:

~~~ruby
# spec/user_spec.rb

before do
  puts "running the before hook"
  @user = User.new("David", "david@example.com", 30)
end
~~~

والآن، عندما نشغّل اختباراتنا مرة أخرى ينبغي أن نرى "running the before hook" مطبوعة على الشاشة ثلاث مرات، مرة لكل اختبار من اختباراتنا.

وبدلًا من ذلك، يمكننا تمرير المعامل `:all` إلى الدالة before.  وهذا سيجعل خطاف before يعمل مرة واحدة فقط قبل جميع الاختبارات.

غيّر خطاف before إلى ما يلي وشغّل الاختبارات.  ستُطبع عبارة puts مرة واحدة فقط في الطرفية، مما يثبت أن كتلة before نُفّذت مرة واحدة فقط.

~~~ruby
# spec/user_spec.rb

before(:all) do
  puts "running the before hook"
  @user = User.new("David", "david@example.com", 30)
end
~~~

لكن القاعدة العملية الجيدة هي تجنب استخدام المعامل `:all` والتمسك بسلوك خطاف before الافتراضي الذي يعمل قبل كل اختبار فردي.

وعندما يعمل خطاف before قبل كل اختبار، فإنه يضمن أن كل اختبار يبدأ بكائن جديد يعمل عليه، وأن تغييرات حالة الكائن لن تتسرب إلى اختبارات أخرى، مما قد يتسبب في إخفاقات اختبار يصعب تصحيحها.

#### خطاف After {#after-hook}

تُشغَّل خطافات after بعد أن تُنفَّذ اختباراتنا.  والأفضل استخدامها لمرحلة التفكيك لنتمكن من التنظيف **بعد** اختباراتنا وإعادة حالة النظام إلى ما كانت عليه قبل تنفيذ الاختبار.

وباستخدام مثال العدّاد الذي استخدمناه لتوضيح مرحلة التفكيك في الدرس السابق، يمكننا إعادة هيكلة اختبارات العدّاد لاستخدام خطاف after لمرحلة التفكيك وإعادة ضبط العدّ بين كل اختبار.

وسننقل أيضًا شيفرة مرحلة الترتيب الخاصة بإنشاء العدّاد إلى خطاف before ونسندها إلى متغير نسخة لنُظهر الخطافين يعملان معًا:

~~~ruby

# spec/counter_spec.rb

require "spec_helper"
require "counter"

RSpec.describe Counter do

  describe "increment!" do

    before do
      @counter = Counter.new
    end

    after do
      @counter.reset!
    end

    it "increments the counter by one" do
      @counter.increment!

      expect(@counter.count).to eq(1)
    end

    it "increments the counter by two" do
      @counter.increment!
      @counter.increment!

      expect(@counter.count).to eq(2)
    end
  end

end
~~~

شغّل اختبارات العدّاد بالأمر `$ rspec spec/counter_spec.rb` للتأكد من أن كل شيء ما زال يعمل.

### متغيرا Let وSubject {#let-and-subject-variables}

لاستخدام متغيرات النسخة في خطافات before كما فعلنا عيوب كبيرة قد تؤدي إلى مجموعات اختبارات أبطأ وأقل استقرارًا.

- تُشغَّل خطافات before لكل اختبار في مجموعة الأمثلة نفسها.  وقد لا يحتاج بعض تلك الاختبارات إلى متغير النسخة ذاك.
- تعيد متغيرات النسخة nil إذا لم تُسند، ومن السهل والشائع أن تخطئ في كتابة اسم متغير نسخة فتنتهي بخطأ «لا توجد دالة لـ nil» (no method error for nil class) في Ruby.  ولعلك رأيت هذا الخطأ مرات عدة أثناء عملك في قسم البرمجة كائنية التوجه (OOP).
- يمكن أن تتسرب متغيرات النسخة بين الاختبارات وحتى بين ملفات الاختبار.  مما قد يتسبب في فوضى من كل نوع في مجموعة اختباراتنا.

ولحسن الحظ يوفر RSpec طريقة أكثر انسجامًا مع الأسلوب المعتاد وأكثر أمانًا لإنشاء متغيرات يمكن استخدامها في عدة اختبارات، وهي الدالة `let`.

نعود إلى مثال user الذي استخدمناه لتوضيح خطافات before سابقًا.  فبدلًا من استخدام متغيرات النسخة يمكننا استخدام متغير `let`.  أزل كتلة before وأنشئ متغير let أسفل مجموعة الأمثلة العليا مباشرة.  وأعد تسمية متغيرات النسخة في الاختبارات من `@user` إلى `user` فقط :

~~~ruby
# spec/user_spec.rb

require "spec_helper"
require "user"

RSpec.describe User do
  let(:user) { User.new("David", "david@example.com", 30) }

  describe "name" do
    it "returns the users name" do
      expect(user.name).to eq("David")
    end
  end

  describe "email" do
    it "returns the users email" do
      expect(user.email).to eq("david@example.com")
    end
  end

  describe "age" do
    it "returns the users age" do
      expect(user.age).to eq(30)
    end
  end

end
~~~

تأكد من أن كل شيء ما زال ناجحًا بتشغيل اختبارات user بالأمر `$ rspec spec/user_spec.rb`.

تأخذ الدالة let معاملًا من نوع رمز (symbol) هو اسم المتغير وهو ما نستخدمه لاستدعاء المتغير داخل حالات الاختبار.  وفي شيفرتنا سمّينا متغير let هذا `user`.

وتأخذ أيضًا كتلة، ونتيجة الكتلة هي ما سيُعاد عند استدعاء متغير let.  وفي شيفرتنا هي نسخة من الصنف `User`.

والدالة let تُقيَّم بكسل (lazily)، أي أنها لا تُنفَّذ حتى نستدعيها في اختباراتنا.  وهناك نسخة أخرى من الدالة let هي: `let!`.  وتُنفَّذ هذه النسخة فورًا قبل اختباراتنا كما يفعل خطاف before.

لكن هذه النسخة من متغير let ستكون أكثر فائدة لاحقًا في المقرر عندما نكتب اختبارات لتطبيقات Rails ونحتاج إلى إنشاء سجلات قاعدة بيانات قبل اختباراتنا وإسنادها إلى متغير يمكننا استخدامه لاحقًا.

#### Subject {#subject}

كما رأيت مرارًا وتكرارًا في هذا الدليل، نحتاج إلى تهيئة نسخ جديدة من الصنف الذي نختبره وإسنادها إلى متغير في مرحلة الترتيب في جميع اختباراتنا تقريبًا.

ولأن هذا نمط شائع جدًا، يوفر RSpec دالة أكثر تخصصًا لإنشاء نسخة يمكننا استخدامها في كل اختباراتنا.  وهي دالة المساعدة `subject`.

وإعادة هيكلة مثال user السابق لاستخدام `subject` بدلًا من متغير `let` سهلة للغاية.  نستبدل فقط استدعاء الدالة `let` بـ `subject`:

~~~ruby
# spec/user_spec.rb

require "spec_helper"
require "user"

RSpec.describe User do
  subject(:user) { User.new("David", "david@example.com", 30) }

  # omitted for brevity...
end
~~~

وإذا شغّلنا اختباراتنا بعد هذا التغيير فينبغي أن تظل كلها ناجحة.

لمتغيري subject وlet صياغة متشابهة جدًا.  فكلاهما يقبل معامل اسم على شكل رمز وكلاهما يقبل كتلة.  ومن الناحية الوظيفية يعملان بالطريقة نفسها تقريبًا.

لكن هناك بعض الفروق الدقيقة.  فمعامل الاسم اختياري، وكان بإمكاننا حذفه واستخدام *subject بلا اسم* بدلًا من ذلك.  لكن عندئذ سيتعين علينا الإشارة إلى الـ subject باستدعاء الدالة `subject`.

واستخدام subject مسمّى يجعل اختباراتنا أكثر قابلية للقراءة بكثير وهو الطريقة المعدّة أفضل ممارسة لاستخدام subject.  والتباين بين النهجين موضح أدناه:

~~~ruby
# Using an unnamed subject
describe "age" do
  subject { User.new("David", "david@example.com", 30) }

  it "returns the users age" do
    expect(subject.age).to eq(30)
  end
end

# Using a named subject
describe "age" do
  subject(:user) { User.new("David", "david@example.com", 30) }

  it "returns the users age" do
    expect(user.age).to eq(30)
  end
end
~~~

والفرق الرئيسي بين subject وlet هو ما يعنيانه للقارئ البشري.

يُقصد باستخدام Subject أن يكون لـ *موضوع* (subject) ملف الاختبار، أو بعبارة أخرى النسخة من الكائن قيد الاختبار.  واستخدام الدالة `subject` يسهّل على القارئ تحديد مكان إنشاء النسخة.

أما متغيرات Let فيمكن استخدامها لأي بيانات عامة يلزم مشاركتها.

#### إذن متى ينبغي استخدام let؟ {#so-when-should-you-use-let}

القاعدة هنا هي استخدام متغيرات `let` لأي شيء عدا إنشاء الكائن قيد الاختبار لأن ذلك ينبغي حجزه لـ `subject`.

ومن حالات الاستخدام الشائعة استخدام متغيرات let للمعاملات التي نمررها إلى النسخة المنشأة في subject.

لنعد إلى اختبارات user لدينا، ولنستخرج جميع المعاملات التي نمررها إلى [`User.new`](http://user.new) في الـ subject إلى متغيرات let:

~~~ruby
# spec/user_spec.rb

require "spec_helper"
require "user"

RSpec.describe User do
  subject(:user) { User.new(name, email, age) }

  let(:name) { "David" }
  let(:email) { "david@example.com" }
  let(:age) { 30 }

	# omitted for brevity...

end
~~~

شغّل اختبارات user بالأمر `$ rspec spec/user_spec.rb` وينبغي أن تظل كلها ناجحة.

قد يبدو هذا إعادة هيكلة غير ضرورية لأن الشيفرة كانت تعمل جيدًا من قبل ويبدو أن هذا لم يفعل سوى إضافة أسطر شيفرة أكثر.  لكن استخدام متغيرات let لتسمية المعاملات التي نمررها إلى [`User.new`](http://user.new) يضيف بعض الوضوح لما تمثله تلك المعاملات ويحسّن قابلية قراءة الاختبارات.

لكن سببًا أكثر إثارة للاهتمام لإجراء إعادة الهيكلة هذه هو أنها تتيح لنا إنشاء نسخ user بمعاملات مختلفة لنتمكن من اختبار النتائج المختلفة التي ستنتجها تلك المعاملات.

والمثال أفضل وسيلة للحصول على فهم واضح لذلك، سنكتب اختبارًا للدالة `retired?` في صنف user التي لم تُختبر سابقًا.  وكتذكير فهذا هو شكل تلك الدالة:

~~~ruby
# lib/user.rb

def retired?
  age >= 65
end
~~~

هناك 3 مسارات محتملة نحتاج إلى تغطيتها بحالات اختبار:

1. عندما يكون عمر المستخدم أقل من 65
2. عندما يكون عمر المستخدم يساوي 65
3. عندما يكون عمر المستخدم أكبر من 65

ولكتابة حالات الاختبار هذه سنقدّم صياغة جديدة في RSpec.  وهي الدالة `context`:

~~~ruby
# spec/user_spec.rb

require "spec_helper"
require "user"

RSpec.describe User do
  subject(:user) { User.new(name, email, age) }

  let(:name) { "David" }
  let(:email) { "david@example.com" }
  let(:age) { 30 }

  # omitted for brevity...

  describe "retired?" do
    context "when the user is 65" do
      it "returns true" do
      end
    end

    context "when the user is older than 65" do
      it "returns true" do
      end
    end

    context "when the user is younger than 65" do
      it "returns false" do
      end
    end
  end

end
~~~

الدالة `context` مجرد اسم بديل (alias) للدالة `describe` التي ألفناها كثيرًا.  أي أن الدالتين تعملان بالطريقة نفسها تمامًا ويمكن استخدامهما بالتبادل.  لكنهما تختلفان فيما تمثلانه للقارئ البشري.

فبينما تُستخدم `describe` لتمثيل مجموعات أمثلة لـ *أشياء* مثل الأصناف والدوال، فإن Context، في المقابل، تحدد وتمثل مجموعات أمثلة حول حالات مختلفة، مثل حالة العمر في صنف user لدينا.  كأن يكون المستخدم في عمر 65، وكأن يكون أكبر من 65 وهكذا.

وبعبارة أخرى، تعطي *سياقًا* لشروط معينة في اختبارنا لنتمكن من اختبار ما يحدث عند وجود تلك الشروط.  والقاعدة لمتى نستخدم context هي عندما نريد اختبار النتائج التي ستنتجها دوالنا في ظل شروط مختلفة.

املأ التوقعات لكل حالة من حالات الاختبار:

~~~ruby
# spec/user_spec.rb

require "spec_helper"
require "user"

RSpec.describe User do
  subject(:user) { User.new(name, email, age) }

  let(:name) { "David" }
  let(:email) { "david@example.com" }
  let(:age) { 30 }

  # omitted for brevity...

  describe "retired?" do
    context "when the user is 65" do
      it "returns true" do
        expect(user.retired?).to be(true)
      end
    end

    context "when the user is older than 65" do
      it "returns true" do
        expect(user.retired?).to be(true)
      end
    end

    context "when the user is younger than 65" do
      it "returns false" do
        expect(user.retired?).to be(false)
      end
    end
  end

end
~~~

إذا شغّلنا اختباراتنا الآن بالأمر `$ rspec spec/user_spec.rb` فسنحصل على إخفاقين:

~~~bash
Failures:

  1) User retired? when the user is 65 returns true
     Failure/Error: expect(user.retired?).to be(true)

       expected true
            got false
     # ./spec/user_spec.rb:32:in `block (4 levels) in <top (required)>'

  2) User retired? when the user is older than 65 returns true
     Failure/Error: expect(user.retired?).to be(true)

       expected true
            got false
     # ./spec/user_spec.rb:38:in `block (4 levels) in <top (required)>'
~~~

وهذا لأننا نضبط عمر المستخدم افتراضيًا على 30 في متغير let الخاص بالعمر المعرّف في مجموعة الأمثلة العليا `let(:age) { 30 }` .  لذلك فإن حالة الاختبار الوحيدة الناجحة حاليًا هي حالة كون المستخدم أصغر من 65.

لكن يمكننا تجاوز متغير let الخاص بالعمر (age) في سياقاتنا (contexts) لإنشاء الظروف الصحيحة التي ستتيح لاختباراتنا الفاشلة أن تنجح:

~~~ruby
# spec/user_spec.rb

require "spec_helper"
require "user"

RSpec.describe User do
  subject(:user) { User.new(name, email, age) }

  let(:name) { "David" }
  let(:email) { "david@example.com" }
  let(:age) { 30 }

  # omitted for brevity...

  describe "retired?" do
    context "when the user is 65" do
      let(:age) { 65 }

      it "returns true" do
        expect(user.retired?).to be(true)
      end
    end

    context "when the user is older than 65" do
      let(:age) { 66 }

      it "returns true" do
        expect(user.retired?).to be(true)
      end
    end

    context "when the user is younger than 65" do
      it "returns false" do
        expect(user.retired?).to be(false)
      end
    end
  end

end
~~~

إذا شغّلنا اختباراتنا الآن فسينجح كل شيء 🎉

وآلية عمل ذلك أبسط مما تبدو.  إذا وُجدت عدة متغيرات let بالاسم نفسه في ملف الاختبار لدينا، فستستخدم حالة الاختبار متغير let المعرَّف الأقرب إليها.

وفي شيفرتنا لدينا متغير let للعمر (age) في مجموعة الأمثلة العليا ومتغيرات let أخرى باسم age داخل مجموعات أمثلة السياقات أيضًا.

وعندما تُنفَّذ حالة الاختبار الخاصة بكون المستخدم في عمر 65 مثلًا، ستستخدم متغير let الأقرب إليها.  أي ستستخدم متغير let المعرَّف داخل مجموعة الأمثلة نفسها: `let(:age) { 65 }`.

### الخلاصة {#conclusion}

الخطافات وlet وsubject قوية للغاية.  ويمكنها أن تساعد كثيرًا في صياغة اختبارات حسنة البنية وسهلة الفهم بتقليل التكرار والضوضاء غير الضرورية داخل مجموعة الاختبارات.

لكن من السهل الإفراط في استخدامها والانتهاء بملفات اختبار يضطر القارئ فيها إلى التنقل مرارًا بين الخطافات وlet والاختبارات الفعلية ليكوّن صورة كاملة عما تفعله الاختبارات.  مما يجعل قراءة ما يجري في حالات الاختبار الفردية والتفكير فيه عملًا شاقًا.

وأدوات مشاركة الشيفرة هذه لا تكون أفضل إلا عندما تحسّن قابلية القراءة والوضوح العامين لاختباراتك.  وفي معظم الأحيان يكون من الأفضل، حرصًا على الوضوح، أن تكون شيفرة الترتيب والتفكيك في كتلة الاختبار التي تستخدمها.  تمامًا كما فعلنا في مثال قائمة المهام الأصلي.

### المهمة {#assignment}
<div class="lesson-content__panel" markdown="1">
1. TODO: Hook exercises in the testing repo
1. TODO: Subject exercises in the testing repo
1. TODO: Let exercises in the testing repo
</div>

### موارد إضافية {#additional-resources}
يحتوي هذا القسم على روابط مفيدة لمحتوى آخر.  وهو غير مطلوب، لذا اعتبره مكمّلًا.

- [https://mixandgo.com/learn/let-vs-instance-variables-in-rspec](https://mixandgo.com/learn/let-vs-instance-variables-in-rspec)
