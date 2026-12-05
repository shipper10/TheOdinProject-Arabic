### مقدمة {#introduction}

ينبغي أن تكون مألوفًا جدًا مع الوحدة Enumerable التي تُدمَج في الفئتين Array وHash (وغيرهما) وتزوّدك بالكثير من دوال المكرِّرات المفيدة. ولإثبات أنه لا سحر في ذلك، ستعيد بناء تلك الدوال.

سنشرح مثالًا على كيفية عمل دالة enumerable لنعطيك فكرة عن كيفية البدء في تناول هذه الدوال. وتحديدًا سنفكك الدالة `#find` من دوال enumerable. تجد الدالة `#find` أول عنصر يطابق شرط الكتلة المعطاة وتُرجعه. وإذا لم تجد عنصرًا، فإنها تُرجع `nil`.

```ruby
a = [1, 2, 3, 4]
a.find { |n| n == 2 }
# results in `2`

a.find { |n| n == 10 }
# results in `nil`
```

السؤال الآن: كيف يمكننا إعادة بناء هذه الدالة باستخدام معرفتنا بـ yield والكتل؟ لنمر على المثال الموضح أدناه سطرًا سطرًا.

```ruby
module Enumerable
  def my_find
    self.each do |elem|
      return elem if yield(elem)
    end

    nil
  end
end

a = [1, 2, 3]
a.my_find { |n| n == 2 }
#=> 2
```

أولًا، نفعل هنا شيئًا ربما لم تره من قبل: التلاعب بفئة/وحدة موجودة في لغة Ruby. فتسمح لك Ruby بفعل ذلك. يمكننا إعادة فتح الوحدة `Enumerable` وإضافة دوالنا المخصصة إليها.

مع `self.each`، نستدعي الدالة `#each` على نسخة الكائن التي تستدعي هذه الدالة. وفي المثال، ستكون هذه مصفوفة. لذا ستشير `self` إلى المصفوفة التي تستدعي `#my_find`. ويمكننا بعد ذلك استخدام الدالة `#each` للمرور على عناصرها. وهنا تصبح `yield` مفيدة للغاية. فعند استدعائها داخل الدالة `#my_find`، ستسلّم `yield` التحكم إلى الكتلة التي زُوِّدت بها `#my_find`. وفي مثال الاستخدام تحت التعريف مباشرة، نرى أن الكتلة `{ |n| n == 2 }` تُمرَّر إلى الدالة `#my_find`. وداخل `#my_find`، يُمرَّر (yield) كل عنصر في المصفوفة إلى تلك الكتلة وسيطًا.

وإذا أرجعت الكتلة `true`/قيمة صحيحة (truthy) لعنصر ما، فإننا نُجري `return` لذلك العنصر فورًا. وإذا لم يُعثر على شيء، فسنمر على المصفوفة كلها وينتهي بنا الأمر إلى تنفيذ إرجاع `nil` في النهاية تمامًا. رائع، أليس كذلك؟

وهناك أمر آخر ربما لا تعرفه: [الفئة `Enumerator`](https://docs.ruby-lang.org/en/3.4/Enumerator.html) (بالإنجليزية). كثير من دوال Enumerable تُرجع نسخة `Enumerator` إذا لم تُمرَّر كتلة. ونرى من التوثيق أن [`Enumerable#find`](https://docs.ruby-lang.org/en/3.4/Enumerable.html#method-i-find) (بالإنجليزية) ليست مختلفة. وهذا يتيح تسلسل دوال Enumerable بطريقة نظيفة وعالية الأداء. ولحسن الحظ، فإن إنشاء `Enumerator` مباشر تمامًا. يمكنك ببساطة استخدام الدالة `to_enum`.

```ruby
module Enumerable
  def my_find
    # returns an `Enumerator` bound to this method if a block isn't given
    return to_enum(:my_find) unless block_given?

    self.each do |elem|
      return elem if yield(elem)
    end

    nil
  end
end

a = [2, 3, 4, 5, 6, 7, 9]

# find the first element that's odd at an even index
a.my_find.with_index { |num, idx| num.odd? && idx.even? }
#=> 9
```

هذه هي قوة الـ Enumerators. فلو كانت `#find` لا تستطيع إلا إرجاع نتيجة، لما كان لدينا أي طريقة لدمجها مع دوال أخرى بالتسلسل هكذا.

والآن حان وقت التمرين:

### المهمة {#assignment}

<div class="lesson-content__panel" markdown="1">

1. اعمل fork واستنسخ (clone) [مستودع الدوال المخصصة لـ enumerables](https://github.com/TheOdinProject/custom_enumerable_project) (بالإنجليزية)
1. اتبع [تعليمات التثبيت في README](https://github.com/TheOdinProject/custom_enumerable_project#installation) (بالإنجليزية) لإعداد المستودع محليًا.
1. أعد بناء كل دالة من [الدوال في الجدول في نهاية README](https://github.com/TheOdinProject/custom_enumerable_project#methods) (بالإنجليزية) وتأكد من أنها تنجح كلها في الاختبارات المرتبطة بها.

</div>
