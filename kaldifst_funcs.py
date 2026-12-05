"""مولّد تلقائياً — مكتبة kaldifst لـ APL.

مكتبة kaldifst للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kaldifst، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KALDIFST_FUNCS = {
    "كالديفست_تابل_أنواع_سيكوينتيال_فيكتور_فست_ريدير": "kaldifst.table_types.SequentialVectorFstReader",
    "كالديفست_تابل_أنواع_سيكوينتيال_فيكتور_فست_ريدير_افتح": "kaldifst.table_types.SequentialVectorFstReader.open",
    "كالديفست_تابل_أنواع_عشوائي_اكسيس_فيكتور_فست_ريدير": "kaldifst.table_types.RandomAccessVectorFstReader",
    "كالديفست_تابل_أنواع_عشوائي_اكسيس_فيكتور_فست_ريدير_افتح": "kaldifst.table_types.RandomAccessVectorFstReader.open",
    "كالديفست_تابل_أنواع_فيكتور_فست_وريتير": "kaldifst.table_types.VectorFstWriter",
    "كالديفست_تابل_أنواع_فيكتور_فست_وريتير_افتح": "kaldifst.table_types.VectorFstWriter.open",
    "كالديفست_مكرر_ارك_مكرر": "kaldifst.iterator.ArcIterator",
    "كالديفست_مكرر_ارك_مكرر_ابحث": "kaldifst.iterator.ArcIterator.seek",
    "كالديفست_مكرر_ارك_مكرر_التالي": "kaldifst.iterator.ArcIterator.next",
    "كالديفست_مكرر_ارك_مكرر_ريسيت": "kaldifst.iterator.ArcIterator.reset",
    "كالديفست_مكرر_حالة_مكرر": "kaldifst.iterator.StateIterator",
    "كالديفست_مكرر_حالة_مكرر_التالي": "kaldifst.iterator.StateIterator.next",
    "كالديفست_مكرر_حالة_مكرر_ريسيت": "kaldifst.iterator.StateIterator.reset",
}

KALDIFST_CONSTS = {
}

IMPORT_MODULES = ['kaldifst', 'kaldifst.iterator', 'kaldifst.lattice_to_nbest', 'kaldifst.table_types']
IMPORT_CHECK = r"(?<![\w.])(?:kaldifst)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KALDIFST_HELP = [
    "# kaldifst - مكتبة kaldifst للغة APL",
]

_KALDIFST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kaldifst_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KALDIFST_CONSTS:
        return KALDIFST_CONSTS[word]
    if word in KALDIFST_FUNCS:
        return KALDIFST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KALDIFST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KALDIFST_TOKEN.sub(_kaldifst_replace, text)
