### مقدمة {#introduction}

تناول الدرس السابق الاختبار الوحدوي، والآن سننتقل إلى اختبار النماذج.  هنا ستكوّن فكرة عن كيفية الاختبار داخل Rails لاختبار النماذج، إضافة إلى تعمق أكبر في كيفية هيكلة هذه الاختبارات.

### نظرة عامة على الدرس {#lesson-overview}

يحتوي هذا القسم على نظرة عامة على المواضيع التي ستتعلّمها في هذا الدرس.

- ما اختبارات النماذج ومتى تُستخدم.
- كيف تشغّل اختبار نموذج.
- كيف تهيكل اختبارات النماذج.

### ما اختبارات النماذج؟ {#what-are-model-tests}

اختبار النموذج هو اختبار وحدوي في سياق Ruby on Rails.  وعند اختبار نماذجنا نريد عادةً التركيز على اختبار منطق العمل (business logic).  أي في الأساس ما يجري خلف كل نموذج ويتيح لتجربة المستخدم أن تعمل بصورة صحيحة.  وقد يعني ذلك التأكد من صحة أسعار تذاكر العروض الترويجية، أو قبول بيانات النماذج (forms) الصحيحة فقط، أو التحقق المخصص من المستخدمين وغير ذلك.  ومن المهم ملاحظة أنه ينبغي أن يكون لكل نموذج ملفه الخاص في مجلد `spec/models`.  وهذا مفيد للحفاظ على اختبارات نماذجك منظمة وقابلة للقراءة.

### إعداد الاختبار {#setting-the-test}

أول أداة سنستعرضها لإعداد البيانات هي [factory bot](https://github.com/thoughtbot/factory_bot) (بالإنجليزية).  وfactory bot جوهرة (gem) يمكنك استخدامها لإعداد بيانات الاختبار وإنشاء البيانات اللازمة لاختباراتك.  وإضافة Factory bot تشبه إضافة جواهر الاختبار الأخرى.  أضف السطر التالي إلى القسم التالي في ملف Gemfile.

```ruby
group :development, :test do

  gem "factory_bot_rails"  #Add this line.

end
```

ثم أدخل `bundle install` في الطرفية ليثبّت الجوهرة.  والآن علينا الانتقال إلى إعداد ضبط الاختبار لاستخدام Factory bot.  أولًا سننتقل إلى `spec/support/factory_bot.rb` ونضيف الضبط التالي.

```ruby
RSpec.configure do |config|
  config.include FactoryBot::Syntax::Methods
end
```

تأكد من استيراد هذا الملف (require) في `rails_helper.rb`.  ويمكنك استيراد الملف بإضافة `require support/factory_bot` أعلى الملف.  كما يوفر Rails ذلك في السطر المعلّق `Dir[Rails.root.join("spec/support/**/*.rb")].each { |f| require f }` الذي يتيح لك تحميل جميع ملفات الدعم عند الإقلاع.  وهذا مفيد لتجنب إضافة كل ملفات الدعم يدويًا، ويتجنب المشكلات إن نسيت إضافة ملف مثلًا.

وآخر ما قد تتساءل عنه هو كيف تُفرَّغ قاعدة بيانات الاختبار بين اختباراتها.  يتولى Rails ذلك تلقائيًا نيابة عنك، لكن إن لم يفعل Rails ذلك فتأكد من أنك تتبع التعليمات في ملف rails_helper.rb واحرص على السؤال في [Discord](https://discord.com/channels/505093832157691914/690591236922409012) (بالإنجليزية) أولًا!  وإذا كنت مهتمًا، يمكنك التعرف أكثر على تنظيف قاعدة البيانات في الموارد الإضافية.

### إنشاء مصنع (factory) {#creating-a-factory}

فيما يلي مثال على مصنع مستخدم.  لاحظ أن المصنع سيكون صنف User اعتمادًا على اسم مصنعك.  ويمكنك أيضًا تعريف أي عدد تريده من الخصائص، وقد يفيد التركيز على إضافة الخصائص التي تختبرها فقط وإضافتها عند الحاجة.

```ruby
# This will guess the User class
FactoryBot.define do
  factory :user do
    first_name { "John" }
    last_name  { "Doe" }
    admin { false }
  end
end
```

وعند إنشاء سجل بواسطة factory bot لديك خيار استخدام `create(:user)` الذي يعيد نسخة محفوظة من الكائن من قاعدة بياناتك، أو `build(:user)` الذي يعيد نسخة غير محفوظة من كائن.

### مثال على اختبار نموذج {#example-model-test}

في المثال التالي، من الأشياء التي نراها كثيرًا عند تسجيل المستخدمين أن المواقع تطلب بريدًا إلكترونيًا لإرسال إشعارات إلى المستخدم مثلًا.  ويمكن لـ RSpec مساعدتك في اختبار ذلك باستخدام اختبارات النماذج.  لننظر كيف سيبدو اشتراط وجود البريد الإلكتروني للمستخدم في نموذج والاختبارات المقابلة له.

```ruby
class User < ApplicationRecord
  validates :email, presence: true
end
```

في الشيفرة أعلاه ستتحقق validates من وجود البريد الإلكتروني.  وباستخدام validates سيتحقق النموذج من الشروط التالية، وهي في هذه الحالة أن البريد الإلكتروني موجود عند إنشاء السجل.  وهذا يقودنا إلى اختبار RSpec التالي حيث سنكتب السياق وما نتوقع أن تكون النتيجة.

```ruby
RSpec.describe User, type: :model do
  describe '#valid?' do
    context "when the user does not have an email address" do
      user =  build(:user)

      it "will not be valid" do
        expect(user.valid?).to be false
      end
    end
    
    context "when the user has an email address" do
      user =  build(:user, email_address: "jdoe@example.com")

      it "will be valid" do
        expect(user.valid?).to be true 
      end
    end
  end
end
```

وأحد الأمور التي ينبغي ملاحظتها أن لدينا اختبارين.  فنحن نريد اختبار الشروط الناجحة مع وجود اختبار منفصل لرفض الشرط غير الصالح.  والأمر الآخر أنه يمكنك ضبط الخصائص عند إنشاء سجل المصنع أيضًا بدلًا من العودة إلى ملف المصنع.

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. يحتوي [مستودع Factory bot](https://github.com/thoughtbot/factory_bot/blob/main/GETTING_STARTED.md#setup) (بالإنجليزية) على معلومات ممتازة للتعمق أكثر، ويوصى بشدة بقراءته لفهم factory bot بصورة أفضل.

</div>

### موارد إضافية {#additional-resources}

يحتوي هذا القسم على روابط مفيدة لمحتوى ذي صلة.  وهو غير مطلوب، لذا اعتبره مكمّلًا.

- لمثال على اختبار نموذج ومورد مفيد، يمكنك زيارة [code with Jason](https://www.codewithjason.com/write-model-tests-part/) (بالإنجليزية).
- إذا لم يكن منظّف قاعدة البيانات المدمج في RSpec يعمل في اختباراتك، فيمكنك إيجاد بديل في [قسم Database Cleaner](https://thoughtbot.com/blog/how-we-test-rails-applications#database-cleaner) في مدونة thoughtbot (بالإنجليزية).
- اقرأ [مقالة betterspecs.org](https://www.betterspecs.org/#factories) (بالإنجليزية) لاستعراض بعض أفضل الممارسات للاختبارات.
