"""مولّد تلقائياً — مكتبة bech32 لـ APL.

مكتبة bech32 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bech32، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BECH32_FUNCS = {
    "بيتش_32_بيتش_32_إنشاء_تشيكسوم": "bech32.bech32_create_checksum",
    "بيتش_32_بيتش_32_بوليمود": "bech32.bech32_polymod",
    "بيتش_32_بيتش_32_ديكود": "bech32.bech32_decode",
    "بيتش_32_بيتش_32_فيريفي_تشيكسوم": "bech32.bech32_verify_checksum",
    "بيتش_32_بيتش_32_هرب_يكسباند": "bech32.bech32_hrp_expand",
    "بيتش_32_بيتش_32_ينكود": "bech32.bech32_encode",
    "بيتش_32_ديكود": "bech32.decode",
    "بيتش_32_كونفيرتبيتس": "bech32.convertbits",
    "بيتش_32_ينكود": "bech32.encode",
}

BECH32_CONSTS = {
    "بيتش_32_تشارسيت": "bech32.CHARSET",
}

IMPORT_MODULES = ['bech32']
IMPORT_CHECK = r"(?<![\w.])(?:bech32)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BECH32_HELP = [
    "# bech32 - مكتبة bech32 للغة APL",
]

_BECH32_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bech32_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BECH32_CONSTS:
        return BECH32_CONSTS[word]
    if word in BECH32_FUNCS:
        return BECH32_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BECH32_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BECH32_TOKEN.sub(_bech32_replace, text)
