# مكتبة مهارات الذكاء الاصطناعي

**العربية** · [English](README.md) &nbsp; / &nbsp; [دليل التثبيت](docs/installation.md) · [المساهمة](CONTRIBUTING.md) · [سجل التغييرات](CHANGELOG.md)

[![حالة الاختبارات](https://github.com/y9090oussefwork/agent-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/y9090oussefwork/agent-skills/actions/workflows/validate.yml)

مكتبة مهارات مستقلة بتتبع معيار [Agent Skills](https://agentskills.io/specification). تقدر تختار المهارة اللي محتاجها وتثبّتها لوحدها في Codex أو Claude Code أو Google Antigravity. كل مهارة معاها تعليماتها ومراجعها وقوالبها وأدواتها الاختيارية.

## المهارات المتاحة

| المهارة | هتساعدك في إيه؟ | اللغات |
| --- | --- | --- |
| [Premium Brand Studio](skills/premium-brand-studio/SKILL.md) | جمع البريف، وبحث السوق، وتنفيذ العدد المطلوب من الهويات المختلفة، وتجهيز دليل الاستخدام ومواد الإطلاق وتصور للموقع على الموبايل والكمبيوتر. | العربية والإنجليزية |
| [Reels Strategy](skills/reels-strategy/SKILL.md) | بحث استراتيجية الريلز، واختيار الأفكار، وكتابة الهوك وسيناريو التصوير، وتحليل المشاهدة والتفاعل والاستفسارات. | العربية والإنجليزية |

**مهارة الريلز** بتخدم إنستجرام وفيسبوك وتيك توك ويوتيوب شورتس. تقدر تطلب مرحلة واحدة أو حملة كاملة. ابدأ من [الدليل العربي المستقل](standalone/reels-strategy.md) لو هتستخدمها في الشات من غير تثبيت. وللتصوير استخدم [ورقة السيناريو](skills/reels-strategy/assets/shoot-sheet.md).

```text
$reels-strategy عندي ورشة تعديل هدوم. اكتب ريل ٢٠ ثانية من غير ظهور وش، يساعد اللي جاي يقصّر بنطلون يفتكر يجيب إيه. معنديش صور عملاء ولا رابط حجز.
```

المفروض تستلم تجربة تقدر تصوّرها، وطلب واحد يناسب هدف الفيديو. لتثبيت المهارة لوحدها استخدم `--skill reels-strategy` في أوامر التثبيت.

لو عايز [مادة المشاهد يستخدمها](skills/reels-strategy/references/resources.md)، جرّب «ورّيني أختبر إيه لو المستخدم رفض إذن الكاميرا، وجهّز برومبت يقدر ينسخه، ولقطة للحفظ وسبب للمتابعة. الخاص مش متاح». هتلاقي الإجابة في الفيديو والبرومبت في الوصف.

### مهارة الهوية البصرية

**ابدأ بالبريف.** لو عندك تفاصيل جاهزة، شاركها مع الوكيل في مساحة خاصة أو استخدم [الاستمارة العربية](skills/premium-brand-studio/assets/brief-ar.md). الأسئلة بتتغيّر حسب النشاط. شركة خدمات ممكن تحتاج حجز استشارة، ومبادرة تعليمية ممكن تحتاج دليل للفصول. حدّد عدد الاتجاهات الكاملة، ولو محتاج أفكار مبدئية قبلها اذكر عددها بشكل منفصل.

[أسئلة البريف](skills/premium-brand-studio/references/intake.md) · [القطاعات](skills/premium-brand-studio/references/sectors.md) · [المصادر](skills/premium-brand-studio/references/sources.md) · [التوجيه الفني](skills/premium-brand-studio/references/art-direction.md) · [التسليم](skills/premium-brand-studio/references/production.md) · [أدوات الفحص](skills/premium-brand-studio/references/tools.md)

## التثبيت السريع

لو عندك Git وNode.js، افتح سطر الأوامر في مشروعك وشغّل الأمر ده. اختار الأداة ونطاق التثبيت لما تظهر الاختيارات.

```sh
npx skills add y9090oussefwork/agent-skills --skill premium-brand-studio
```

ولو عايز **كل المهارات** وتختار بنفسك الأداة اللي هتستخدمها، شغّل الأمر ده بدل الأول.

```sh
npx skills add y9090oussefwork/agent-skills --skill '*'
```

راجع النسخ الموجودة واختيارات أداة التثبيت قبل التأكيد. لو عايز تعاين الخطوات وتضمن الحفاظ على النسخة الحالية، استخدم [المثبّت المحلي](docs/installation.md).

## التثبيت اليدوي واستدعاء المهارة

انسخ [مجلد المهارة بالكامل](skills/premium-brand-studio/) جوّه المكان المناسب من الجدول، وافتح جلسة جديدة في المشروع. نسخة واحدة في المسار المشترك تكفي لـ Codex وAntigravity.

| الأداة | داخل مشروع | لكل مشاريع المستخدم | الاستدعاء |
| --- | --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/` | `~/.agents/skills/` | `$premium-brand-studio` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `~/.claude/skills/` | `/premium-brand-studio` |
| [Google Antigravity](https://antigravity.google/docs/skills/) | `.agents/skills/` | `~/.agents/skills/` | `/premium-brand-studio` |

لو بتستخدم أداة تانية بتدعم المعيار، اتبع مكان التثبيت الخاص بيها. لو الشات بيدعم المرفقات بس، ارفق [النسخة المستقلة](standalone/premium-brand-studio.md) واطلب منه يتبعها.

```text
$premium-brand-studio ابدأ بريف شركة محاسبة في مصر والإمارات.
محتاج اتجاهين كاملين والموقع هدفه عرض الخبرة وطلب استشارة.
```

```text
/premium-brand-studio Interview me about a free education initiative.
We need one identity, a parent registration journey and a separate path for volunteers.
```

## التثبيت المحلي والتحديث

بعد تنزيل المستودع ومراجعته، شغّل الأوامر دي من المجلد الرئيسي باستخدام Python 3.9 أو أحدث. على Windows استخدم `py -3` مكان `python3`. الأمر الأول بيعرض المهارات، والتاني للمعاينة، والأخير بيثبّت المهارة للمستخدم الحالي.

```sh
python3 install.py --list
python3 install.py all --personal --skill premium-brand-studio --dry-run
python3 install.py all --personal --skill premium-brand-studio
```

للتحديث اليدوي، راجع التغييرات وانقل النسخة القديمة لمكان آمن خارج مجلدات اكتشاف المهارات، وبعدها أعد التثبيت. لإلغاء التثبيت انقل مجلد المهارة المطلوبة بس، وراجع تأثير الخطوة على الأدوات اللي بتشارك نفس المسار. لو استخدمت أداة التثبيت المباشر، راجع [إرشادات التحديث والإزالة](docs/installation.md).

## تنظيم المكتبة

| المكان | وظيفته |
| --- | --- |
| [المهارات](skills/) | مجلد مستقل لكل مهارة. لإضافة مهارة، أنشئ `skills/<name>/SKILL.md` واستخدم اسم المجلد نفسه في بيانات المهارة. |
| [النسخ المستقلة](standalone/) | نسخة مختصرة للاستخدام اليدوي من غير اكتشاف المهارة مرتين. |
| [المثبّت](install.py) | تثبيت محلي على مستوى المستخدم أو مشروع واحد. |
| [الأدلة](docs/) | التثبيت والتحقق والصيانة. |
| [الاختبارات](tests/) | فحص التعليمات والروابط والتثبيت والعزل والأدوات المساعدة. |

راجع [دليل المساهمة](CONTRIBUTING.md) قبل إضافة مهارة. احتفظ ببريفات العملاء وشغلهم في مساحة خاصة خارج المستودع.

**المتطلبات والحدود.** تقدر تبدأ المقابلة وتستخدم التعليمات من غير Python. البحث على الإنترنت محتاج اتصال. لو توليد الصور مش متاح، ممكن تستخدم رسومات متجهة أو تخطيطات مشروحة. أدوات الفحص بتراجع الملفات والتباين والتقدم، والتقييم البصري محتاج مراجعة بشرية. لو الجلسة وقفت، اطلب سجل التقدم وكمّل من أول اتجاه ناقص.

**الترخيص.** لسه ما اتحددش ترخيص للمشروع. تواصل مع المالك قبل تعديل المحتوى أو إعادة توزيعه.
