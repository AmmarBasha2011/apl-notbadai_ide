"""مولّد تلقائياً — مكتبة notbadai_ide لـ APL.

مكتبة notbadai_ide للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية notbadai_ide، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NOTBADAI_IDE_FUNCS = {
    "نوتبادي_يد_إعداد_إعداد": "notbadai_ide.config.Config",
    "نوتبادي_يد_إعداد_إعداد_كونفيجور": "notbadai_ide.config.Config.configure",
    "نوتبادي_يد_موديلس_ابي_مفتاح_API_مفتاح": "notbadai_ide.models.api_key.APIKey",
    "نوتبادي_يد_موديلس_تيرمينال_تيرمينال": "notbadai_ide.models.terminal.Terminal",
    "نوتبادي_يد_موديلس_تيرمينال_تيرمينال_جلب_سنابشوت": "notbadai_ide.models.terminal.Terminal.get_snapshot",
    "نوتبادي_يد_موديلس_كود_ابلي_كود_ابلي_تشانج": "notbadai_ide.models.code_apply.CodeApplyChange",
    "نوتبادي_يد_موديلس_كورسور_كورسور": "notbadai_ide.models.cursor.Cursor",
    "نوتبادي_يد_موديلس_ملف_ملف": "notbadai_ide.models.file.File",
    "نوتبادي_يد_موديلس_ملف_ملف_جلب_كونتينت": "notbadai_ide.models.file.File.get_content",
    "نوتبادي_يد_موديلس_ملف_ملف_سوفيكس": "notbadai_ide.models.file.File.suffix",
    "نوتبادي_يد_موديلس_ملف_ملف_يكسيستس": "notbadai_ide.models.file.File.exists",
    "نوتبادي_يد_موديلس_ميساج_ميساج": "notbadai_ide.models.message.Message",
    "نوتبادي_يد_موديلس_ميساج_ميساج_إلى_قاموس": "notbadai_ide.models.message.Message.to_dict",
    "نوتبادي_يد_موديلس_هيغليغت_نتيجة_هيغليغت_نتيجة": "notbadai_ide.models.highlight_result.HighlightResult",
    "نوتبادي_يد_موديلس_هيغليغت_نتيجة_هيغليغت_نتيجة_إلى_قاموس": "notbadai_ide.models.highlight_result.HighlightResult.to_dict",
}

NOTBADAI_IDE_CONSTS = {
    "نوتبادي_يد_END_THINK": "notbadai_ide.END_THINK",
    "نوتبادي_يد_END_ميتاداتا": "notbadai_ide.END_METADATA",
    "نوتبادي_يد_START_THINK": "notbadai_ide.START_THINK",
    "نوتبادي_يد_START_ميتاداتا": "notbadai_ide.START_METADATA",
}

IMPORT_MODULES = ['notbadai_ide', 'notbadai_ide.api', 'notbadai_ide.config', 'notbadai_ide.models.api_key', 'notbadai_ide.models.code_apply', 'notbadai_ide.models.cursor', 'notbadai_ide.models.file', 'notbadai_ide.models.highlight_result', 'notbadai_ide.models.message', 'notbadai_ide.models.terminal']
IMPORT_CHECK = r"(?<![\w.])(?:notbadai_ide)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NOTBADAI_IDE_HELP = [
    "# notbadai_ide - مكتبة notbadai_ide للغة APL",
]

_NOTBADAI_IDE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _notbadai_ide_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NOTBADAI_IDE_CONSTS:
        return NOTBADAI_IDE_CONSTS[word]
    if word in NOTBADAI_IDE_FUNCS:
        return NOTBADAI_IDE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NOTBADAI_IDE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NOTBADAI_IDE_TOKEN.sub(_notbadai_ide_replace, text)
