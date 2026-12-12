"""Builds the Mizan website (English at /, Arabic at /ar/) from one template.

Run: python build.py   (writes index.html and ar/index.html)
Screenshots live in assets/shots/ as <lang>-<theme>-<screen>.webp and
<lang>-<theme>-phone-<screen>.webp; the page swaps them with the theme.
"""

import os
from urllib.parse import quote

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://amrcs92.github.io/mizan-site/"
CONTACT = "amrcs1992@gmail.com"
KOFI = "https://ko-fi.com/amrashraf92"
# Where the "Get it on Ko-fi" button in the Source code section goes.
# Swap in a Ko-fi Shop item link (https://ko-fi.com/s/...) to sell it at a set price.
SOURCE_URL = KOFI
GITHUB = "https://github.com/amrcs92"

ICONS = {
    "calendar": '<rect x="3.5" y="5" width="17" height="15.5" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/><path d="M8 14h2M12 14h2M16 14h0M8 17.5h2M12 17.5h2"/>',
    "wallet": '<path d="M4 7.5A2.5 2.5 0 0 1 6.5 5H18v3"/><rect x="4" y="8" width="16" height="11" rx="2.5"/><path d="M16 13.5h.01"/>',
    "coins": '<ellipse cx="9" cy="7" rx="5" ry="2.5"/><path d="M4 7v4c0 1.4 2.2 2.5 5 2.5s5-1.1 5-2.5V7"/><path d="M10 15.4c.9 1.3 3 2.1 5 2.1 2.8 0 5-1.1 5-2.5v-4c0-1.4-2.2-2.5-5-2.5-.4 0-.7 0-1 .1"/><path d="M20 15v4c0 1.4-2.2 2.5-5 2.5s-5-1.1-5-2.5v-1.5"/>',
    "chart": '<path d="M4 20h16"/><rect x="5.5" y="12" width="3" height="5" rx="1"/><rect x="10.5" y="8" width="3" height="9" rx="1"/><rect x="15.5" y="5" width="3" height="12" rx="1"/>',
    "shield": '<path d="M12 3 5 6v5c0 4.5 3 8.3 7 10 4-1.7 7-5.5 7-10V6z"/><path d="m9 12 2 2 4-4"/>',
    "history": '<path d="M3.5 12a8.5 8.5 0 1 0 2.5-6"/><path d="M3.5 4v4h4"/><path d="M12 8v4.5l3 2"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18"/>',
    "devices": '<rect x="2.5" y="4.5" width="14" height="10" rx="1.5"/><path d="M6 18h7"/><rect x="16" y="9" width="5.5" height="11" rx="1.5"/>',
    "search": '<circle cx="11" cy="11" r="6.5"/><path d="m20 20-4.2-4.2"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m4 7 8 6 8-6"/>',
    "code": '<path d="m8 8-4 4 4 4M16 8l4 4-4 4M13.5 5l-3 14"/>',
    "coffee": '<path d="M4 9h12v5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5z"/><path d="M16 10h1.5a2.5 2.5 0 0 1 0 5H16"/><path d="M8 3.5c-.6.8-.6 1.7 0 2.5M12 3.5c-.6.8-.6 1.7 0 2.5"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M4.6 4.6 6 6M18 18l1.4 1.4M2.5 12h2M19.5 12h2M4.6 19.4 6 18M18 6l1.4-1.4"/>',
    "moon": '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>',
    "github": '<path d="M9 19c-4.3 1.4-4.3-2.5-6-3m12 5v-3.5c0-1 .1-1.4-.5-2 2.8-.3 5.5-1.4 5.5-6a4.6 4.6 0 0 0-1.3-3.2 4.2 4.2 0 0 0-.1-3.2s-1.1-.3-3.5 1.3a12.3 12.3 0 0 0-6.2 0C6.5 2.8 5.4 3.1 5.4 3.1a4.2 4.2 0 0 0-.1 3.2A4.6 4.6 0 0 0 4 9.5c0 4.6 2.7 5.7 5.5 6-.6.6-.6 1.2-.5 2V21"/>',
}

# The Mizan mark (docs/logo.svg in the app), coloured by the page's tokens so it follows the theme.
MARK = (
    '<svg class="mark" viewBox="0 0 32 32" aria-hidden="true">'
    '<circle cx="16" cy="16" r="13.75" fill="none" stroke="var(--primary)" stroke-width="2.5"/>'
    '<rect x="7" y="10" width="18" height="2.4" rx="1.2" fill="var(--primary)"/>'
    '<path d="M16 11.5 L21 23 H11 Z" fill="var(--primary)"/>'
    '<path d="M6 15h6a3 3 0 0 1-6 0z" fill="var(--brass)"/><path d="M20 15h6a3 3 0 0 1-6 0z" fill="var(--brass)"/>'
    '<rect x="8.4" y="11.5" width="1.2" height="3.5" fill="var(--primary)"/>'
    '<rect x="22.4" y="11.5" width="1.2" height="3.5" fill="var(--primary)"/></svg>'
)


def icon(name):
    return (
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" '
        f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'
    )


T = {
    "en": {
        "dir": "ltr",
        "title": "Mizan · Invoicing, installments and collections in English and Arabic",
        "desc": "Mizan tracks invoices, installments and collections for businesses that get paid over time. English and Arabic, light and dark, many currencies, roles and an activity log. Built with Laravel.",
        "nav": ["Features", "Screenshots", "Source code", "Support"],
        "other_lang": "العربية",
        "name": "Mizan",
        "other_name": "ميزان",
        "get_code": "Get the source code",
        "eyebrow": "Invoicing · Installments · Collections",
        "h1": "Know what's paid, and what's still owed.",
        "lead": "Mizan (<bdi>ميزان</bdi>, “balance”) tracks invoices, installments and collections for businesses that get paid over time: training centers, academies, schools and agencies. In English and Arabic, across several companies and currencies.",
        "cta2": "See screenshots",
        "meta": "Laravel 12 · Runs on your own server · SQLite, MySQL or PostgreSQL",
        "trust": ["English and Arabic", "Light and dark", "Many currencies", "Roles and permissions", "Activity log", "Two-factor sign-in"],
        "features_h": "Everything between the sale and the last payment",
        "features_p": "Mizan follows every invoice from the day it is made until the last installment is collected, and shows you what's late before it becomes a problem.",
        "features": [
            ("calendar", "Installments built in", "Sell in full or in up to six installments. Split evenly, or set each amount yourself with a live check that the parts add up. Each installment shows whether it's paid, due soon or overdue."),
            ("wallet", "Collections that match the money", "Record a payment against a whole invoice or one installment, with bank and reference. Overpayments flow into the next installment, and an optional email receipt goes to the student."),
            ("coins", "Many currencies, never mixed", "Every invoice keeps its own currency. Totals are shown per currency, or converted with the stored rate and labelled as converted. Rates are fetched daily or entered by hand, with full history."),
            ("chart", "Dashboard and reports", "Net sales, collected, outstanding and overdue at a glance, sales against collections over 12 months, and reports for aging, sales target, collections and commission. All export to Excel."),
            ("shield", "Roles enforced on the server", "Owner, finance manager, accountant, sales agent and auditor, plus your own roles in a permission matrix. Sales agents see only their own invoices, collections and commission."),
            ("history", "An activity log you can trust", "Every create, edit and delete on business data is recorded with its before and after values. Entries can't be edited or deleted, and users are disabled, never removed."),
            ("globe", "English and Arabic", "Every screen in both languages, with a full right-to-left layout in Arabic. Amounts, codes, dates and phone numbers stay left to right, so they read the same everywhere."),
            ("devices", "Desktop, tablet and phone", "Light, dark and system themes with checked contrast, and layouts that adapt from a phone to a wide screen, in both languages."),
            ("search", "Fast for everyday work", "Press Ctrl+K to jump to any invoice, student code, name or mobile number. Saved views, a column picker, reminders for installments due soon and an optional daily digest."),
        ],
        "gallery_h": "A closer look",
        "gallery_p": "Real screens from Mizan with its demo data, in light and dark.",
        "light": "Light",
        "dark": "Dark",
        "screens": [
            ("dashboard", "Dashboard", "Net sales, collected, outstanding and overdue, converted to the base currency with a breakdown per currency."),
            ("invoices", "Invoices", "Payment status at a glance, saved views, filters and totals per currency."),
            ("invoice-detail", "Invoice detail", "The installment schedule and every collection received, without leaving the list."),
            ("record-collection", "Record a collection", "Pick the invoice and installment; the summary shows the balance after the payment."),
            ("report-aging", "Aging report", "Outstanding balances grouped by days overdue, ready to export."),
            ("report-target", "Sales target", "Every agent against their monthly target."),
            ("currencies", "Currencies and rates", "Daily rates with history; each record keeps the rate it was made with."),
            ("users", "Users", "Invite people by email, reset passwords and disable accounts."),
            ("role-editor", "Roles and permissions", "Per-module permissions and an “own records only” scope."),
            ("activity-log", "Activity log", "Every change with its before and after values."),
        ],
        "phones_h": "In your pocket too",
        "phones_p": "Every screen adapts to the phone, in both languages and both themes.",
        "phones": [("dashboard", "Dashboard"), ("invoices", "Invoices"), ("invoice-detail", "Invoice detail"), ("record-collection", "Record a collection")],
        "money_h": "Careful with money",
        "money_p": "Accounting software has to be right, not just look right. These rules are built into Mizan and covered by its tests.",
        "money": [
            "Amounts are stored as whole minor units with a currency code, so there is no floating-point rounding.",
            "Amounts in different currencies are never added together.",
            "Every conversion keeps the exchange rate it was made with.",
            "Permissions are checked on the server, not only hidden in the interface.",
        ],
        "source_h": "Want the source code?",
        "source_p": "Mizan's source code isn't public. To get it, buy me a coffee on <span class=\"nowrap\">Ko-fi</span> and add your email in the message (you can make the message private). I'll send you the code.",
        "source_list_h": "What you get",
        "source_list": [
            "The complete Laravel 12 app, with every screen shown on this page",
            "Demo data with an account for every role",
            "A feature test suite",
            "A guide for setup and for running it in production",
        ],
        "source_btn": "Get it on Ko-fi",
        "source_subject": "Mizan source code",
        "source_or": "Questions first? Email me at",
        "support_h": "Support my work",
        "support_p": "I build Mizan and my other apps in my spare time. If Mizan helps you, you can buy me a coffee on <span class=\"nowrap\">Ko-fi</span>.",
        "support_btn": "Buy me a coffee",
        "faq_h": "Questions",
        "faq": [
            ("Who is Mizan for?", "Businesses that sell packages or services and are paid in full or in installments: training centers, academies, language schools, coaching businesses and agencies, often with several companies and currencies."),
            ("Is there a hosted version?", "No. Mizan runs on your own server, so your financial data stays with you."),
            ("What does it need to run?", "PHP 8.3 or newer, Composer, and Node.js to build the assets. It uses SQLite by default and also runs on MySQL and PostgreSQL, so any host that runs Laravel will do."),
            ("Which currencies does it support?", "Any. Each invoice keeps its own currency, and you choose the base currency for converted totals. Exchange rates come from ExchangeRate-API every day, or you enter them by hand."),
            ("How is access controlled?", "Five built-in roles and any custom roles you add, each with view, create, edit, delete and export per module, plus an “own records only” scope. Sign-in supports two-factor authentication and lets you sign out other sessions."),
            ("How do I get it?", "Buy me a coffee on Ko-fi using the button in the Source code section above, and add your email in the message. I'll send you the code. If you have questions first, email me."),
        ],
        "contact": "Contact",
        "theme": "Switch light or dark",
        "shot_alt": "Mizan screen:",
    },
    "ar": {
        "dir": "rtl",
        "title": "ميزان · الفواتير والأقساط والتحصيلات بالعربية والإنجليزية",
        "desc": "ميزان يتابع الفواتير والأقساط والتحصيلات للأعمال التي تُحصّل مستحقاتها على دفعات. بالعربية والإنجليزية، بمظهر فاتح وداكن، بعملات متعددة وأدوار وسجل نشاط. مبني على Laravel.",
        "nav": ["المزايا", "لقطات الشاشة", "الشيفرة المصدرية", "ادعمني"],
        "other_lang": "English",
        "name": "ميزان",
        "other_name": "Mizan",
        "get_code": "احصل على الشيفرة المصدرية",
        "eyebrow": "الفواتير · الأقساط · التحصيلات",
        "h1": "اعرف ما دُفع، وما بقي مستحقًا.",
        "lead": "يتابع «ميزان» الفواتير والأقساط والتحصيلات للأعمال التي تُحصّل مستحقاتها على دفعات: مراكز التدريب والأكاديميات والمدارس والوكالات. بالعربية والإنجليزية، عبر عدة شركات وعملات.",
        "cta2": "شاهد لقطات الشاشة",
        "meta": "Laravel 12 · يعمل على خادمك · SQLite أو MySQL أو PostgreSQL",
        "trust": ["عربي وإنجليزي", "فاتح وداكن", "عملات متعددة", "أدوار وصلاحيات", "سجل النشاط", "تحقق بخطوتين"],
        "features_h": "كل ما بين البيع وآخر دفعة",
        "features_p": "يتابع «ميزان» كل فاتورة من يوم إنشائها حتى تحصيل آخر قسط، ويُريك المتأخر قبل أن يصبح مشكلة.",
        "features": [
            ("calendar", "الأقساط جزء من النظام", "بِع بالدفع الكامل أو على ما يصل إلى ستة أقساط. قسّم المبلغ بالتساوي، أو حدّد كل قسط بنفسك مع تحقق فوري من أن الأجزاء تساوي الإجمالي. ويظهر لكل قسط إن كان مدفوعًا أو مستحقًا قريبًا أو متأخرًا."),
            ("wallet", "تحصيلات تطابق المبالغ", "سجّل الدفعة على الفاتورة كلها أو على قسط واحد، مع البنك والمرجع. والمبلغ الزائد ينتقل إلى القسط التالي، ويمكن إرسال إيصال بالبريد إلى الطالب."),
            ("coins", "عملات متعددة لا تختلط", "تحتفظ كل فاتورة بعملتها. تُعرض الإجماليات لكل عملة على حدة، أو تُحوَّل بالسعر المحفوظ مع الإشارة إلى أنها محوّلة. وتُجلب الأسعار يوميًا أو تُدخل يدويًا، مع سجل كامل."),
            ("chart", "لوحة التحكم والتقارير", "صافي المبيعات والمحصّل والمتبقي والمتأخر بنظرة واحدة، والمبيعات مقابل التحصيلات خلال 12 شهرًا، وتقارير أعمار الديون والمستهدف والتحصيلات والعمولات. وكلها تُصدَّر إلى Excel."),
            ("shield", "أدوار تُطبَّق على الخادم", "المالك والمدير المالي والمحاسب والمندوب والمدقق، وأدوار تضيفها بنفسك عبر جدول الصلاحيات. ولا يرى المندوب إلا فواتيره وتحصيلاته وعمولته."),
            ("history", "سجل نشاط موثوق", "يُسجَّل كل إنشاء وتعديل وحذف على البيانات مع القيم قبل التغيير وبعده. لا يمكن تعديل السجل ولا حذفه، والمستخدمون يُعطَّلون ولا يُحذفون."),
            ("globe", "العربية والإنجليزية", "كل الشاشات باللغتين، مع تخطيط كامل من اليمين إلى اليسار بالعربية. وتبقى المبالغ والرموز والتواريخ وأرقام الهواتف من اليسار إلى اليمين، فتُقرأ بالطريقة نفسها في كل مكان."),
            ("devices", "على الحاسوب والجهاز اللوحي والهاتف", "مظهر فاتح وداكن ومظهر النظام بتباين مدروس، وتخطيطات تتكيّف من الهاتف حتى الشاشة العريضة، باللغتين."),
            ("search", "سريع في العمل اليومي", "اضغط Ctrl+K للانتقال إلى أي فاتورة أو رمز طالب أو اسم أو رقم هاتف. عروض محفوظة واختيار للأعمدة وتذكير بالأقساط المستحقة قريبًا وملخص يومي اختياري."),
        ],
        "gallery_h": "نظرة أقرب",
        "gallery_p": "شاشات حقيقية من «ميزان» ببياناته التجريبية، بالمظهر الفاتح والداكن.",
        "light": "فاتح",
        "dark": "داكن",
        "screens": [
            ("dashboard", "لوحة التحكم", "صافي المبيعات والمحصّل والمتبقي والمتأخر، محوّلةً إلى العملة الأساسية مع تفصيل لكل عملة."),
            ("invoices", "الفواتير", "حالة السداد بنظرة واحدة، وعروض محفوظة وفلاتر وإجماليات لكل عملة."),
            ("invoice-detail", "تفاصيل الفاتورة", "جدول الأقساط وكل التحصيلات المستلمة، دون مغادرة القائمة."),
            ("record-collection", "تسجيل تحصيل", "اختر الفاتورة والقسط، ويعرض الملخص الرصيد بعد الدفعة."),
            ("report-aging", "تقرير أعمار الديون", "الأرصدة المستحقة مجمّعة حسب أيام التأخير، جاهزة للتصدير."),
            ("report-target", "المستهدف البيعي", "كل مندوب مقابل مستهدفه الشهري."),
            ("currencies", "العملات وأسعار الصرف", "أسعار يومية مع سجلها، وكل عملية تحتفظ بالسعر الذي تمّت به."),
            ("users", "المستخدمون", "ادعُ الأشخاص بالبريد، وأعد تعيين كلمات المرور، وعطّل الحسابات."),
            ("role-editor", "الأدوار والصلاحيات", "صلاحيات لكل وحدة، ونطاق «سجلاته فقط»."),
            ("activity-log", "سجل النشاط", "كل تغيير مع قيمه قبل التغيير وبعده."),
        ],
        "phones_h": "وفي جيبك أيضًا",
        "phones_p": "كل الشاشات تتكيّف مع الهاتف، باللغتين وبالمظهرين.",
        "phones": [("dashboard", "لوحة التحكم"), ("invoices", "الفواتير"), ("invoice-detail", "تفاصيل الفاتورة"), ("record-collection", "تسجيل تحصيل")],
        "money_h": "دقة في التعامل مع المال",
        "money_p": "برنامج المحاسبة يجب أن يكون صحيحًا، لا أن يبدو صحيحًا فقط. هذه القواعد جزء من «ميزان» وتغطيها اختباراته.",
        "money": [
            "تُخزَّن المبالغ أعدادًا صحيحة بأصغر وحدة للعملة مع رمزها، فلا أخطاء تقريب.",
            "لا تُجمع المبالغ بعملات مختلفة معًا أبدًا.",
            "كل عملية تحويل تحتفظ بسعر الصرف الذي تمّت به.",
            "الصلاحيات تُفحص على الخادم، ولا يكتفى بإخفائها من الواجهة.",
        ],
        "source_h": "تريد الشيفرة المصدرية؟",
        "source_p": "الشيفرة المصدرية لـ«ميزان» غير منشورة للعامة. للحصول عليها، ادعمني بفنجان قهوة على <span class=\"nowrap\">Ko-fi</span> واكتب بريدك الإلكتروني في الرسالة (يمكنك جعلها خاصة)، وسأرسل لك الشيفرة.",
        "source_list_h": "ما الذي تحصل عليه",
        "source_list": [
            "تطبيق Laravel 12 كاملًا، بكل الشاشات المعروضة في هذه الصفحة",
            "بيانات تجريبية بحساب لكل دور",
            "مجموعة اختبارات للمزايا",
            "دليل للتثبيت وللتشغيل على خادم إنتاج",
        ],
        "source_btn": "احصل عليها عبر Ko-fi",
        "source_subject": "الشيفرة المصدرية لميزان",
        "source_or": "عندك سؤال أولًا؟ راسلني على",
        "support_h": "ادعمني",
        "support_p": "أبني «ميزان» وتطبيقاتي الأخرى في وقت فراغي. إن أفادك «ميزان»، يمكنك أن تدعمني بفنجان قهوة على <span class=\"nowrap\">Ko-fi</span>.",
        "support_btn": "ادعمني بفنجان قهوة",
        "faq_h": "أسئلة شائعة",
        "faq": [
            ("لمن صُمّم «ميزان»؟", "للأعمال التي تبيع باقات أو خدمات وتُحصّل ثمنها كاملًا أو على أقساط: مراكز التدريب والأكاديميات ومدارس اللغات وأعمال التدريب الشخصي والوكالات، وغالبًا عبر عدة شركات وعملات."),
            ("هل توجد نسخة مستضافة؟", "لا. يعمل «ميزان» على خادمك أنت، فتبقى بياناتك المالية لديك."),
            ("ما الذي يحتاجه للتشغيل؟", "PHP 8.3 أو أحدث وComposer، وNode.js لبناء الملفات. يستخدم SQLite افتراضيًا ويعمل أيضًا على MySQL وPostgreSQL، فيكفيه أي خادم يشغّل Laravel."),
            ("ما العملات التي يدعمها؟", "أي عملة. تحتفظ كل فاتورة بعملتها، وتختار أنت العملة الأساسية للإجماليات المحوّلة. وتُجلب أسعار الصرف من ExchangeRate-API يوميًا، أو تُدخلها يدويًا."),
            ("كيف يُضبط الوصول؟", "خمسة أدوار جاهزة وأي أدوار تضيفها، لكلٍّ منها العرض والإنشاء والتعديل والحذف والتصدير لكل وحدة، مع نطاق «سجلاته فقط». ويدعم تسجيل الدخول التحقق بخطوتين وإنهاء الجلسات الأخرى."),
            ("كيف أحصل عليه؟", "ادعمني بفنجان قهوة على Ko-fi من زر قسم «الشيفرة المصدرية» أعلاه، واكتب بريدك الإلكتروني في الرسالة، وسأرسل لك الشيفرة. وإن كان لديك سؤال أولًا، راسلني."),
        ],
        "contact": "للتواصل",
        "theme": "التبديل بين الفاتح والداكن",
        "shot_alt": "شاشة من ميزان:",
    },
}


def shot(prefix, lang, theme, key):
    return f"{prefix}assets/shots/{lang}-{theme}-{key}.webp"


def img(prefix, lang, key, alt, w, h, cls="", eager=False):
    """A screenshot that follows the theme: data-light / data-dark hold both files."""
    lazy = "" if eager else ' loading="lazy"'
    return (
        f'<img class="themed {cls}"{lazy} src="{shot(prefix, lang, "light", key)}" '
        f'data-light="{shot(prefix, lang, "light", key)}" data-dark="{shot(prefix, lang, "dark", key)}" '
        f'alt="{alt}" width="{w}" height="{h}">'
    )


def browser(inner, url):
    return (
        '<div class="browser"><div class="browser-bar" aria-hidden="true"><span></span><span></span><span></span>'
        f'<div class="url" dir="ltr">{url}</div></div>{inner}</div>'
    )


def brand(t, href):
    return f'<a class="brand" href="{href}">{MARK}<span>{t["name"]}</span></a>'


def page(lang):
    t = T[lang]
    prefix = "../" if lang == "ar" else ""
    other = "../" if lang == "ar" else "ar/"
    mailto = f"mailto:{CONTACT}?subject={quote(t['source_subject'])}"
    ids = ["features", "screenshots", "source", "support"]
    links = "".join(f'<a href="#{i}">{n}</a>' for i, n in zip(ids, t["nav"]))
    trust = "".join(f"<li>{icon('check')}{x}</li>" for x in t["trust"])
    features = "".join(
        f'<div class="feature"><div class="icon">{icon(i)}</div><h3>{h}</h3><p>{p}</p></div>' for i, h, p in t["features"]
    )
    seg = (
        '<div class="seg" role="group">'
        f'<button type="button" data-theme="light" aria-pressed="true">{icon("sun")}{t["light"]}</button>'
        f'<button type="button" data-theme="dark" aria-pressed="false">{icon("moon")}{t["dark"]}</button>'
        "</div>"
    )
    first = t["screens"][0]
    tabs = "".join(
        f'<button type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}" data-key="{k}" '
        f'data-title="{n}" data-caption="{c}">{n}</button>'
        for i, (k, n, c) in enumerate(t["screens"])
    )
    preload = "".join(
        f'<link rel="prefetch" href="{shot(prefix, lang, "light", k)}">' for k, _, _ in t["screens"][1:4]
    )
    showcase_img = img(prefix, lang, first[0], f"{t['shot_alt']} {first[1]}", 1440, 900, "showcase-img")
    phones = "".join(
        f'<figure><div class="phone">{img(prefix, lang, "phone-" + k, f"{t["shot_alt"]} {n}", 780, 1688)}</div>'
        f"<figcaption>{n}</figcaption></figure>"
        for k, n in t["phones"]
    )
    money = "".join(f"<li>{icon('check')}<span>{x}</span></li>" for x in t["money"])
    source_list = "".join(f"<li>{icon('check')}<span>{x}</span></li>" for x in t["source_list"])
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faq"])
    hero_browser = browser(img(prefix, lang, "dashboard", f"{t['shot_alt']} {first[1]}", 1440, 900, eager=True), "mizan.example.com")
    hero_phone = img(prefix, lang, "phone-invoice-detail", "", 780, 1688, eager=True)

    html = f"""<!doctype html>
<html lang="{lang}" dir="{t['dir']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{t['title']}</title>
  <meta name="description" content="{t['desc']}">
  <meta name="theme-color" content="#0F766E">
  <meta property="og:title" content="{t['title']}">
  <meta property="og:description" content="{t['desc']}">
  <meta property="og:image" content="{SITE}assets/og.png">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="{prefix}assets/icon.svg" type="image/svg+xml">
  <link rel="alternate" hreflang="en" href="{SITE}">
  <link rel="alternate" hreflang="ar" href="{SITE}ar/">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{prefix}style.css">
  {preload}
  <script>try {{ const t = localStorage.getItem('theme'); if (t === 'light' || t === 'dark') document.documentElement.dataset.theme = t; }} catch (e) {{}}</script>
</head>
<body>
  <header class="topbar">
    <div class="container">
      {brand(t, './')}
      <nav class="links" aria-label="Sections">{links}</nav>
      <a class="lang-switch" href="{other}" hreflang="{'ar' if lang == 'en' else 'en'}" lang="{'ar' if lang == 'en' else 'en'}">{t['other_lang']}</a>
      <button type="button" class="theme-toggle" aria-label="{t['theme']}" title="{t['theme']}"><span class="sun">{icon('sun')}</span><span class="moon">{icon('moon')}</span></button>
      <a class="btn btn-primary btn-sm" href="#source">{icon('code')}{t['get_code']}</a>
    </div>
  </header>

  <main>
    <section class="hero">
      <div class="container">
        <div class="hero-text">
          <span class="eyebrow"><span class="dot"></span>{t['eyebrow']}</span>
          <h1>{t['h1']}</h1>
          <p class="lead">{t['lead']}</p>
          <div class="cta">
            <a class="btn btn-primary" href="#source">{icon('code')}{t['get_code']}</a>
            <a class="btn btn-ghost" href="#screenshots">{t['cta2']}</a>
          </div>
          <p class="meta">{t['meta']}</p>
        </div>
        <div class="hero-shot">
          {hero_browser}
          <div class="phone hero-phone" aria-hidden="true">{hero_phone}</div>
        </div>
      </div>
    </section>

    <div class="trust"><div class="container"><ul>{trust}</ul></div></div>

    <section class="block" id="features">
      <div class="container">
        <div class="section-head"><h2>{t['features_h']}</h2><p>{t['features_p']}</p></div>
        <div class="features">{features}</div>
      </div>
    </section>

    <section class="block alt" id="screenshots">
      <div class="container">
        <div class="section-head"><h2>{t['gallery_h']}</h2><p>{t['gallery_p']}</p></div>
        <div class="showcase">
          <div class="showcase-bar">
            <div class="tabs" role="tablist">{tabs}</div>
            {seg}
          </div>
          {browser(showcase_img, "mizan.example.com")}
          <p class="showcase-caption"><strong>{first[1]}</strong> <span>{first[2]}</span></p>
        </div>
      </div>
    </section>

    <section class="block" id="phone">
      <div class="container">
        <div class="section-head"><h2>{t['phones_h']}</h2><p>{t['phones_p']}</p></div>
        <div class="gallery-bar">{seg}</div>
        <div class="gallery">{phones}</div>
      </div>
    </section>

    <section class="block" id="money" style="padding-top: 0">
      <div class="container">
        <div class="band">
          <div>
            <h2>{t['money_h']}</h2>
            <p>{t['money_p']}</p>
          </div>
          <ul class="checks">{money}</ul>
        </div>
      </div>
    </section>

    <section class="block" id="source" style="padding-top: 0">
      <div class="container">
        <div class="source-card">
          <div>
            <span class="source-icon">{icon('code')}</span>
            <h2>{t['source_h']}</h2>
            <p>{t['source_p']}</p>
            <a class="btn btn-kofi" href="{SOURCE_URL}" target="_blank" rel="noopener">{icon('coffee')}{t['source_btn']}</a>
            <p class="source-or">{t['source_or']} <a href="{mailto}" dir="ltr">{CONTACT}</a></p>
          </div>
          <div class="source-list">
            <h3>{t['source_list_h']}</h3>
            <ul class="checks">{source_list}</ul>
          </div>
        </div>
      </div>
    </section>

    <section class="block" id="support" style="padding-top: 0">
      <div class="container">
        <div class="support">
          <span class="cup" aria-hidden="true">{icon('coffee')}</span>
          <div>
            <h2>{t['support_h']}</h2>
            <p>{t['support_p']}</p>
          </div>
          <a class="btn btn-kofi" href="{KOFI}" target="_blank" rel="noopener">{icon('coffee')}{t['support_btn']}</a>
        </div>
      </div>
    </section>

    <section class="block" style="padding-top: 0">
      <div class="container">
        <div class="section-head"><h2>{t['faq_h']}</h2></div>
        <div class="faq">{faq}</div>
      </div>
    </section>
  </main>

  <footer>
    <div class="container">
      {brand(t, './')}
      <nav>
        <a href="mailto:{CONTACT}">{t['contact']}: <span dir="ltr">{CONTACT}</span></a>
        <a href="{KOFI}" target="_blank" rel="noopener">Ko-fi</a>
        <a href="{GITHUB}" target="_blank" rel="noopener">{icon('github')}GitHub</a>
        <a href="{other}" lang="{'ar' if lang == 'en' else 'en'}">{t['other_lang']}</a>
      </nav>
    </div>
  </footer>

  <script>
    // Light / dark: starts from the visitor's system setting and remembers their choice.
    const root = document.documentElement;
    const isDark = () => (root.dataset.theme ? root.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches);
    const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
    // Resolves once the screenshots in view have their new image (or after 400 ms), so a
    // view transition never captures a half-loaded picture.
    const ready = (scope = document) => {{
      const inView = [...scope.querySelectorAll('img.themed')].filter((i) => {{
        const r = i.getBoundingClientRect();
        return r.bottom > 0 && r.top < innerHeight;
      }});
      return Promise.race([
        Promise.all(inView.map((i) => i.decode().catch(() => {{}}))),
        new Promise((r) => setTimeout(r, 400)),
      ]);
    }};
    const transition = (change, themeSwitch = false) => {{
      if (!document.startViewTransition || calm) {{ change(); return; }}
      if (themeSwitch) root.classList.add('vt-theme');
      document.startViewTransition(change).finished.finally(() => root.classList.remove('vt-theme'));
    }};
    // Screenshots: every themed image follows the page; each section's Light/Dark switch overrides its own.
    const showShots = (theme, scope = document) => {{
      scope.querySelectorAll('.seg button').forEach((x) => x.setAttribute('aria-pressed', String(x.dataset.theme === theme)));
      scope.querySelectorAll('img.themed').forEach((img) => (img.src = img.dataset[theme]));
      scope.querySelectorAll('[data-shot-theme]').forEach((el) => (el.dataset.shotTheme = theme));
    }};
    document.querySelector('.theme-toggle').addEventListener('click', () =>
      transition(() => {{
        const next = isDark() ? 'light' : 'dark';
        root.dataset.theme = next;
        try {{ localStorage.setItem('theme', next); }} catch (e) {{}}
        showShots(next);
        return ready();
      }}, true),
    );
    document.querySelectorAll('.seg button').forEach((b) =>
      b.addEventListener('click', () => {{
        if (b.getAttribute('aria-pressed') === 'true') return;
        const section = b.closest('section');
        transition(() => {{ showShots(b.dataset.theme, section); return ready(section); }});
      }}),
    );
    if (isDark()) showShots('dark');

    // Screen tabs in "A closer look".
    const tabs = [...document.querySelectorAll('.tabs [role=tab]')];
    const showcase = document.querySelector('.showcase-img');
    const caption = document.querySelector('.showcase-caption');
    const select = (tab) => {{
      const theme = document.querySelector('#screenshots .seg [aria-pressed=true]').dataset.theme;
      const base = showcase.dataset.light.replace(/-light-[^/]+\\.webp$/, '');
      transition(() => {{
        tabs.forEach((x) => x.setAttribute('aria-selected', String(x === tab)));
        showcase.dataset.light = `${{base}}-light-${{tab.dataset.key}}.webp`;
        showcase.dataset.dark = `${{base}}-dark-${{tab.dataset.key}}.webp`;
        showcase.src = showcase.dataset[theme];
        showcase.alt = '{t['shot_alt']} ' + tab.dataset.title;
        caption.querySelector('strong').textContent = tab.dataset.title;
        caption.querySelector('span').textContent = tab.dataset.caption;
        return showcase.decode().catch(() => {{}});
      }});
    }};
    tabs.forEach((tab, i) => {{
      tab.addEventListener('click', () => select(tab));
      tab.addEventListener('keydown', (e) => {{
        const step = {{ ArrowRight: 1, ArrowLeft: -1 }}[e.key];
        if (!step) return;
        const next = tabs[(i + step * (root.dir === 'rtl' ? -1 : 1) + tabs.length) % tabs.length];
        next.focus();
        select(next);
      }});
    }});

    // Gentle motion: sections rise into view. Off for reduced motion.
    if (!calm && 'IntersectionObserver' in window) {{
      const io = new IntersectionObserver(
        (entries) => entries.forEach((e) => {{
          if (!e.isIntersecting) return;
          e.target.classList.add('in');
          io.unobserve(e.target);
        }}),
        {{ rootMargin: '0px 0px -8% 0px' }},
      );
      document.querySelectorAll('.section-head, .feature, .showcase, .gallery figure, .band, .source-card, .support, .faq details').forEach((el) => {{
        el.style.setProperty('--d', ([...el.parentElement.children].indexOf(el) % 3) * 0.08 + 's');
        el.classList.add('reveal');
        io.observe(el);
      }});
    }}
  </script>
</body>
</html>
"""
    out = os.path.join(ROOT, "ar" if lang == "ar" else "", "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8", newline="\n").write(html)


if __name__ == "__main__":
    for language in ("en", "ar"):
        page(language)
    print("built")
