"""مولّد تلقائياً — مكتبة json_source_map لـ APL.

مكتبة json_source_map للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية json_source_map، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSON_SOURCE_MAP_FUNCS = {
    "جسون_ساورك_طبّق_أنواع_T_لوكاتيون_قاموس": "json_source_map.types.TLocationDict",
    "جسون_ساورك_طبّق_أنواع_T_ينتري_قاموس": "json_source_map.types.TEntryDict",
    "جسون_ساورك_طبّق_أنواع_T_ينتري_قاموس_أساس": "json_source_map.types.TEntryDictBase",
    "جسون_ساورك_طبّق_أنواع_لوكاتيون": "json_source_map.types.Location",
    "جسون_ساورك_طبّق_أنواع_لوكاتيون_إلى_قاموس": "json_source_map.types.Location.to_dict",
    "جسون_ساورك_طبّق_أنواع_ينتري": "json_source_map.types.Entry",
    "جسون_ساورك_طبّق_أنواع_ينتري_إلى_قاموس": "json_source_map.types.Entry.to_dict",
    "جسون_ساورك_طبّق_ادفانك_إلى_التالي_نون_وهيتيسباك": "json_source_map.advance.to_next_non_whitespace",
    "جسون_ساورك_طبّق_تشيك_نوت_نهاية": "json_source_map.check.not_end",
    "جسون_ساورك_طبّق_كالكولات": "json_source_map.calculate",
    "جسون_ساورك_طبّق_هاندل_اري": "json_source_map.handle.array",
    "جسون_ساورك_طبّق_هاندل_بريميتيف": "json_source_map.handle.primitive",
    "جسون_ساورك_طبّق_هاندل_قيمة": "json_source_map.handle.value",
    "جسون_ساورك_طبّق_هاندل_وبجيكت": "json_source_map.handle.object_",
    "جسون_ساورك_طبّق_يرورس_أساس_خطأ": "json_source_map.errors.BaseError",
    "جسون_ساورك_طبّق_يرورس_ينفاليد_جسون_خطأ": "json_source_map.errors.InvalidJsonError",
    "جسون_ساورك_طبّق_يرورس_ينفاليد_ينبوت_خطأ": "json_source_map.errors.InvalidInputError",
}

JSON_SOURCE_MAP_CONSTS = {
    "جسون_ساورك_طبّق_كونستانتس_BEGIN_ARRAY": "json_source_map.constants.BEGIN_ARRAY",
    "جسون_ساورك_طبّق_كونستانتس_BEGIN_وبجيكت": "json_source_map.constants.BEGIN_OBJECT",
    "جسون_ساورك_طبّق_كونستانتس_END_ARRAY": "json_source_map.constants.END_ARRAY",
    "جسون_ساورك_طبّق_كونستانتس_END_وبجيكت": "json_source_map.constants.END_OBJECT",
    "جسون_ساورك_طبّق_كونستانتس_NAME_سيباراتور": "json_source_map.constants.NAME_SEPARATOR",
    "جسون_ساورك_طبّق_كونستانتس_SPACE": "json_source_map.constants.SPACE",
    "جسون_ساورك_طبّق_كونستانتس_TAB": "json_source_map.constants.TAB",
    "جسون_ساورك_طبّق_كونستانتس_VALUE_سيباراتور": "json_source_map.constants.VALUE_SEPARATOR",
    "جسون_ساورك_طبّق_كونستانتس_ريتورن": "json_source_map.constants.RETURN",
    "جسون_ساورك_طبّق_كونستانتس_كارياج_ريتورن": "json_source_map.constants.CARRIAGE_RETURN",
    "جسون_ساورك_طبّق_كونستانتس_كوتاتيون_MARK": "json_source_map.constants.QUOTATION_MARK",
    "جسون_ساورك_طبّق_كونستانتس_يسكاب": "json_source_map.constants.ESCAPE",
}

IMPORT_MODULES = ['json_source_map', 'json_source_map.advance', 'json_source_map.check', 'json_source_map.constants', 'json_source_map.errors', 'json_source_map.handle', 'json_source_map.types']
IMPORT_CHECK = r"(?<![\w.])(?:json_source_map)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSON_SOURCE_MAP_HELP = [
    "# json_source_map - مكتبة json_source_map للغة APL",
]

_JSON_SOURCE_MAP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _json_source_map_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSON_SOURCE_MAP_CONSTS:
        return JSON_SOURCE_MAP_CONSTS[word]
    if word in JSON_SOURCE_MAP_FUNCS:
        return JSON_SOURCE_MAP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSON_SOURCE_MAP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSON_SOURCE_MAP_TOKEN.sub(_json_source_map_replace, text)
