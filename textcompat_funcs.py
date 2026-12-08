"""مولّد تلقائياً — مكتبة textcompat لـ APL.

مكتبة textcompat للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية textcompat، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TEXTCOMPAT_FUNCS = {
    "تيكستكومبات_جلب_ستداوت_ينكودينج": "textcompat.get_stdout_encoding",
    "تيكستكومبات_جلب_ستدين_ينكودينج": "textcompat.get_stdin_encoding",
    "تيكستكومبات_جلب_فيليسيستيم_ينكودينج": "textcompat.get_filesystem_encoding",
    "تيكستكومبات_ستدين_نص_إلى_نص": "textcompat.stdin_str_to_text",
    "تيكستكومبات_فيليسيستيم_نص_إلى_نص": "textcompat.filesystem_str_to_text",
    "تيكستكومبات_نص_إلى_ستداوت_نص": "textcompat.text_to_stdout_str",
    "تيكستكومبات_نص_إلى_فيليسيستيم_نص": "textcompat.text_to_filesystem_str",
    "تيكستكومبات_نص_إلى_وتف_8_نص": "textcompat.text_to_utf_8_str",
    "تيكستكومبات_نص_إلى_وري_نص": "textcompat.text_to_uri_str",
    "تيكستكومبات_وتف_8_نص_إلى_نص": "textcompat.utf_8_str_to_text",
    "تيكستكومبات_وري_نص_إلى_نص": "textcompat.uri_str_to_text",
}

TEXTCOMPAT_CONSTS = {
    "تيكستكومبات_افتراضي_STDIN_ينكودينج": "textcompat.DEFAULT_STDIN_ENCODING",
    "تيكستكومبات_افتراضي_ستداوت_ينكودينج": "textcompat.DEFAULT_STDOUT_ENCODING",
    "تيكستكومبات_افتراضي_فيليسيستيم_ينكودينج": "textcompat.DEFAULT_FILESYSTEM_ENCODING",
}

IMPORT_MODULES = ['textcompat']
IMPORT_CHECK = r"(?<![\w.])(?:textcompat)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TEXTCOMPAT_HELP = [
    "# textcompat - مكتبة textcompat للغة APL",
]

_TEXTCOMPAT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _textcompat_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TEXTCOMPAT_CONSTS:
        return TEXTCOMPAT_CONSTS[word]
    if word in TEXTCOMPAT_FUNCS:
        return TEXTCOMPAT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TEXTCOMPAT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TEXTCOMPAT_TOKEN.sub(_textcompat_replace, text)
