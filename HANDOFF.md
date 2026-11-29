# ملف التسليم: موقع «فصلي عن بُعد»

## مكان كل شيء
- الموقع المنشور: https://claude.ai/artifact/8cz5rBk5FsSDG73W1uHG34 (حدّثه بالنشر على هذا الرابط نفسه، بعد قراءته أولاً بـ action: read).
- الرابط العام (بدون Claude): https://fasli-1u4.pages.dev — مشروع Cloudflare Pages اسمه fasli (رفع مباشر Direct Upload، ليس مربوطاً بـ Git). لا تستخدم GitHub Pages ولا Netlify (اسم حساب GitHub لا يجب أن يظهر في الرابط، ورصيد Netlify انتهى).
  طريقة التحديث: من متصفح تطبيق Claude على لابتوب المعلم (Cloudflare مسجّل الدخول فيه): dash.cloudflare.com/<account>/pages/view/fasli/deployments/new ← Production ← حقن الملفات بـ JavaScript: fetch من raw.githubusercontent.com/yy88ii88oos-ux/aljasad/<SHA الكامل>/ (index.html و book/*.jpg) ← File بنوع صحيح (text/html / image/jpeg) مع webkitRelativePath='fasli/<path>' ← DataTransfer ← input[webkitdirectory] + change ← Save and deploy. ملاحظة: Cloudflare يعيد استخدام الملف المطابق بالمحتوى، فإن ظهر index.html كنص عادي غيّر محتواه قليلاً.
- المستودع: yy88ii88oos-ux/aljasad، الفرع: claude/kind-darwin-tqb15n
- مصدر الصفحة: site/body.html (ملف واحد؛ يُنشر كما هو كـ Artifact).
- index.html = نفس الملف مغلفاً بـ doctype للفتح المحلي. أعد توليده بعد كل تعديل:
  { printf '<!doctype html>\n<html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>فصلي عن بُعد</title><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"></head><body>\n'; cat site/body.html; printf '\n</body></html>\n'; } > index.html

## المواد (مفاتيحها في الكود)
- sci العلوم والـ art التربية الفنية: الصف الخامس الابتدائي.
- soc الدراسات الاجتماعية والـ life المهارات الحياتية والأسرية: الصف الأول المتوسط.
- الفصل الدراسي الأول 1448هـ. المعلم: سند عمر حقوي، مدرسة القيروان.

## بنية الكود داخل body.html
- L: كائن الدروس. دروس sci/art مكتوبة كاملة، ودروس soc/life عبر الدالة C(...).
- W: الأسابيع 1–19 مع الإجازات. sci/art في W مباشرة، وsoc/life تأتي من SUBX وتُدمج بالأسبوع.
- FIG: الرسومات (SVG). att(id, رقم_الشريحة, اسم_الرسمة) تُلحق رسمة بشريحة.
- BOOK و BOOKREV: صفحات كتاب الطالب لكل درس ولكل مراجعة/تقويم.
- الواجهة: plan(sub) تعرض ورقة توزيع المنهج، lessonPage، reviewPage، والعرض buildDeck/present.
- زر الألوان: PALS + applyTheme.
- BOOKIMG: صور صفحات الكتاب لكل درس (مجلد book/ في جذر المستودع، وتُنشر بنفس المسار مع الـ Artifact عبر publish_files). تظهر في lessonPage داخل <details class="pages">.
- النشر: publish_files بالـ slug الكامل 3db62e7c-0822-43bc-8809-46b107951d93، مع index.html=site/body.html وملفات book/*.jpg.

## المنجز
- خطة الأسابيع للمواد الأربع مطابقة لصور توزيع المنهج.
- صفحات الكتاب مربوطة لمادتي العلوم والدراسات الاجتماعية.
- صور صفحات الأسبوع 14 مضافة: العلوم 174–181 (مصادر الطاقة) والاجتماعيات 120–131 (غزوات النبي ﷺ). تحتوي مربعات إجابات «تحضيري».

## المتبقي

1. ربط صفحات الكتاب لمادتي التربية الفنية والمهارات الحياتية والأسرية (ينتظر صور الفهرس من المعلم).
2. أفكار تحسين اتُفق عليها: زر «اكشف الإجابة» في العرض، تقليل النص في الشرائح، تعليم الدرس بأنه «تم شرحه»، رسومات للدروس التي بلا رسمة.

## تفضيلات المعلم
- واجهة بسيطة تشبه ورقة توزيع المنهج المطبوعة.
- استهلاك توكن أقل: عدّل أجزاء الملف بدقة ولا تُعِد كتابته كاملاً.
- لا ترفق كتب PDF كاملة في المحادثة (حجمها كبير)؛ المعتمد صور الفهارس.
