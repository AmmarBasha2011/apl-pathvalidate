"""مولّد تلقائياً — مكتبة pathvalidate لـ APL.

مكتبة pathvalidate للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pathvalidate، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PATHVALIDATE_FUNCS = {
    "باثفاليدات_ارجبارس_سانيتيز_فيليباث_ارج": "pathvalidate.argparse.sanitize_filepath_arg",
    "باثفاليدات_ارجبارس_سانيتيز_فيلينام_ارج": "pathvalidate.argparse.sanitize_filename_arg",
    "باثفاليدات_ارجبارس_فاليدات_فيليباث_ارج": "pathvalidate.argparse.validate_filepath_arg",
    "باثفاليدات_ارجبارس_فاليدات_فيلينام_ارج": "pathvalidate.argparse.validate_filename_arg",
    "باثفاليدات_خطأ_خطأ_اتر_مفتاح": "pathvalidate.error.ErrorAttrKey",
    "باثفاليدات_خطأ_خطأ_ريسون": "pathvalidate.error.ErrorReason",
    "باثفاليدات_خطأ_ريسيرفيد_اسم_خطأ": "pathvalidate.error.ReservedNameError",
    "باثفاليدات_خطأ_فاليد_ريسيرفيد_اسم_خطأ": "pathvalidate.error.ValidReservedNameError",
    "باثفاليدات_خطأ_فاليداتيون_خطأ": "pathvalidate.error.ValidationError",
    "باثفاليدات_خطأ_فاليداتيون_خطأ_اس_سلوج": "pathvalidate.error.ValidationError.as_slog",
    "باثفاليدات_خطأ_نول_اسم_خطأ": "pathvalidate.error.NullNameError",
    "باثفاليدات_خطأ_ينفاليد_حرف_خطأ": "pathvalidate.error.InvalidCharError",
    "باثفاليدات_خطأ_ينفاليد_ريسيرفيد_اسم_خطأ": "pathvalidate.error.InvalidReservedNameError",
    "باثفاليدات_كليك_سانيتيز_فيليباث_ارج": "pathvalidate.click.sanitize_filepath_arg",
    "باثفاليدات_كليك_سانيتيز_فيلينام_ارج": "pathvalidate.click.sanitize_filename_arg",
    "باثفاليدات_كليك_فاليدات_فيليباث_ارج": "pathvalidate.click.validate_filepath_arg",
    "باثفاليدات_كليك_فاليدات_فيلينام_ارج": "pathvalidate.click.validate_filename_arg",
    "باثفاليدات_هاندلير_ريتورن_تيميستامب": "pathvalidate.handler.return_timestamp",
    "باثفاليدات_هاندلير_ريتورن_نول_نص": "pathvalidate.handler.return_null_string",
    "باثفاليدات_هاندلير_ريس_خطأ": "pathvalidate.handler.raise_error",
    "باثفاليدات_هاندلير_ريسيرفيد_اسم_هاندلير": "pathvalidate.handler.ReservedNameHandler",
    "باثفاليدات_هاندلير_ريسيرفيد_اسم_هاندلير_أضف_تريلينج_ونديرسكور": "pathvalidate.handler.ReservedNameHandler.add_trailing_underscore",
    "باثفاليدات_هاندلير_ريسيرفيد_اسم_هاندلير_أضف_ليدينج_ونديرسكور": "pathvalidate.handler.ReservedNameHandler.add_leading_underscore",
    "باثفاليدات_هاندلير_ريسيرفيد_اسم_هاندلير_اس_هل": "pathvalidate.handler.ReservedNameHandler.as_is",
    "باثفاليدات_هاندلير_نول_قيمة_هاندلير": "pathvalidate.handler.NullValueHandler",
    "باثفاليدات_هاندلير_نول_قيمة_هاندلير_ريتورن_تيميستامب": "pathvalidate.handler.NullValueHandler.return_timestamp",
    "باثفاليدات_هاندلير_نول_قيمة_هاندلير_ريتورن_نول_نص": "pathvalidate.handler.NullValueHandler.return_null_string",
}

PATHVALIDATE_CONSTS = {
    "باثفاليدات_خطأ_خطأ_اتر_مفتاح_BYTE_COUNT": "pathvalidate.error.ErrorAttrKey.BYTE_COUNT",
    "باثفاليدات_خطأ_خطأ_اتر_مفتاح_FS_ينكودينج": "pathvalidate.error.ErrorAttrKey.FS_ENCODING",
    "باثفاليدات_خطأ_خطأ_اتر_مفتاح_VALUE": "pathvalidate.error.ErrorAttrKey.VALUE",
    "باثفاليدات_خطأ_خطأ_اتر_مفتاح_بلاتفورم": "pathvalidate.error.ErrorAttrKey.PLATFORM",
    "باثفاليدات_خطأ_خطأ_اتر_مفتاح_ديسكريبتيون": "pathvalidate.error.ErrorAttrKey.DESCRIPTION",
    "باثفاليدات_خطأ_خطأ_اتر_مفتاح_ريسون": "pathvalidate.error.ErrorAttrKey.REASON",
    "باثفاليدات_خطأ_خطأ_اتر_مفتاح_ريسيرفيد_NAME": "pathvalidate.error.ErrorAttrKey.RESERVED_NAME",
    "باثفاليدات_خطأ_خطأ_اتر_مفتاح_ريوسابل_NAME": "pathvalidate.error.ErrorAttrKey.REUSABLE_NAME",
}

IMPORT_MODULES = ['pathvalidate', 'pathvalidate.argparse', 'pathvalidate.click', 'pathvalidate.error', 'pathvalidate.handler']
IMPORT_CHECK = r"(?<![\w.])(?:pathvalidate)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PATHVALIDATE_HELP = [
    "# pathvalidate - مكتبة pathvalidate للغة APL",
]

_PATHVALIDATE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pathvalidate_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PATHVALIDATE_CONSTS:
        return PATHVALIDATE_CONSTS[word]
    if word in PATHVALIDATE_FUNCS:
        return PATHVALIDATE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PATHVALIDATE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PATHVALIDATE_TOKEN.sub(_pathvalidate_replace, text)
