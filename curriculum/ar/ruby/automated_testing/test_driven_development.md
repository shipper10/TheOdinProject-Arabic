### مقدمة {#introduction}

حتى الآن كنت تتعلم كيف تختبر شيفرة كتبتها، لكن هناك عملية تطوير شائعة تقلب هذا المفهوم رأسًا على عقب.  فبدلًا من كتابة الشيفرة واختبارها يدويًا حتى تعمل ثم كتابة اختبار لضمان استمرارها في العمل، يمكنك كتابة الاختبار **قبل** الشيفرة، فلا تضطر إلى إضاعة *أي* وقت في الاختبار اليدوي.  والتطوير المدفوع بالاختبارات (Test Driven Development) هو اسم عملية التطوير المقلوبة هذه.

### مخرجات التعلّم {#learning-outcomes}

راجعها الآن واستخدمها لتوجيه تعلمك.  بنهاية هذا الدرس، توقع أن:

- تعرف ما التطوير المدفوع بالاختبارات
- تعرف مزايا التطوير المدفوع بالاختبارات
- تعرف كيف تكتب الشيفرة بأسلوب TDD

### ما TDD، ولماذا نفعله؟ {#what-is-tdd-and-why-do-it}

التطوير المدفوع بالاختبارات (TDD) يعني ببساطة، في أبسط تعريف له، أنك تكتب اختبارات الدالة *قبل* الدالة نفسها.  وقد يبدو هذا مفهومًا غريبًا *حقًا*، خاصة عند أول محاولة، لكن كأي شيء آخر في البرمجة (وفي الحياة عمومًا) كلما فعلته أكثر بدا أكثر طبيعية، وصرت أفضل فيه.

واتباع التطوير المدفوع بالاختبارات مفيد خاصة وأنت ما زلت تتعلم الاختبار، لأنه سيساعدك على تعلّم كتابة شيفرة *يسهل* اختبارها منذ البداية، بدلًا من إعادة كتابة الدوال لجعلها قابلة للاختبار.

وفائدة أخرى لكتابة الشيفرة بأسلوب TDD أنها *تضمن* أن شيفرتك ستُختبر.  فعند كتابة الشيفرة بنية اختبارها لاحقًا، يسهل جدًا تأجيل الاختبار فترة طويلة حتى لا يحدث أبدًا، والاختبار *قبل* كتابة الشيفرة المعنية يزيل هذا الإغراء.  وكما ذُكر في المقدمة، فإن تطوير مشروع بأسلوب TDD يعني ألا تضطر إلى اختبار كثير من الوظائف يدويًا، إن اضطررت أصلًا، والوقت الذي كنت ستقضيه في الاختبار اليدوي قد يتراكم سريعًا في مشروع كبير.  وآخر فوائد نهج TDD أنه يساعدك على تخطيط التصميم بصورة أفضل واكتشاف الأخطاء مبكرًا في العملية، لأن اختباراتك *تقود* تطويرك.

وينبغي أن نذكر هنا مع ذلك أن *الجميع* لا يتفقون على أن TDD هو الطريق الأمثل.  فهناك كثير من المطورين الذين يكتبون الاختبارات بعد كتابة الشيفرة.  وعندما تتعلم الاختبار أول مرة فالأفضل لك على الأرجح أن تكتب الاختبارات بعد شيفرتك، لتركز على تعلم الاختبار بمعزل عن غيره.  لكن لا تتردد في تجربة TDD متى شعرت بارتياح أكبر مع الاختبار!

#### أحمر أخضر إعادة هيكلة {#red-green-refactor}

عندما تكتب اختبارك أول مرة في التطوير المدفوع بالاختبارات يكون في ما يُعرف بالحالة `red` (الحمراء)، لأنه عند تشغيل الاختبار سيفشل وسيكون الناتج أحمر.  وحالما تكتب دالة تجتاز الاختبار تصبح في الحالة `green` (الخضراء)، فقد نجح الاختبار الآن وسيكون ناتجه أخضر.  وبعد اجتياز اختبارك يمكنك إعادة هيكلة الدالة `refactor`، مستخدمًا الاختبار للتأكد من أن دالتك ما زالت تعمل كما هو مقصود بعد إعادة الهيكلة.

![مخطط يوضح دورة أحمر-أخضر-إعادة هيكلة](https://cdn.statically.io/gh/TheOdinProject/curriculum/ab4656dabe528812c252eb7393452251a744e57b/ruby_programming/automated_testing/test_driven_development/imgs/00.png)

تُعرف دورة التطوير هذه بـ red-green-refactor (أحمر-أخضر-إعادة هيكلة)، وهي في صميم عملية TDD.  وعند اتباع TDD ستكرر هذه الخطوات الثلاث على كل وحدة عمل يحتاجها مشروعك حتى تنتهي!

وأحد الجوانب الأساسية في دورة red-green-refactor التي *ليست* في اسمها هو أن الشيفرة التي تكتبها للانتقال من `red` إلى `green` ينبغي أن تكون **الحد الأدنى** المطلوب لاجتياز الاختبار.  فإذا وجدت أن الوظيفة التي تضيفها تفعل في الواقع *أكثر* مما يُختبر، فهذه علامة على أن دالتك تفعل على الأرجح أكثر من اللازم، أو ربما أن اختباراتك لا تختبر كل الوظائف الصحيحة.

#### أمثلة TDD {#tdd-examples}

لنستعرض نهج TDD على صنف أساسي.

لنفترض المسألة العامة:

أنشئ صنف `Square` يأخذ عددًا صحيحًا عند التهيئة لطول كل ضلع، وله دالة `#area` ودالة `#perimeter` تعيدان (كما خمنت على الأرجح) مساحة المربع ومحيطه على الترتيب.

ابدأ بإنشاء مجلد يضم هذا المثال، ثم مجلدي `lib` و`spec` لاحتضان الصنف والمواصفات على الترتيب.  بعد ذلك أنشئ ملفي المواصفات والصنف.  وأخيرًا افتح مجلد المثال في محرر النصوص لتبدأ بأسلوب TDD!

~~~ bash
mkdir tdd-lesson
cd tdd-lesson
mkdir lib
mkdir spec
touch lib/square.rb
touch spec/square_spec.rb
code .
~~~

والآن، كيف قد تريد أن تنفّذ إنشاء هذا الصنف بأسلوب TDD؟  حسنًا، أنت تعرف أنك تحتاج إلى وصف (`describe`) صنف اسمه `Square`، وأنك ستحتاج إلى وصف دالته `#area`، فابدأ بإعداد ذلك كله في ملف `square_spec.rb`:

~~~rb
require_relative '../lib/square'

describe Square do
  describe "#area" do

  end
end
~~~

وبما أن `Square` سيُهيَّأ بطول ضلع، فنفّذ هذه التهيئة في كتلتي `context` مختلفتين لتتمكن من تهيئة مربعات بأحجام مختلفة لاختبار الدالة:

~~~rb
require_relative '../lib/square'

describe Square do
  describe "#area" do
    context 'when side length is 4' do
      let(:size_4_square) { described_class.new(4) }
    end

    context 'when side length is 6' do
      let(:size_6_square) { described_class.new(6) }
    end
  end
end
~~~

بعد ذلك أضف كتلة `it` إلى كل سياق لاختبار أن الدالة تعمل كما تتوقع فعلًا:

~~~rb
require_relative '../lib/square'

describe Square do
  describe "#area" do
    context 'when side length is 4' do
      let(:size_4_square) { described_class.new(4) }

      it 'returns 16' do
        expect(size_4_square.area).to eq(16)
      end
    end

    context 'when side length is 6' do
      let(:size_6_square) { described_class.new(6) }

      it 'returns 36' do
        expect(size_6_square.area).to eq(36)
      end
    end
  end
end
~~~

حسنًا، هكذا تكون قد أعددت اختبار `#area`، والآن شغّل الاختبارات بإدخال `rspec` في الطرفية!

![لقطة شاشة للخطأ الظاهر عند تشغيل مجموعة الاختبارات في هذه المرحلة، وهو NameError: uninitialized constant Square. النص أحمر.](https://cdn.statically.io/gh/TheOdinProject/curriculum/ab4656dabe528812c252eb7393452251a744e57b/ruby_programming/automated_testing/test_driven_development/imgs/01.png)

ينبغي أن تكون النتيجة مثل الفشل/الخطأ *الأحمر* أعلاه، لأنك لم تنفّذ `Square` إطلاقًا بعد.  وهذه هي مرحلة `red` من دورة red-green-refactor المذكورة سابقًا، فالخطوة التالية هي جعلها `green` بتنفيذ الوظيفة المتوقعة!  افعل ذلك الآن في ملف `lib/square.rb`:

~~~rb
class Square
  def initialize(side_length)
    @side_length = side_length
  end

  def area
    @side_length * @side_length
  end
end
~~~

والآن إذا شغّلت مجموعة الاختبارات مرة أخرى فينبغي أن تحصل على ناتج *أخضر* جميل يشير إلى عدم وجود إخفاقات!  جرّب ذلك بإدخال `rspec` في الطرفية مجددًا:

![لقطة شاشة توضح أن الاختبارين ينجحان الآن. النص أخضر.](https://cdn.statically.io/gh/TheOdinProject/curriculum/ab4656dabe528812c252eb7393452251a744e57b/ruby_programming/automated_testing/test_driven_development/imgs/02.png)

نجاح!  أنت الآن في المرحلة الخضراء من دورة red-green-refactor!  يمكنك الآن إعادة الهيكلة وأنت تعلم أن بإمكانك استخدام الاختبار للتأكد من الحفاظ على الوظائف الموجودة التي بنيتها، ربما بهذه الصيغة:

~~~rb
class Square
  def initialize(side_length)
    @side_length = side_length
  end

  def area
    @side_length ** 2
  end
end
~~~

نعم، هذا أنظف قليلًا!  ويمكنك تشغيل `rspec` مجددًا للتأكد من أن الاختبارات ما زالت تنجح:

![لقطة شاشة توضح أن الاختبارين ما زالا ينجحان. النص أخضر.](https://cdn.statically.io/gh/TheOdinProject/curriculum/ab4656dabe528812c252eb7393452251a744e57b/ruby_programming/automated_testing/test_driven_development/imgs/02.png)

يبدو أنك بخير!  والآن نفّذ دالة `#perimeter`!  اكتب الاختبار أولًا:

~~~rb
require_relative '../lib/square'

describe Square do

  # omitted for brevity

  describe "#perimeter" do
    context 'when side length is 4' do
      let(:size_4_square) { described_class.new(4) }

      it 'returns 16' do
        expect(size_4_square.perimeter).to eq(16)
      end
    end

    context 'when side length is 6' do
      let(:size_6_square) { described_class.new(6) }

      it 'returns 24' do
        expect(size_6_square.perimeter).to eq(24)
      end
    end
  end
end
~~~

شغّل الاختبار للتأكد من أنه يفشل كما تتوقع:

![لقطة شاشة توضح أن اختبارين ينجحان الآن واختبارين يفشلان في مجموعة الاختبارات. الخطأ الظاهر هو NoMethodError: undefined method `perimeter` for #<Square:0x000055f96bad77e8 @side_length=6>. النص أحمر.](https://cdn.statically.io/gh/TheOdinProject/curriculum/ab4656dabe528812c252eb7393452251a744e57b/ruby_programming/automated_testing/test_driven_development/imgs/03.png)

الآن اكتب الحد الأدنى من الوظائف المطلوبة لجعل الاختبارات تنجح:

~~~rb
class Square
  def initialize(side_length)
    @side_length = side_length
  end

  def area
    @side_length ** 2
  end

  def perimeter
    @side_length * 4
  end
end
~~~

ثم شغّل الاختبارات للتأكد من أنها تنجح:

![لقطة شاشة توضح أن الاختبارات الأربعة كلها تنجح الآن في مجموعة الاختبارات. النص أخضر.](https://cdn.statically.io/gh/TheOdinProject/curriculum/ab4656dabe528812c252eb7393452251a744e57b/ruby_programming/automated_testing/test_driven_development/imgs/04.png)

وبما أن هذا لا يبدو بحاجة إلى إعادة هيكلة، فقد انتهينا!

### المهمة {#assignment}

TODO: Exercise: Finishing TDD'ing a few more methods in the example class used in the content

TODO: Exercise: TDD a value object

TODO: Exercise: TDD a class that has a collaborator which doesn't exist yet using mocks

### موارد إضافية {#additional-resources}

يحتوي هذا القسم على روابط مفيدة لمحتوى آخر.  وهو غير مطلوب، لذا اعتبره مكمّلًا.

اقرأ ["TDD is Dead. Long Live Testing"](http://david.heinemeierhansson.com/2014/tdd-is-dead-long-live-testing.html) (بالإنجليزية) لدايفد هاينماير هانسون (DHH) لتطلع على وجهة نظر معارضة لـ TDD
