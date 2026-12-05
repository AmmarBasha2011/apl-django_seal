"""مولّد تلقائياً — مكتبة django_seal لـ APL.

مكتبة seal للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية seal، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_SEAL_FUNCS = {
    "سيل_ابس_سيل_اب_إعداد": "seal.apps.SealAppConfig",
    "سيل_ابس_سيل_اب_إعداد_ريدي": "seal.apps.SealAppConfig.ready",
    "سيل_كويري_جلب_ريستريكتيد_سيليكت_ريلاتيد_جيتيرس": "seal.query.get_restricted_select_related_getters",
    "سيل_كويري_جلب_ونريستريكتيد_سيليكت_ريلاتيد_جيتيرس": "seal.query.get_unrestricted_select_related_getters",
    "سيل_كويري_سيلابل_كويري_ضبط": "seal.query.SealableQuerySet",
    "سيل_كويري_سيلابل_كويري_ضبط_اس_ماناجير": "seal.query.SealableQuerySet.as_manager",
    "سيل_كويري_سيلابل_كويري_ضبط_سيل": "seal.query.SealableQuerySet.seal",
    "سيل_كويري_سيليد_موديل_يتيرابل": "seal.query.SealedModelIterable",
    "سيل_كويري_والك_سيليكت_ريلاتيدس": "seal.query.walk_select_relateds",
    "سيل_يكسيبتيونس_ونسيليد_اتريبوت_اكسيس": "seal.exceptions.UnsealedAttributeAccess",
}

DJANGO_SEAL_CONSTS = {
}

IMPORT_MODULES = ['seal', 'seal.apps', 'seal.exceptions', 'seal.query']
IMPORT_CHECK = r"(?<![\w.])(?:seal)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_SEAL_HELP = [
    "# django_seal - مكتبة seal للغة APL",
]

_DJANGO_SEAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_seal_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_SEAL_CONSTS:
        return DJANGO_SEAL_CONSTS[word]
    if word in DJANGO_SEAL_FUNCS:
        return DJANGO_SEAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_SEAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_SEAL_TOKEN.sub(_django_seal_replace, text)
