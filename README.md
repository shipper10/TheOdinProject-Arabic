# TheOdinProject-Arabic

ترجمة عربية مستقلة وغير رسمية لمنهج [The Odin Project](https://www.theodinproject.com/). / An independent, unofficial Arabic translation of The Odin Project curriculum.

- `curriculum/en/` — لقطة للمنهج الإنجليزي الأصلي (لا تُعدَّل أبدًا). الإصدار المثبّت في `curriculum/en/.upstream-commit`.
- `curriculum/ar/` — الترجمة العربية بنفس المسارات النسبية.
- `i18n-pipeline/` — أدوات التتبع والتحقق وقاموس المصطلحات.
- `TRANSLATION_PROGRESS.md` — تقرير التقدّم (مُولَّد آليًا).

## الترخيص والإسناد
المنهج الأصلي © Erik Trautman وفريق The Odin Project، مرخّص بموجب [CC BY-NC-SA 4.0](http://creativecommons.org/licenses/by-nc-sa/4.0/). هذه الترجمة عمل مشتق وتُنشر بالترخيص نفسه (ShareAlike)، للاستخدام غير التجاري فقط. هذا المشروع **غير رسمي** ولا يتبع The Odin Project ولا يحظى بتأييده.
الكود الأصلي لتطبيق الويب مرخّص بـ MIT © The Odin Project.

## ملاحظة تقنية مهمة (للمرحلة التالية: تعديل تطبيق Rails)
تضيف أداة الترجمة إلى كل عنوان من المستوى 3 و4 معرّفًا إنجليزيًا بصيغة `{#english-id}` للحفاظ على الروابط الداخلية. لكن محوّل Kramdown المخصص في التطبيق الأصلي (`lib/kramdown/converter/odin_html.rb`) و`HtmlSections` يولّدان المعرّف من نص العنوان عبر `generate_id(raw_text).parameterize` ولا يقرآن `element.attr['id']`، لذلك **يجب تعديل المحوّل** ليستخدم المعرّف الصريح عند وجوده (وإلا ستكون المعرّفات فارغة/متصادمة للعناوين العربية). لم يُختبر هذا بعد لأن التطبيق لم يُشغَّل محليًا.
