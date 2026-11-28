# تقرير مقارنة المنهج بملفات البذور (COVERAGE)

تاريخ التحقق: 2026-11-28 — المصدر: `db/fixtures/lessons/*.rb` في `TheOdinProject/theodinproject` (commit `fd37af63`) مقابل لقطة المنهج `curriculum/en` (commit `beeabd53`).
الأمر القابل للإعادة: `python3 i18n-pipeline/odin_i18n.py coverage`

## الأرقام
- مدخلات `github_path` في البذور: **287** (كلها فريدة).
- ملفات `.md` المؤهلة في المقررات (دون `archive/` والوثائق القانونية): **312**.
- مسارات في البذور لا وجود لها في المنهج: **3** (التفصيل أدناه).
- ملفات مؤهلة غير مذكورة في البذور: **28** (22 منها مرتبطة من دروس أخرى، و6 يتيمة).

## المسارات الثلاثة المفقودة — النتيجة

| مسار البذرة | السبب | القرار |
|---|---|---|
| `/foundations/the_back_end/introduction_to_the_backend_lesson.md` | مدخل **قديم مكرر** في `foundation_lessons.rb`؛ الدرس الفعلي مسجّل أيضًا في `shared_lessons.rb` بالمسار `/shared/the_back_end/introduction_to_the_backend_lesson.md` والملف موجود هناك. | يُترجم الملف في `shared/the_back_end/`. لا يُفقد أي درس. لم أتحقق بعدُ من سلوك التطبيق الأصلي مع المسار القديم (يحتاج تشغيل التطبيق). |
| `/foundations/the_back_end/introduction_to_frameworks.md` | كما سبق. | كما سبق. |
| `/javascript/javascript_and_the_backend/project_wheres_waldo_a_photo_tagging_app.md` | درس مؤرشف بعنوان «Where's Waldo … (OLD)» (`accepts_submission: false`)؛ الملف موجود فقط في `archive/` (استبعدتُ `archive/` من اللقطة)، والنسخة الحديثة موجودة في `react/react_and_the_backend/project_wheres_waldo_a_photo_tagging_app.md` وهي ضمن الترجمة. | **غير مُترجم عمدًا** (مؤرشف). موثّق هنا ولن يُخفى: إن ظهر الدرس القديم في التطبيق فسيعرض الإنجليزية عبر آلية الرجوع (fallback). قرار يحتاج تأكيدك. |

## الملفات المؤهلة غير المذكورة في البذور (28)

**أ) أدلة التثبيت المرتبطة من دروس أخرى (22 ملفًا)** — مثل `foundations/installations/installation_guides/**` و`.../postgresql/*` و`ruby/introduction/installation_guides/**` وملف `actioncable_lesson.md`. الدروس الإنجليزية تربط إليها عبر روابط GitHub (`github.com/TheOdinProject/curriculum/blob/main/...`) ولا يعرضها التطبيق مباشرة. ستُترجم، لكن **روابطها في الدروس العربية ستبقى حاليًا إلى النسخ الإنجليزية** (قاعدة تطابق الروابط في الفحص الآلي). سأضيف لاحقًا خطوة صريحة وموثّقة لإعادة توجيه هذه الروابط إلى النسخ العربية بعد اكتمال ترجمتها واستضافتها، مع اختبار لها.

**ب) ملفات يتيمة غير مرتبطة من أي مكان (6 ملفات)** — `ruby/automated_testing/{introduction,rspec_part_one_basics,rspec_part_two_code_sharing,test_driven_development}.md` و`ruby_on_rails/testing/{model_testing,unit_testing}.md`. غير مسجّلة في البذور وغير مرتبطة من دروس أخرى؛ يبدو أنها بقايا قديمة. **لن تُستبعد صمتًا**: تُتبع بحالة «لم تُترجم» وتُؤجَّل إلى آخر القائمة، وقراري النهائي بشأنها (ترجمة أو أرشفة) سأعرضه عليك قبل البدء بها.

## ما لم يُتحقق منه
- هل يستورد التطبيق الأصلي فعليًا المسارين القديمين تحت `/foundations/the_back_end/` أم يفشل عنهما؟ يتطلب تشغيل `curriculum:content:import`.
- كون `archive/` خارج نطاق الترجمة قرار مقترح؛ لم أترجم ما فيه.
