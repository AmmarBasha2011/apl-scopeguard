"""مولّد تلقائياً — مكتبة scopeguard لـ APL.

مكتبة scopeguard للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية scopeguard، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCOPEGUARD_FUNCS = {
    "سكوبيجوارد_ديسيسيون": "scopeguard.Decision",
    "سكوبيجوارد_سكوب_بوليسي": "scopeguard.ScopePolicy",
    "سكوبيجوارد_سكوب_بوليسي_بيرميتس": "scopeguard.ScopePolicy.permits",
    "سكوبيجوارد_سكوب_بوليسي_فروم_جسون": "scopeguard.ScopePolicy.from_json",
    "سكوبيجوارد_سكوب_بوليسي_يفالوات": "scopeguard.ScopePolicy.evaluate",
}

SCOPEGUARD_CONSTS = {
}

IMPORT_MODULES = ['scopeguard']
IMPORT_CHECK = r"(?<![\w.])(?:scopeguard)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCOPEGUARD_HELP = [
    "# scopeguard - مكتبة scopeguard للغة APL",
]

_SCOPEGUARD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _scopeguard_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCOPEGUARD_CONSTS:
        return SCOPEGUARD_CONSTS[word]
    if word in SCOPEGUARD_FUNCS:
        return SCOPEGUARD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCOPEGUARD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCOPEGUARD_TOKEN.sub(_scopeguard_replace, text)
