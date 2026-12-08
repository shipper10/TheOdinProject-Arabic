# تدقيق المستودعات الأصلية لمشروع التعريب

تدقيق لمستودعات The Odin Project الأصلية لأغراض النسخة العربية.
المنهج: نُسخت المستودعات نسخًا سطحيًا (`--depth 1`) للقراءة فقط، وفُحصت ساكنًا بتاريخ 2026-11-28. لم يُعدَّل شيء في المصدر الأصلي.

> **لم يُتحقق منه:** لم يُشغَّل التطبيق الأصلي محليًا (انظر القسم 9). كل ما يلي مستمد من قراءة الشيفرة المصدرية لا من سلوك تشغيلي مُشاهَد.

## 1. المستودعات المفحوصة

| المستودع | الدور | الحجم | هل يستخدمه التطبيق وقت التشغيل؟ |
|---|---|---|---|
| `TheOdinProject/theodinproject` | تطبيق الويب (Rails) | تطبيق كامل | — |
| `TheOdinProject/curriculum` | ملفات Markdown للدروس والصور | 324 ملف `.md` خارج `archive/` و`markdownlint/` (310 في مجلدات المقررات الأحد عشر) | **نعم**، يُجلب من GitHub |
| `TheOdinProject/javascript-exercises` | مستودع تمارين للطلاب (يُستنسخ وتُشغَّل اختباراته) | 143 | لا |
| `TheOdinProject/css-exercises` | مستودع تمارين للطلاب | 154 | لا |
| `TheOdinProject/ruby-exercises` | مستودع تمارين للطلاب | 127 | لا |

تُشير الدروس إلى مستودعات التمارين الثلاثة بروابط فقط (6 روابط إلى `ruby-exercises` و3 إلى `javascript-exercises` مثلًا). ولا يحمّلها التطبيق، فليست لازمة للموقع المعرَّب.

## 2. تعليمات التطوير المقروءة

- `theodinproject`: `README.md` و`CONTRIBUTING.md` و`AGENTS.md` و`CLAUDE.md` (يحتوي `@AGENTS.md` فقط).
- `curriculum`: `README.md` و`CONTRIBUTING.md` و`LAYOUT_STYLE_GUIDE.md` و`legal_terms_of_use.md` و`license.md` و`.markdownlint-cli2.jsonc` وقواعد `markdownlint/` المخصصة (TOP001–TOP013). ولا يحتوي مستودع المنهج على `AGENTS.md` أو `CLAUDE.md`.
- يحيل `CONTRIBUTING.md` إلى صفحات ويكي GitHub (التشغيل محليًا، وإضافة درس/قسم/مقرر/مسار). **لم تُقرأ صفحات الويكي** في هذه المرحلة.

## 3. الحزمة التقنية الفعلية (من `Gemfile` و`.ruby-version` و`package.json`)

| البند | القيمة | المصدر |
|---|---|---|
| Ruby | 3.4.13 | `.ruby-version` |
| Rails | **8.1.4.1** (ملاحظة: يذكر `AGENTS.md` «Rails 8.0» والمرجع هو `Gemfile`) | `Gemfile` |
| قاعدة البيانات | PostgreSQL (`pg` و`pg_search` وعروض مادية في `db/views`) | `Gemfile` و`db/` |
| المهام الخلفية | Sidekiq 8.1.6 + sidekiq-cron (`config/schedule.yml`: تحديث العروض المادية كل 5 دقائق) | `Gemfile` و`Procfile` |
| خط الأصول | Propshaft + `jsbundling-rails` (esbuild) + `cssbundling-rails` (Tailwind CSS 4.3.3) | `Gemfile` و`package.json` |
| الواجهة الأمامية | Stimulus وTurbo وViewComponent 4.15 (نحو 40 مكوّنًا) وPrism وMermaid وChart.js | `package.json` |
| المصادقة | Devise 5 وdevise_invitable وdevise-two-factor وOmniAuth (GitHub وGoogle) | `Gemfile` |
| أخرى | أعلام الميزات Flipper وSentry وروابط FriendlyId (مع السجل التاريخي) | `AGENTS.md` والنماذج |
| الاختبارات | RSpec وCapybara + Cuprite وFactoryBot وWebMock/VCR؛ `bin/ci` و`bin/rspec`؛ المدققات: rubocop وerb_lint وStandard وstylelint | `AGENTS.md` و`config/ci.rb` |
| شكل النشر | على نمط Heroku: `Procfile` (`release` و`web` و`worker`) و`app.json` و`lib/tasks/heroku.rake` | الملفات الجذرية |
| مدير الحزم | Yarn 4.4.0 | `package.json` |

### متغيرات البيئة والاعتمادات (من `env.sample`)
`POSTGRES_USERNAME/PASSWORD` و`GITHUB_API_TOKEN` و`GITHUB_APP_ID` و`GITHUB_SECRET` و`GITHUB_WEBHOOK_SECRET` و`GOOGLE_CLIENT_ID/SECRET`. وتوجد أيضًا أجزاء Sentry والتحليلات (`shared/sentry` و`shared/analytics`)، ويحمل `config/credentials.yml.enc` اعتمادات مشفرة **لا نملكها**. ولا يُودَع أي سر في المستودع.

## 4. كيف يصل محتوى المنهج إلى الصفحة (مهم)

1. **البنية في التطبيق لا في Markdown.** تعرّف `db/fixtures/lessons/*.rb` (11 ملفًا، 287 مدخل `github_path`) كل درس: `title` و`description` و`is_project` و`github_path` و**`identifier_uuid`** ثابتًا. وتوجد المسارات والمقررات والأقسام في `db/fixtures/paths/*`. ويحمّلها `db/seeds.rb` عبر SeedFu (`lib/seeds/*_builder.rb`). ولا تحتوي ملفات Markdown على مقدمة بيانات (front matter) منتظمة.
2. **الاستيراد:** يستدعي `Github::LessonContentImporter` الدالة `Octokit.contents('theodinproject/curriculum', path: lesson.github_path)` — واسم المستودع **مكتوب ثابتًا في الشيفرة**. وتُحوَّل النتيجة إلى **HTML وقت الاستيراد** بواسطة `MarkdownConverter` (kramdown بصيغة GFM، ومحوّل مخصص في `lib/kramdown/converter/odin_html.rb`) وتُخزَّن في `contents.body` (صف واحد لكل درس؛ `Lesson has_one :content`؛ ولا عمود للغة).
3. **العرض:** يُخرج `lessons/show.html.erb` القيمة `@lesson.body.html_safe`.
4. **المزامنة:** خطاف GitHub عند الدفع ← `Github::WebhooksController` ← `Lessons::UpdateContentJob` (عند الدمج في main فقط) يعيد استيراد المسارات المعدّلة. ويشغّل كل إصدار على Heroku أيضًا `db:seed` و`curriculum:content:import`.
5. **الهوية:** يخزّن `lesson_completions` القيمة `lesson_identifier_uuid`؛ وتستخدم عناوين الدروس روابط FriendlyId مشتقة من عناوين المقررات والدروس **الإنجليزية** (`/lessons/:slug`).

### معالجة الأقسام (`lib/kramdown/*`)
يُقسَّم المحتوى إلى `<section data-title="…">` عند كل عنوان `###` من المستوى الأعلى، مع `data-title = generate_id(raw_text).parameterize`. ويستعلم `lesson_toc_controller.js` عن `section[data-title]`. **لم يُعثر على CSS/JS يعتمد على نص عنوان إنجليزي بعينه** (بحثتُ في `app/` و`lib/` و`spec/`)، لكن الآلية تعتمد على كون نص العنوان قابلًا للتحويل إلى ASCII — انظر الخطر R1.

## 5. جرد المنهج

ملفات Markdown في كل مجلد مقرر (دون `archive/`): foundations 58، intermediate_html_css 22، advanced_html_css 16، javascript 38، nodeJS 28، react 29، databases 3، ruby 50، ruby_on_rails 46، git 6، getting_hired 14 (= 310)، إضافة إلى `shared/` (2) و`templates/` (4) ووثائق المستودع.
الحجم التقريبي: **385 ألف كلمة** في ملفات المقررات الـ310 (`wc -w`، تشمل الشيفرة والروابط؛ والنثر الفعلي أقل).

ملاحظات على أنواع المحتوى:
- عناوين شائعة: "Introduction" (126 ملفًا) و"Assignment" (123) و"Lesson overview" (87) في foundations وjavascript وruby.
- كتل الشيفرة موجودة في 58 ملفًا على الأقل في `foundations` و`javascript` وحدهما.
- وسوم HTML خام في 115 ملفًا على الأقل (foundations/javascript/react)، منها **92 تضمين CodePen بوسم `<script async src=…>`**، وبضع كتل `<script>` مضمّنة.
- الصور: 108 `.png` و4 `.jpg` و`.gif` واحدة في المستودع. ومن مراجع الصور في Markdown تشير 53 إلى `cdn.statically.io/gh/TheOdinProject/…`، و**46 مسارًا نسبيًا** (مثل `../../installations/imgs/ubuntu.png`)، والباقي خارجي. وكيف تُحلّ المسارات النسبية بعد العرض في التطبيق **لم يُحدَّد بعد** (لم أجد إعادة كتابة للصور في المستورد أو المحوّل).
- أصول غير Markdown: 8 ملفات `.yml` وملفا `.json` وملفا `.csv` وغيرها (بعضها أدوات وبعضها قد يكون بيانات دروس).
- تُكتشف أقسام المقررات ديناميكيًا من أسماء المجلدات؛ فلا تُثبَّت قائمة الأولويات من التكليف.

تناقض يحتاج حلًا: 287 مسار `github_path` في البذور مقابل 310 ملف `.md` للمقررات. وتحقّقتُ لاحقًا من الفرق (انظر `i18n-pipeline/COVERAGE.md`): 3 مسارات في البذور لا ملف لها، و28 ملفًا مؤهلًا غير مذكور في البذور (22 منها مرتبط من دروس أخرى و6 يتيمة).

## 6. نصوص واجهة التطبيق

- الترجمة (i18n) غير مستخدمة عمليًا: لا يوجد سوى `config/locales/en.yml` (154 سطرًا) و`devise.en.yml` و`devise_invitable.en.yml` و`flag_actions.yml` و`team.yml` (320 سطرًا). ويظهر `t(...)` نحو 20 مرة في `app/`.
- النص مكتوب ثابتًا في معظمه داخل **176 ملف ERB** (عروض ومكوّنات)؛ ويجد فحص تقريبي بالتعابير النمطية نصًا إنجليزيًا ظاهرًا في 76 منها على الأقل، إضافة إلى نحو 49 سطر flash/notice/alert في Ruby. ولا توجد نصوص ظاهرة للمستخدم في JS على ما يبدو (فحص تقريبي: صفر نتيجة؛ ويُعاد بنمط أفضل).
- يكتب التخطيط `<html lang="en">` ثابتًا (وكذلك `layouts/admin/base.html.erb`)؛ ولا سمة `dir` في أي مكان.
- الخط: Inter عبر Google Fonts (`layouts/application.html.erb`). **ولا يحتوي Inter على حروف عربية.**
- أدوات اتجاهية: 39 تطابقًا على الأقل لـ `ml-/mr-/pl-/pr-/left-/right-/text-left/text-right` (عدّ تقريبي؛ سيكون العدد الحقيقي أعلى عند احتساب المتغيرات المتجاوبة وملفات CSS).
- صفحات ثابتة بنثر قانوني/أسئلة شائعة طويل: `about` و`faq` و`team` و`community` و`contributing` و`support_us` و`terms_of_use` و`privacy-policy` و`success_stories`. ويحتوي `team.yml` وقصص النجاح **أسماء أشخاص حقيقيين وقصصهم** — ويحتاج ذلك إلى قرار من المالك.
- نصوص ديناميكية تُبنى في Ruby: مثل `Lesson#display_title` الذي يعيد `"Project: #{title}"`.

## 7. المسارات (من `config/routes.rb`)
عامة/ثابتة: `/` و`/home` و`/about` و`/faq` و`/team` و`/community` و`/contributing` و`/support_us` و`/terms_of_use` و`/privacy-policy` و`/success_stories` و`/sitemap` و`/guides/installations` و`/guides/community/*`.
التعلّم: `/paths` و`/paths/:id` و`/paths/:path_id/courses/:id` و`/lessons/:id` (مع `completion` و`project_submissions` و`course_contents` المتداخلة) و`/courses/progress/:id` و`/lessons/preview`.
المستخدم: `/sign_in` و`/sign_up` و`/dashboard` و`/users/*` و`/notifications` و`/themes` و`/project_submissions` (مع flags وlikes) و`/interview_surveys`. ومسارات الإدارة في `config/routes/admin.rb`. و`/lookbook` للتطوير فقط.
**يجب أن تبقى جميع المسارات دون تغيير** (شرط المشروع)؛ وبما أن الروابط مشتقة من العناوين الإنجليزية فهذا يتحقق طبيعيًا ما دامت الترجمة لا تغيّر `title` الذي يستخدمه FriendlyId.

## 8. التراخيص المرصودة
- التطبيق: MIT، "Copyright (c) 2020 The Odin Project" (`license.txt`).
- المنهج: CC BY-NC-SA 4.0؛ يُنسب إلى Erik Trautman؛ والأعمال المشتقة بالترخيص نفسه (`license.md`).
- يجب أن يحمل المنهج المترجم الإسناد وShareAlike وبيانًا بأنه ترجمة مستقلة غير رسمية. ويسري قيد عدم التجارية على الاستضافة (لا إعلانات ولا ربح من موقع المنهج دون مراجعة قانونية). كما يوجد `legal_terms_of_use.md` ولم يُحلَّل بعد.

## 9. حالة التشغيل المحلي — لم يُنجز
نتائج بيئة العمل: Ruby 3.3.6 مثبّت (ويحتاج التطبيق 3.4.13)؛ Node 22 وYarn موجودان؛ أدوات عميل/عنقود PostgreSQL 16 موجودة لكن لم يُتحقق من خادم يعمل؛ وملف Docker التنفيذي موجود لكنه لم يُجرَّب. ويحتاج التطبيق أيضًا إلى رمز GitHub API لاستيراد المحتوى وإلى اعتمادات مشفرة. **الموصى به:** إجراء التشغيل الأساسي (`bin/setup` و`bin/dev` و`bin/ci`) على جهازك أو في CI/حاوية تطوير بـ Ruby 3.4.13 + Postgres، وتسجيل النتائج في هذا الملف قبل بدء المرحلة الثانية.

## 10. المخاطر

| المعرّف | الخطر | السبب | المعالجة |
|---|---|---|---|
| R1 | **العناوين العربية تكسر المراسي والأقسام** | `parameterize` على نص عربي يعطي معرّفات فارغة/متصادمة (استنتاج من سلوك Rails، **ثم اختُبر بالمحوّل الحقيقي خارج Rails**) | تحقن أداة الترجمة **المعرّف المشتق من الإنجليزية** عبر `{#id}` في kramdown في كل عنوان، مع رقعتين مقترحتين للمحوّل (`patches/`) واختبار مقارنة (`tests/converter`) |
| R2 | يكتب المستورد المستودع الأصلي ثابتًا ويخزّن نصًا واحدًا لكل درس | لا بُعد للغة | إضافة `locale` إلى `contents` (فريد لكل درس+لغة) وجعل مصدر المستورد قابلًا للضبط |
| R3 | عناوين الدروس وأوصافها ونصوص الأقسام والمقررات والمسارات في بذور قاعدة البيانات (بالإنجليزية) | لا تغطيها ترجمة Markdown | طبقة لغة مرتبطة بـ `identifier_uuid` |
| R4 | الروابط مشتقة من العناوين الإنجليزية | تجاوز `title` قد يغيّر الروابط | إبقاء المصدر الإنجليزي للروابط وعدم إعادة توليدها أبدًا |
| R5 | انجراف المصدر الأصلي | 310 ملفات تتغير باستمرار | مزامنة قائمة على التجزئة وتثبيت commit المصدر (`sync`) |
| R6 | وسوم HTML وتضمينات CodePen وMermaid | يجب أن تمر دون ترجمة وباتجاه LTR | يُعامل HTML كوحدات معتمة ويُعاد من الإنجليزية |
| R7 | الصور بمسارات نسبية (46) | آلية الحل مجهولة | التحقق على خط أساس يعمل قبل اختيار استضافة الأصول |
| R8 | نص ثنائي الاتجاه مختلط (عربي + مصطلحات/شيفرة إنجليزية) | مشكلات في علامات الترقيم والترتيب | `dir="rtl"` على `<html>` و`unicode-bidi: isolate` على `code` و`pre {direction:ltr}`؛ وفحص بصري |
| R9 | أسماء حقيقية وقصص شخصية في `team.yml` وقصص النجاح | الخصوصية والإسناد | قرار للمالك؛ الافتراضي: تُترك بالإنجليزية |
| R10 | الامتثال للترخيص | CC BY-NC-SA | تذييل إسناد وملفات ترخيص وشعار «غير رسمي» |

## 11. أسئلة مفتوحة للمالك
1. هل يحتوي `shipper10/TheOdinProject-Arabic` على **نسخة كاملة من تطبيق Rails** (الموصى به، مع المصدر الأصلي كمستودع بعيد للدمج) أم ملفات طبقة فقط؟ (انظر ARCHITECTURE.md.)
2. هدف الاستضافة والميزانية (Rails + Postgres + Redis على نمط Heroku لـ Sidekiq). لم يُذكر Redis في env.sample لكن Sidekiq يتطلبه.
3. من يراجع جودة العربية (مراجع تقني ناطق بالعربية)؟ قررتَ سابقًا ألا تهتم بالمراجعة البشرية حاليًا؛ ويبقى هذا الخيار مفتوحًا عند الحاجة.
4. هل تبقى إتاحة التبديل إلى الإنجليزية للمستخدمين (موصى بها للمقررات الكثيفة بالشيفرة)؟
5. هل يُتوقع تحقيق ربح من الموقع أو دعمه بالإعلانات؟ (قيد NC.)
