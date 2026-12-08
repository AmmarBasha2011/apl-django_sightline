"""مولّد تلقائياً — مكتبة django_sightline لـ APL.

مكتبة sightline للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sightline، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_SIGHTLINE_FUNCS = {
    "سيغتلين_ابس_سيغتلين_إعداد": "sightline.apps.SightlineConfig",
    "سيغتلين_وتيلس_تاريخ_إلى_نص": "sightline.utils.date_to_str",
    "سيغتلين_وتيلس_تيميستامب_إلى_نص": "sightline.utils.timestamp_to_str",
    "سيغتلين_وتيلس_جلب_وسير_اجينت": "sightline.utils.get_user_agent",
    "سيغتلين_وتيلس_جلب_يب_ادر": "sightline.utils.get_ip_addr",
    "سيغتلين_وتيلس_وقت_كومبراراتيون": "sightline.utils.time_compraration",
}

DJANGO_SIGHTLINE_CONSTS = {
}

IMPORT_MODULES = ['sightline', 'sightline.apps', 'sightline.utils']
IMPORT_CHECK = r"(?<![\w.])(?:sightline)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_SIGHTLINE_HELP = [
    "# django_sightline - مكتبة sightline للغة APL",
]

_DJANGO_SIGHTLINE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_sightline_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_SIGHTLINE_CONSTS:
        return DJANGO_SIGHTLINE_CONSTS[word]
    if word in DJANGO_SIGHTLINE_FUNCS:
        return DJANGO_SIGHTLINE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_SIGHTLINE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_SIGHTLINE_TOKEN.sub(_django_sightline_replace, text)
