"""مولّد تلقائياً — مكتبة pyscan_sec لـ APL.

مكتبة pyscan للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyscan، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSCAN_SEC_FUNCS = {
    "بيسكان_كلي_برينت_فيندينج_سوماري": "pyscan.cli.print_finding_summary",
    "بيسكان_كلي_بويلد_بارسير": "pyscan.cli.build_parser",
    "بيسكان_كلي_شغّل_سكانيرس": "pyscan.cli.run_scanners",
    "بيسكان_كلي_فاليدات_ورل": "pyscan.cli.validate_url",
    "بيسكان_كلي_مين": "pyscan.cli.main",
}

PYSCAN_SEC_CONSTS = {
    "بيسكان_كلي_بانير": "pyscan.cli.BANNER",
    "بيسكان_كلي_يثيكال_ديسكليمير": "pyscan.cli.ETHICAL_DISCLAIMER",
}

IMPORT_MODULES = ['pyscan', 'pyscan.cli']
IMPORT_CHECK = r"(?<![\w.])(?:pyscan)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSCAN_SEC_HELP = [
    "# pyscan_sec - مكتبة pyscan للغة APL",
]

_PYSCAN_SEC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyscan_sec_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSCAN_SEC_CONSTS:
        return PYSCAN_SEC_CONSTS[word]
    if word in PYSCAN_SEC_FUNCS:
        return PYSCAN_SEC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSCAN_SEC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSCAN_SEC_TOKEN.sub(_pyscan_sec_replace, text)
