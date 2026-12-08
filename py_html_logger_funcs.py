"""مولّد تلقائياً — مكتبة py_html_logger لـ APL.

مكتبة loghtml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية loghtml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY_HTML_LOGGER_FUNCS = {
    "لوغتمل_أغلق": "loghtml.close",
    "لوغتمل_خطأ": "loghtml.error",
    "لوغتمل_ديبوج": "loghtml.debug",
    "لوغتمل_ريبورت_استثناء": "loghtml.report_exception",
    "لوغتمل_سجل": "loghtml.log",
    "لوغتمل_سجل_هتمل_إعداد": "loghtml.log_html_config",
    "لوغتمل_ضبط_افتراضي_تاج_كولور": "loghtml.set_default_tag_color",
    "لوغتمل_ضبط_سكرين_تراك": "loghtml.set_screen_trace",
    "لوغتمل_ضبط_هتمل_تراك": "loghtml.set_html_trace",
    "لوغتمل_كور_لوجير": "loghtml.core.Logger",
    "لوغتمل_كور_لوجير_أغلق": "loghtml.core.Logger.close",
    "لوغتمل_كور_لوجير_خطأ": "loghtml.core.Logger.error",
    "لوغتمل_كور_لوجير_ديبوج": "loghtml.core.Logger.debug",
    "لوغتمل_كور_لوجير_ريبورت_استثناء": "loghtml.core.Logger.report_exception",
    "لوغتمل_كور_لوجير_سجل": "loghtml.core.Logger.log",
    "لوغتمل_كور_لوجير_ضبط_افتراضي_تاج_كولور": "loghtml.core.Logger.set_default_tag_color",
    "لوغتمل_كور_لوجير_ضبط_سكرين_تراك": "loghtml.core.Logger.set_screen_trace",
    "لوغتمل_كور_لوجير_ضبط_هتمل_تراك": "loghtml.core.Logger.set_html_trace",
    "لوغتمل_كور_لوجير_معلومات": "loghtml.core.Logger.info",
    "لوغتمل_كور_لوجير_وارنينج": "loghtml.core.Logger.warning",
    "لوغتمل_معلومات": "loghtml.info",
    "لوغتمل_وارنينج": "loghtml.warning",
    "لوغتمل_وريتير_جلب_لوكال_تيميستامب": "loghtml.writer.get_local_timestamp",
    "لوغتمل_وريتير_سجل_وريتير": "loghtml.writer.LogWriter",
    "لوغتمل_وريتير_سجل_وريتير_أغلق": "loghtml.writer.LogWriter.close",
    "لوغتمل_وريتير_سجل_وريتير_اكتب_ديريكت": "loghtml.writer.LogWriter.write_direct",
}

PY_HTML_LOGGER_CONSTS = {
}

IMPORT_MODULES = ['loghtml', 'loghtml.core', 'loghtml.writer']
IMPORT_CHECK = r"(?<![\w.])(?:loghtml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY_HTML_LOGGER_HELP = [
    "# py_html_logger - مكتبة loghtml للغة APL",
]

_PY_HTML_LOGGER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py_html_logger_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY_HTML_LOGGER_CONSTS:
        return PY_HTML_LOGGER_CONSTS[word]
    if word in PY_HTML_LOGGER_FUNCS:
        return PY_HTML_LOGGER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY_HTML_LOGGER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY_HTML_LOGGER_TOKEN.sub(_py_html_logger_replace, text)
