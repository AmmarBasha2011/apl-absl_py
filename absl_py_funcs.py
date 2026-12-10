"""مولّد تلقائياً — مكتبة absl_py لـ APL.

مكتبة absl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية absl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ABSL_PY_FUNCS = {
    "ابسل_أعلام_ارجبارس_أعلام_ارجومينت_بارسير": "absl.flags.argparse_flags.ArgumentParser",
    "ابسل_أعلام_ارجبارس_أعلام_ارجومينت_بارسير_بارس_كنون_ارجس": "absl.flags.argparse_flags.ArgumentParser.parse_known_args",
    "ابسل_اب_استثناء_هاندلير": "absl.app.ExceptionHandler",
    "ابسل_اب_استثناء_هاندلير_هاندل": "absl.app.ExceptionHandler.handle",
    "ابسل_اب_استثناء_هاندلير_وانتس": "absl.app.ExceptionHandler.wants",
    "ابسل_اب_استدعاء_بعد_ينيت": "absl.app.call_after_init",
    "ابسل_اب_بارس_أعلام_ويث_وساج": "absl.app.parse_flags_with_usage",
    "ابسل_اب_خطأ": "absl.app.Error",
    "ابسل_اب_ديفين_هيلب_أعلام": "absl.app.define_help_flags",
    "ابسل_اب_شغّل": "absl.app.run",
    "ابسل_اب_فقط_تشيك_أعلام_علم": "absl.app.OnlyCheckFlagsFlag",
    "ابسل_اب_فقط_تشيك_أعلام_علم_بارس": "absl.app.OnlyCheckFlagsFlag.parse",
    "ابسل_اب_هيلب_XML_علم": "absl.app.HelpXMLFlag",
    "ابسل_اب_هيلب_XML_علم_بارس": "absl.app.HelpXMLFlag.parse",
    "ابسل_اب_هيلب_علم": "absl.app.HelpFlag",
    "ابسل_اب_هيلب_علم_بارس": "absl.app.HelpFlag.parse",
    "ابسل_اب_هيلبشورت_علم": "absl.app.HelpshortFlag",
    "ابسل_اب_هيلبفول_علم": "absl.app.HelpfullFlag",
    "ابسل_اب_هيلبفول_علم_بارس": "absl.app.HelpfullFlag.parse",
    "ابسل_اب_وساج": "absl.app.usage",
    "ابسل_اب_وساج_خطأ": "absl.app.UsageError",
    "ابسل_اب_ينستال_استثناء_هاندلير": "absl.app.install_exception_handler",
    "ابسل_تسجيل_ABSL_لوجير": "absl.logging.ABSLLogger",
    "ابسل_تسجيل_ABSL_لوجير_جد_كالير": "absl.logging.ABSLLogger.findCaller",
    "ابسل_تسجيل_ABSL_لوجير_خطأ": "absl.logging.ABSLLogger.error",
    "ابسل_تسجيل_ABSL_لوجير_ديبوج": "absl.logging.ABSLLogger.debug",
    "ابسل_تسجيل_ABSL_لوجير_ريجيستير_فرام_إلى_سكيب": "absl.logging.ABSLLogger.register_frame_to_skip",
    "ابسل_تسجيل_ABSL_لوجير_سجل": "absl.logging.ABSLLogger.log",
    "ابسل_تسجيل_ABSL_لوجير_فاتال": "absl.logging.ABSLLogger.fatal",
    "ابسل_تسجيل_ABSL_لوجير_كريتيكال": "absl.logging.ABSLLogger.critical",
    "ابسل_تسجيل_ABSL_لوجير_معلومات": "absl.logging.ABSLLogger.info",
    "ابسل_تسجيل_ABSL_لوجير_هاندل": "absl.logging.ABSLLogger.handle",
    "ابسل_تسجيل_ABSL_لوجير_وارن": "absl.logging.ABSLLogger.warn",
    "ابسل_تسجيل_ABSL_لوجير_وارنينج": "absl.logging.ABSLLogger.warning",
    "ابسل_تسجيل_ABSL_هاندلير": "absl.logging.ABSLHandler",
    "ابسل_تسجيل_ABSL_هاندلير_أغلق": "absl.logging.ABSLHandler.close",
    "ابسل_تسجيل_ABSL_هاندلير_بدء_تسجيل_إلى_ملف": "absl.logging.ABSLHandler.start_logging_to_file",
    "ابسل_تسجيل_ABSL_هاندلير_ضبط_فورماتير": "absl.logging.ABSLHandler.setFormatter",
    "ابسل_تسجيل_ABSL_هاندلير_فعّل_بيثون_هاندلير": "absl.logging.ABSLHandler.activate_python_handler",
    "ابسل_تسجيل_ABSL_هاندلير_فلوش": "absl.logging.ABSLHandler.flush",
    "ابسل_تسجيل_ABSL_هاندلير_فورمات": "absl.logging.ABSLHandler.format",
    "ابسل_تسجيل_ABSL_هاندلير_هاندل": "absl.logging.ABSLHandler.handle",
    "ابسل_تسجيل_ABSL_هاندلير_وس_ابسل_سجل_ملف": "absl.logging.ABSLHandler.use_absl_log_file",
    "ابسل_تسجيل_ABSL_هاندلير_يميت": "absl.logging.ABSLHandler.emit",
    "ابسل_تسجيل_استثناء": "absl.logging.exception",
    "ابسل_تسجيل_بيثون_فورماتير": "absl.logging.PythonFormatter",
    "ابسل_تسجيل_بيثون_فورماتير_فورمات": "absl.logging.PythonFormatter.format",
    "ابسل_تسجيل_بيثون_هاندلير": "absl.logging.PythonHandler",
    "ابسل_تسجيل_بيثون_هاندلير_أغلق": "absl.logging.PythonHandler.close",
    "ابسل_تسجيل_بيثون_هاندلير_بدء_تسجيل_إلى_ملف": "absl.logging.PythonHandler.start_logging_to_file",
    "ابسل_تسجيل_بيثون_هاندلير_فلوش": "absl.logging.PythonHandler.flush",
    "ابسل_تسجيل_بيثون_هاندلير_وس_ابسل_سجل_ملف": "absl.logging.PythonHandler.use_absl_log_file",
    "ابسل_تسجيل_بيثون_هاندلير_يميت": "absl.logging.PythonHandler.emit",
    "ابسل_تسجيل_جد_سجل_دير": "absl.logging.find_log_dir",
    "ابسل_تسجيل_جد_سجل_دير_اند_ناميس": "absl.logging.find_log_dir_and_names",
    "ابسل_تسجيل_جلب_ابسل_سجل_بريفيكس": "absl.logging.get_absl_log_prefix",
    "ابسل_تسجيل_جلب_ابسل_لوجير": "absl.logging.get_absl_logger",
    "ابسل_تسجيل_جلب_ابسل_هاندلير": "absl.logging.get_absl_handler",
    "ابسل_تسجيل_جلب_سجل_ملف_اسم": "absl.logging.get_log_file_name",
    "ابسل_تسجيل_جلب_فيربوسيتي": "absl.logging.get_verbosity",
    "ابسل_تسجيل_خطأ": "absl.logging.error",
    "ابسل_تسجيل_ديبوج": "absl.logging.debug",
    "ابسل_تسجيل_سجل": "absl.logging.log",
    "ابسل_تسجيل_سجل_أول_ن": "absl.logging.log_first_n",
    "ابسل_تسجيل_سجل_يف": "absl.logging.log_if",
    "ابسل_تسجيل_سجل_يفيري_ن": "absl.logging.log_every_n",
    "ابسل_تسجيل_سجل_يفيري_ن_ثوانٍ": "absl.logging.log_every_n_seconds",
    "ابسل_تسجيل_سكيب_سجل_بريفيكس": "absl.logging.skip_log_prefix",
    "ابسل_تسجيل_ضبط_ستديرثريشولد": "absl.logging.set_stderrthreshold",
    "ابسل_تسجيل_ضبط_فيربوسيتي": "absl.logging.set_verbosity",
    "ابسل_تسجيل_فاتال": "absl.logging.fatal",
    "ابسل_تسجيل_فلوج": "absl.logging.vlog",
    "ابسل_تسجيل_فلوج_هل_عند": "absl.logging.vlog_is_on",
    "ابسل_تسجيل_فلوش": "absl.logging.flush",
    "ابسل_تسجيل_كونفيرتير_ابسل_إلى_ستاندارد": "absl.logging.converter.absl_to_standard",
    "ابسل_تسجيل_كونفيرتير_ابسل_إلى_كب": "absl.logging.converter.absl_to_cpp",
    "ابسل_تسجيل_كونفيرتير_جلب_ينيتيال_فور_ليفيل": "absl.logging.converter.get_initial_for_level",
    "ابسل_تسجيل_كونفيرتير_ستاندارد_إلى_ابسل": "absl.logging.converter.standard_to_absl",
    "ابسل_تسجيل_كونفيرتير_ستاندارد_إلى_كب": "absl.logging.converter.standard_to_cpp",
    "ابسل_تسجيل_كونفيرتير_نص_إلى_ستاندارد": "absl.logging.converter.string_to_standard",
    "ابسل_تسجيل_ليفيل_خطأ": "absl.logging.level_error",
    "ابسل_تسجيل_ليفيل_ديبوج": "absl.logging.level_debug",
    "ابسل_تسجيل_ليفيل_معلومات": "absl.logging.level_info",
    "ابسل_تسجيل_ليفيل_وارنينج": "absl.logging.level_warning",
    "ابسل_تسجيل_معلومات": "absl.logging.info",
    "ابسل_تسجيل_وارن": "absl.logging.warn",
    "ابسل_تسجيل_وارنينج": "absl.logging.warning",
    "ابسل_تسجيل_وس_ابسل_هاندلير": "absl.logging.use_absl_handler",
    "ابسل_تسجيل_وس_بيثون_تسجيل": "absl.logging.use_python_logging",
    "ابسل_كوماند_اسم_ضبط_كيرنيل_بروسيس_اسم": "absl.command_name.set_kernel_process_name",
    "ابسل_كوماند_اسم_ماك_بروسيس_اسم_وسيفول": "absl.command_name.make_process_name_useful",
}

ABSL_PY_CONSTS = {
    "ابسل_اب_هيلب_علم_NAME": "absl.app.HelpFlag.NAME",
    "ابسل_اب_هيلب_علم_SHORT_NAME": "absl.app.HelpFlag.SHORT_NAME",
    "ابسل_اب_هيلبشورت_علم_NAME": "absl.app.HelpshortFlag.NAME",
    "ابسل_تسجيل_ABSL_تسجيل_بريفيكس_REGEX": "absl.logging.ABSL_LOGGING_PREFIX_REGEX",
    "ابسل_تسجيل_DEBUG": "absl.logging.DEBUG",
    "ابسل_تسجيل_ERROR": "absl.logging.ERROR",
    "ابسل_تسجيل_FATAL": "absl.logging.FATAL",
    "ابسل_تسجيل_INFO": "absl.logging.INFO",
    "ابسل_تسجيل_WARN": "absl.logging.WARN",
    "ابسل_تسجيل_كونفيرتير_ABSL_DEBUG": "absl.logging.converter.ABSL_DEBUG",
    "ابسل_تسجيل_كونفيرتير_ABSL_ERROR": "absl.logging.converter.ABSL_ERROR",
    "ابسل_تسجيل_كونفيرتير_ABSL_FATAL": "absl.logging.converter.ABSL_FATAL",
    "ابسل_تسجيل_كونفيرتير_ABSL_INFO": "absl.logging.converter.ABSL_INFO",
    "ابسل_تسجيل_كونفيرتير_ABSL_WARN": "absl.logging.converter.ABSL_WARN",
    "ابسل_تسجيل_كونفيرتير_ABSL_وارنينج": "absl.logging.converter.ABSL_WARNING",
    "ابسل_تسجيل_كونفيرتير_ستاندارد_DEBUG": "absl.logging.converter.STANDARD_DEBUG",
    "ابسل_تسجيل_كونفيرتير_ستاندارد_ERROR": "absl.logging.converter.STANDARD_ERROR",
    "ابسل_تسجيل_كونفيرتير_ستاندارد_INFO": "absl.logging.converter.STANDARD_INFO",
    "ابسل_تسجيل_كونفيرتير_ستاندارد_كريتيكال": "absl.logging.converter.STANDARD_CRITICAL",
    "ابسل_تسجيل_كونفيرتير_ستاندارد_وارنينج": "absl.logging.converter.STANDARD_WARNING",
    "ابسل_تسجيل_وارنينج_2": "absl.logging.WARNING",
}

IMPORT_MODULES = ['absl', 'absl.app', 'absl.command_name', 'absl.flags.argparse_flags', 'absl.logging', 'absl.logging.converter']
IMPORT_CHECK = r"(?<![\w.])(?:absl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ABSL_PY_HELP = [
    "# absl_py - مكتبة absl للغة APL",
]

_ABSL_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _absl_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ABSL_PY_CONSTS:
        return ABSL_PY_CONSTS[word]
    if word in ABSL_PY_FUNCS:
        return ABSL_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ABSL_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ABSL_PY_TOKEN.sub(_absl_py_replace, text)
