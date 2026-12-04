### مقدمة {#introduction}

في الدرس السابق، أثبتنا فائدة [التطوير المدفوع بالاختبارات](https://en.wikipedia.org/wiki/Test-driven_development) (TDD) (بالإنجليزية) في الحفاظ على شيفرتك وعلى صفاء ذهنك. وفي هذا الدرس، سنعرّفك بصديقك المفضل الجديد، إطار الاختبار [RSpec](http://rspec.info/) (بالإنجليزية). وهو من أشهر أطر الاختبار، إذ نُزِّل أكثر من 700 مليون مرة وقت كتابة هذا الدرس، وجرى نقله للاستخدام في [اختبار Rails](https://rubygems.org/gems/rspec-rails).

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- ما هو RSpec.
- كيفية تثبيت RSpec.
- صيغة RSpec الأساسية: `describe` و`it`.

### مقدمة إلى RSpec {#introduction-to-rspec}

#### ما هو RSpec، ولماذا RSpec؟ {#what-is-rspec-and-why-rspec}

على المستوى الأساسي، RSpec لغة خاصة بمجال محدد (Domain Specific Language) مكتوبة بلغة Ruby، أو، لنا نحن البقية، لغة متخصصة في مهمة معينة. وفي هذه الحالة، المهمة هي اختبار شيفرة Ruby. وتأتي الجوهرة `rspec` مغلّفة بكل ما تحتاجه للبدء، بما في ذلك خمس جواهر: `rspec` و`rspec-core` و`rspec-expectations` و`rspec-mocks` و`rspec-support`.

وفي هذه المرحلة، قد تتساءل: *لماذا RSpec؟ بالتأكيد هناك أطر أخرى*، وأنت محق. هناك أطر أخرى. بل في وقت ما، جاءت Ruby مرفقة بـ [Test::Unit](https://github.com/test-unit/test-unit) ثم لاحقًا [Minitest](https://github.com/seattlerb/minitest) ضمن مكتبتها القياسية، والأخير لا يزال حيًا في Rails. وإذا كنت تميل إلى التشاؤم (آسفون، قصدنا *الواقعية*)، فقد يكون إطار الاختبار [Wrong](https://github.com/sconover/wrong) هو ما يناسبك. أو لعلك جائع وفي مزاج لشيء أكثر دسامة، وفي هذه الحالة قد يكون طبق جانبي من [Bacon](https://github.com/chneukirchen/bacon) هو ما تحتاجه. وفي نهاية المطاف، لا يهم أي إطار تختار ما دمت تنمّي مهاراتك في الاختبار. إن انتشار RSpec الأوسع، خصوصًا في مجتمع Rails، سبب كافٍ بالتأكيد لتعتاد عليه، لكن تنفيذ الاختبارات ينبغي أن يكون هو الغاية والأساس، لا اختيار إطار بعينه.

لكن يكفي [وعظًا](https://www.dictionary.com/browse/proselytizing) (بالإنجليزية). ضع خوذتك واربط حزامك؛ سنقفز مباشرة.

#### تثبيت RSpec {#installing-rspec}

شغّل طرفيتك واكتب `gem install rspec` لتثبيت RSpec. وبعد الانتهاء، يمكنك التحقق من إصدار RSpec لديك باستخدام `rspec --version`، التي ستعرض الإصدار الحالي لكل جوهرة من الجواهر المرفقة. وخذ دقيقة أيضًا لتنفذ `rspec --help` وتتصفح الخيارات المختلفة المتاحة.

وأخيرًا، انتقل بـ `cd` إلى مجلد مشروع تريد تهيئته للاستخدام مع RSpec واكتب `rspec --init` لتهيئة RSpec داخل المشروع. سيولّد هذا ملفين، `.rspec` و`spec/spec_helper.rb`، بحيث قد يبدو مشروعك هكذا:

```text
project
  |__lib
  |   |__calculator.rb
  |
  |__spec
  |   |__spec_helper.rb
  |
  |__.rspec
```

هذا كل شيء. في خطوتين، أصبح RSpec جاهزًا للعمل لديك. لم يكن الأمر صعبًا، أليس كذلك؟

#### الصيغة الأساسية {#basic-syntax}

ما رأيك في اختبار لنرى الصيغة؟ لننشئ «مشروعًا» جديدًا كليًا لننطلق. أنشئ مجلدًا جديدًا اسمه `ruby_testing`، وادخل إليه، وهيّئ RSpec.

```bash
mkdir ruby_testing && cd ruby_testing
rspec --init
```

كما هو متوقع، سيكون الخرج:

```text
  create   .rspec
  create   spec/spec_helper.rb
```

شغّل الاختبارات من طرفيتك باستخدام الأمر `rspec`، الذي سيُرجع «No examples found.» وهذا لا ينبغي أن يفاجئك فعلًا، لأننا لم نكتب أي اختبارات بعد. وإذا كنت لا تزال مندهشًا... فربما خذ استراحة قصيرة، أو تعال وألقِ علينا التحية في [خادم Discord الخاص بنا](https://discord.gg/fbFCkYabZB)!

```text
No examples found.


Finished in 0.00037 seconds (files took 0.21108 seconds to load)
0 examples, 0 failures
```

لنضف اختبارنا الأول. لنفترض أننا نريد إنشاء آلة حاسبة بعدة دوال نريد اختبارها. وفاءً لـ TDD، سنكتب الاختبارات قبل الشيفرة. المجلد `spec/` هو المكان الذي ستعيش فيه كل اختباراتك. باستخدام `touch` في سطر الأوامر أو عبر محرر النصوص لديك، أنشئ `calculator_spec.rb` داخل المجلد `spec/` وأضف الأسطر التالية:

```ruby
# spec/calculator_spec.rb

RSpec.describe Calculator do
  describe "#add" do
    it "returns the sum of two numbers" do
      calculator = Calculator.new
      expect(calculator.add(5, 2)).to eql(7)
    end
  end
end
```

لنمر سطرًا سطرًا.

أولًا، `RSpec.describe` كلمة مفتاحية في RSpec تعرّف «مجموعة أمثلة» (Example Group)، أي مجموعة من الاختبارات. وهي تأخذ فئة أو سلسلة نصية وسيطًا وتُمرَّر إليها كتلة (`do/end`). ويمكن تداخل كتل `describe` داخل `RSpec.describe`، كما في السطر الثاني من اختبارنا أعلاه.

الكلمة المفتاحية `it` تعرّف مثالًا منفردًا (أي اختبارًا). وتأخذ `it` وسيطًا نصيًا وتُمرَّر إليها كتلة أيضًا. وفي هذه الكتلة نعبّر عن توقعاتنا من دالة. وفي هذه الحالة تحديدًا، عندما نمرر 5 و2 إلى الدالة `#add`، نتوقع أن تُرجع 7. ويُعبَّر عن هذا بإيجاز في جملة التوقع لدينا، التي تستخدم أحد [مطابقات التساوي في RSpec](http://rspec.info/features/3-12/rspec-expectations/built-in-matchers/equality/) (بالإنجليزية)، وهو `eql`:

```ruby
expect(calculator.add(5, 2)).to eql(7)
```

هذا هو الأساس. مرة أخيرة، من البداية:

1. استخدم `RSpec.describe` للفئة
1. استخدم `describe` لمجموعة أمثلة الدالة. وبحسب العرف، تُكتب السلسلة النصية للدوال التابعة للنسخ على الصورة `#method`، بينما تُكتب السلاسل النصية لدوال الفئة على الصورة `.method`.
1. اكتب حالة الاختبار/المثال بـ `it`.
1. اكتب توقعك باستخدام `expect`. وتُسلسَل الدالة `expect` أيضًا مع `.to` للتوقعات الموجبة، أو `.to_not`/`.not_to` للتوقعات السالبة. ونحن نفضّل `.not_to`. كما ينبغي أن تقتصر على جملة توقع واحدة لكل حالة اختبار.

هناك الكثير من [مطابقات RSpec](http://rspec.info/features/3-12/rspec-expectations/built-in-matchers/) (بالإنجليزية) الأخرى التي تتيح لك أن تتوقع (`expect`) أشياء مختلفة، لا `eql` وحدها، فاستكشف التوثيق في وقتك الخاص.

#### الشيفرة الناجحة {#passing-code}

لنتابع. شغّل `rspec` من جذر المجلد، وراقب الخرج.

```text
An error occurred while loading ./spec/calculator_spec.rb.
Failure/Error:
  RSpec.describe Calculator do
    describe "#add" do
      it "returns the sum of two numbers" do
        calculator = Calculator.new
        expect(calculator.add(5, 2)).to eql(7)
      end
    end
  end

NameError:
  uninitialized constant Calculator
# ./spec/calculator_spec.rb:1:in `<top (required)>'
No examples found.


Finished in 0.0004 seconds (files took 0.16461 seconds to load)
0 examples, 0 failures, 1 error occurred outside of examples
```

إذن أرجع اختبارنا الأول خطأً. وهذا غير مفاجئ. فالخطأ `NameError` يخبرنا في جوهره أن RSpec بحث عن فئة `Calculator` لكنه لم يجدها. فلننشئها. من جذر مشروعك، أنشئ مجلد `lib/`، وبداخله `calculator.rb` وفيه فئتك. وسنبدأ كذلك بالدالة `#add`، وإلا فسيعطينا RSpec خطأً مشابهًا للسابق عندما يبحث عنها:

```ruby
# lib/calculator.rb

class Calculator
  def add(a,b)
  end
end
```

وأخيرًا، علينا أيضًا أن نخبر ملف الـ spec بالمكان الذي تُعرَّف فيه الفئة `Calculator`. ويتم هذا بسهولة باستخدام `require`:

```ruby
# spec/calculator_spec.rb
require './lib/calculator'  #=> add this

RSpec.describe Calculator do
  # ...
end
```

لو شغّلت `rspec` هذه المرة، فستحصل على أول فشل لك!

```text
F

Failures:

  1) Calculator#add returns the sum of two numbers
     Failure/Error: expect(calculator.add(5, 2)).to eql(7)

       expected: 7
            got: nil

       (compared using eql?)
     # ./spec/calculator_spec.rb:7:in `block (3 levels) in <top (required)>'

Finished in 0.28565 seconds (files took 0.6273 seconds to load)
1 example, 1 failure

Failed examples:

rspec ./spec/calculator_spec.rb:5 # Calculator#add returns the sum of two numbers
```

يُشار إلى أول فشل لنا بالحرف `F` في أعلى الخرج. تهانينا! لقد وصلت إلى جزء «الأحمر» من دورة «أحمر-أخضر-إعادة هيكلة» في TDD. يقدم RSpec قائمة بكل حالات الفشل، مع الخرج المتوقع مقابل الفعلي للدالة قيد الاختبار. وفي أسفل خرجك، يشير RSpec أيضًا إلى سطر الاختبار الفاشل، وهو في هذه الحالة حيث بدأت كتلة `it` لدينا.

لن يكون جعل هذه الدالة «خضراء» صعبًا. فـ RSpec يقدم بوضوح سببًا للفشل: كان يتوقع أن يكون الخرج `7` عندما زوّدنا الدالة بـ `(5, 2)` معاملين. لكنها أرجعت بدلًا من ذلك `nil`. لماذا قد يكون ذلك؟ حسنًا، دالتنا `#add` *تأخذ* معاملين... لكنها لا تفعل بهما شيئًا! أضف أقل قدر من الشيفرة اللازمة لجعل اختبارك ينجح:

```ruby
# lib/calculator.rb

class Calculator
  def add(a,b)
    a + b         #=> add this
  end
end
```

ثم شغّل الاختبار مرة أخرى لتحصل على نقطة واحدة، تخبرك بأن اختبارك قد نجح:

```text
.

Finished in 0.0032 seconds (files took 0.14864 seconds to load)
1 example, 0 failures
```

في هذه المرحلة، إعادة الهيكلة غير ضرورية. فالدالة `#add` في جوهرها دالة من سطر واحد. لكن مع تقدمك في تعلم Ruby، قد تجد دوالك تزداد تعقيدًا، وقد تجد أنك تحتاج إلى بذل جهد إضافي للالتزام بـ [مبادئ SOLID](https://en.wikipedia.org/wiki/SOLID_(object-oriented_design)) (بالإنجليزية). وحين يحين ذلك الوقت، فإن استخدام RSpec ودورة «أحمر-أخضر-إعادة هيكلة» سيتيح لك البرمجة بثقة، وأنت تعلم أن فئاتك وسلوكياتها لا تزال تلبي توقعاتك المحددة.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. ألقِ نظرة سريعة على [أسلوب RSpec وصيغته الموصى بهما من BetterSpecs](http://www.betterspecs.org/) (بالإنجليزية) وركّز على الإرشادات الستة الأولى.
1. حان الوقت لاستخدام معرفتك الجديدة استخدامًا جيدًا. لنكسر اختبار `Calculator` لدينا.
   1. أولًا، لننفذ حالة اختبار جديدة للدالة `#add` لديك، مكتوبة لك أدناه. شغّل الاختبار لترى الفشل. اكتب أقل شيفرة لازمة لجعل **كلا** الاختبارين ينجحان، ثم أعد الهيكلة إن لزم.

      ```ruby
      #spec/calculator_spec.rb

      RSpec.describe Calculator do
        describe "#add" do
          it "returns the sum of two numbers" do
            # removed for brevity
          end

          # add this
          it "returns the sum of more than two numbers" do
            calculator = Calculator.new
            expect(calculator.add(2, 5, 7)).to eql(14)
          end
        end
      end
      ```

   1. اكتب اختبارًا لدالة جديدة في `Calculator` (`#multiply` أو `#subtract` أو `#divide`) باستخدام كتلة `describe` جديدة. ضمّن كتلة `it` واحدة على الأقل مع جملة توقع مناسبة. اجعله ينجح، وأعد الهيكلة إن لزم.
   1. في الطرفية، جرّب تشغيل اختباراتك الفاشلة أو الناجحة باستخدام `rspec --format documentation`. ما الذي اختلف؟
   1. يقرأ RSpec إعدادات سطر الأوامر من `.rspec`، وهو أحد الملفين المولَّدين عند تهيئة RSpec في مشروع. وإذا أعجبك الخرج الذي حصلت عليه مع `--format documentation`، فيمكنك استخدام ملف `.rspec` لحمل هذا الخيار. وبذلك لن تضطر إلى كتابته في كل مرة تشغّل فيها مجموعة اختباراتك. افتح الملف في محرر النصوص لديك وأضف `--format documentation` في سطر جديد. ولمزيد من المعلومات، يمكنك قراءة المزيد عن [إعداد RSpec](http://rspec.info/features/3-12/rspec-core/configuration/) (بالإنجليزية).

</div>
