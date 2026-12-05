"""مولّد تلقائياً — مكتبة pgsanity لـ APL.

مكتبة pgsanity للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pgsanity، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PGSANITY_FUNCS = {
    "بجسانيتي_بجسانيتي_تشيك_فيليس": "pgsanity.pgsanity.check_files",
    "بجسانيتي_بجسانيتي_تشيك_ملف": "pgsanity.pgsanity.check_file",
    "بجسانيتي_بجسانيتي_تشيك_نص": "pgsanity.pgsanity.check_string",
    "بجسانيتي_بجسانيتي_جلب_إعداد": "pgsanity.pgsanity.get_config",
    "بجسانيتي_بجسانيتي_مين": "pgsanity.pgsanity.main",
    "بجسانيتي_سقلبريب_بريبار_سقل": "pgsanity.sqlprep.prepare_sql",
    "بجسانيتي_سقلبريب_جلب_التالي_وكورينك": "pgsanity.sqlprep.get_next_occurence",
    "بجسانيتي_سقلبريب_قسّم_سقل": "pgsanity.sqlprep.split_sql",
    "بجسانيتي_يكبج_بارس_خطأ": "pgsanity.ecpg.parse_error",
    "بجسانيتي_يكبج_تشيك_سينتاكس": "pgsanity.ecpg.check_syntax",
}

PGSANITY_CONSTS = {
}

IMPORT_MODULES = ['pgsanity', 'pgsanity.ecpg', 'pgsanity.pgsanity', 'pgsanity.sqlprep']
IMPORT_CHECK = r"(?<![\w.])(?:pgsanity)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PGSANITY_HELP = [
    "# pgsanity - مكتبة pgsanity للغة APL",
]

_PGSANITY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pgsanity_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PGSANITY_CONSTS:
        return PGSANITY_CONSTS[word]
    if word in PGSANITY_FUNCS:
        return PGSANITY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PGSANITY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PGSANITY_TOKEN.sub(_pgsanity_replace, text)
