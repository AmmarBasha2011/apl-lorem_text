"""مولّد تلقائياً — مكتبة lorem_text لـ APL.

مكتبة lorem_text للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lorem_text، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LOREM_TEXT_FUNCS = {
    "لوريم_نص_كلي_لوريم_كلي": "lorem_text.cli.lorem_cli",
    "لوريم_نص_لوريم_باراجراف": "lorem_text.lorem.paragraph",
    "لوريم_نص_لوريم_باراجرافس": "lorem_text.lorem.paragraphs",
    "لوريم_نص_لوريم_سينتينك": "lorem_text.lorem.sentence",
    "لوريم_نص_لوريم_كلمات": "lorem_text.lorem.words",
}

LOREM_TEXT_CONSTS = {
    "لوريم_نص_لوريم_كومون_P": "lorem_text.lorem.COMMON_P",
}

IMPORT_MODULES = ['lorem_text', 'lorem_text.cli', 'lorem_text.lorem']
IMPORT_CHECK = r"(?<![\w.])(?:lorem_text)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LOREM_TEXT_HELP = [
    "# lorem_text - مكتبة lorem_text للغة APL",
]

_LOREM_TEXT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lorem_text_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LOREM_TEXT_CONSTS:
        return LOREM_TEXT_CONSTS[word]
    if word in LOREM_TEXT_FUNCS:
        return LOREM_TEXT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LOREM_TEXT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LOREM_TEXT_TOKEN.sub(_lorem_text_replace, text)
