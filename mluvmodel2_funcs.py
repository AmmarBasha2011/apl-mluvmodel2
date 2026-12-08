"""مولّد تلقائياً — مكتبة mluvmodel2 لـ APL.

مكتبة mluvmodel2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mluvmodel2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MLUVMODEL2_FUNCS = {
    "ملوفموديل_2_فونكتيونس_أول": "mluvmodel2.functions.first",
    "ملوفموديل_2_فونكتيونس_تينث": "mluvmodel2.functions.tenth",
    "ملوفموديل_2_فونكتيونس_ثانية": "mluvmodel2.functions.second",
    "ملوفموديل_2_فونكتيونس_ثيرد": "mluvmodel2.functions.third",
    "ملوفموديل_2_فونكتيونس_سيفينث": "mluvmodel2.functions.seventh",
    "ملوفموديل_2_فونكتيونس_سيكسث": "mluvmodel2.functions.sixth",
    "ملوفموديل_2_فونكتيونس_فاورث": "mluvmodel2.functions.fourth",
    "ملوفموديل_2_فونكتيونس_فيفث": "mluvmodel2.functions.fifth",
    "ملوفموديل_2_فونكتيونس_نينث": "mluvmodel2.functions.ninth",
    "ملوفموديل_2_فونكتيونس_يغث": "mluvmodel2.functions.eighth",
}

MLUVMODEL2_CONSTS = {
}

IMPORT_MODULES = ['mluvmodel2', 'mluvmodel2.functions']
IMPORT_CHECK = r"(?<![\w.])(?:mluvmodel2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MLUVMODEL2_HELP = [
    "# mluvmodel2 - مكتبة mluvmodel2 للغة APL",
]

_MLUVMODEL2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mluvmodel2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MLUVMODEL2_CONSTS:
        return MLUVMODEL2_CONSTS[word]
    if word in MLUVMODEL2_FUNCS:
        return MLUVMODEL2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MLUVMODEL2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MLUVMODEL2_TOKEN.sub(_mluvmodel2_replace, text)
