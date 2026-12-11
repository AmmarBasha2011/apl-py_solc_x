"""مولّد تلقائياً — مكتبة py_solc_x لـ APL.

مكتبة solcx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية solcx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY_SOLC_X_FUNCS = {
    "سولكس_غلاف_جلب_سولك_فيرسيون": "solcx.wrapper.get_solc_version",
    "سولكس_غلاف_جلب_فيرسيون_نص_فروم_سولك_بيناري": "solcx.wrapper.get_version_str_from_solc_binary",
    "سولكس_غلاف_سولك_غلاف": "solcx.wrapper.solc_wrapper",
    "سولكس_مين_جلب_سولك_فيرسيون": "solcx.main.get_solc_version",
    "سولكس_مين_كومبيل_ساورك": "solcx.main.compile_source",
    "سولكس_مين_كومبيل_ستاندارد": "solcx.main.compile_standard",
    "سولكس_مين_كومبيل_فيليس": "solcx.main.compile_files",
    "سولكس_مين_لينك_كود": "solcx.main.link_code",
    "سولكس_وتيلس_قفل_جلب_بروسيس_قفل": "solcx.utils.lock.get_process_lock",
    "سولكس_وتيلس_قفل_نوافذ_قفل": "solcx.utils.lock.WindowsLock",
    "سولكس_وتيلس_قفل_نوافذ_قفل_اكوير": "solcx.utils.lock.WindowsLock.acquire",
    "سولكس_وتيلس_قفل_نوافذ_قفل_ريليس": "solcx.utils.lock.WindowsLock.release",
    "سولكس_وتيلس_قفل_ونيكس_قفل": "solcx.utils.lock.UnixLock",
    "سولكس_وتيلس_قفل_ونيكس_قفل_اكوير": "solcx.utils.lock.UnixLock.acquire",
    "سولكس_وتيلس_قفل_ونيكس_قفل_ريليس": "solcx.utils.lock.UnixLock.release",
    "سولكس_يكسيبتيونس_دونلود_خطأ": "solcx.exceptions.DownloadError",
    "سولكس_يكسيبتيونس_سولك_خطأ": "solcx.exceptions.SolcError",
    "سولكس_يكسيبتيونس_سولك_نوت_ينستاليد": "solcx.exceptions.SolcNotInstalled",
    "سولكس_يكسيبتيونس_سولك_ينستالاتيون_خطأ": "solcx.exceptions.SolcInstallationError",
    "سولكس_يكسيبتيونس_كونتراكتس_نوت_فاوند": "solcx.exceptions.ContractsNotFound",
    "سولكس_يكسيبتيونس_ونسوبورتيد_فيرسيون_خطأ": "solcx.exceptions.UnsupportedVersionError",
    "سولكس_يكسيبتيونس_ونكنون_خيار": "solcx.exceptions.UnknownOption",
    "سولكس_يكسيبتيونس_ونكنون_قيمة": "solcx.exceptions.UnknownValue",
    "سولكس_يكسيبتيونس_ونيكسبيكتيد_فيرسيون_خطأ": "solcx.exceptions.UnexpectedVersionError",
    "سولكس_يكسيبتيونس_ونيكسبيكتيد_فيرسيون_وارنينج": "solcx.exceptions.UnexpectedVersionWarning",
    "سولكس_ينستال_جلب_افتراضي_سولك_بيناري": "solcx.install.get_default_solc_binary",
    "سولكس_ينستال_جلب_سولكس_ينستال_فولدير": "solcx.install.get_solcx_install_folder",
    "سولكس_ينستال_جلب_كومبيلابل_سولك_فيرسيونس": "solcx.install.get_compilable_solc_versions",
    "سولكس_ينستال_جلب_يكسيكوتابل": "solcx.install.get_executable",
    "سولكس_ينستال_جلب_ينستالابل_سولك_فيرسيونس": "solcx.install.get_installable_solc_versions",
    "سولكس_ينستال_جلب_ينستاليد_سولك_فيرسيونس": "solcx.install.get_installed_solc_versions",
    "سولكس_ينستال_سيليكت_براجما_فيرسيون": "solcx.install.select_pragma_version",
    "سولكس_ينستال_ضبط_سولك_فيرسيون": "solcx.install.set_solc_version",
    "سولكس_ينستال_ضبط_سولك_فيرسيون_براجما": "solcx.install.set_solc_version_pragma",
    "سولكس_ينستال_كومبيل_سولك": "solcx.install.compile_solc",
    "سولكس_ينستال_يمبورت_ينستاليد_سولك": "solcx.install.import_installed_solc",
    "سولكس_ينستال_ينستال_سولك": "solcx.install.install_solc",
    "سولكس_ينستال_ينستال_سولك_براجما": "solcx.install.install_solc_pragma",
}

PY_SOLC_X_CONSTS = {
    "سولكس_غلاف_فيرسيون_REGEX": "solcx.wrapper.VERSION_REGEX",
    "سولكس_وتيلس_قفل_NON_بلوكينج": "solcx.utils.lock.NON_BLOCKING",
    "سولكس_وتيلس_قفل_بلوكينج": "solcx.utils.lock.BLOCKING",
    "سولكس_ينستال_SOLCX_بيناري_PATH_فاريابل": "solcx.install.SOLCX_BINARY_PATH_VARIABLE",
    "سولكس_ينستال_بيناري_دونلود_BASE": "solcx.install.BINARY_DOWNLOAD_BASE",
    "سولكس_ينستال_جيثوب_ريليسيس": "solcx.install.GITHUB_RELEASES",
    "سولكس_ينستال_دونلود_CHUNK_SIZE": "solcx.install.DOWNLOAD_CHUNK_SIZE",
    "سولكس_ينستال_ساورك_دونلود_BASE": "solcx.install.SOURCE_DOWNLOAD_BASE",
}

IMPORT_MODULES = ['solcx', 'solcx.exceptions', 'solcx.install', 'solcx.main', 'solcx.utils.lock', 'solcx.wrapper']
IMPORT_CHECK = r"(?<![\w.])(?:solcx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY_SOLC_X_HELP = [
    "# py_solc_x - مكتبة solcx للغة APL",
]

_PY_SOLC_X_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py_solc_x_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY_SOLC_X_CONSTS:
        return PY_SOLC_X_CONSTS[word]
    if word in PY_SOLC_X_FUNCS:
        return PY_SOLC_X_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY_SOLC_X_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY_SOLC_X_TOKEN.sub(_py_solc_x_replace, text)
