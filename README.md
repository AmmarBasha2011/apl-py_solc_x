Last updated: 2026-12-11

# مكتبة py_solc_x للغة APL

مكتبة solcx للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `solcx`.

## التثبيت

```
عمار مكتبة تحميل py_solc_x
```

أو من داخل مشروعك:

```apl
استورد solcx
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `solcx`، فلازم تكون متسطبة:

```
pip install py-solc-x
```

## الكلمات اللي بتضيفها

**46 عنصراً عربياً** (الدوال: 38، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سولكس_غلاف_جلب_سولك_فيرسيون` | `solcx.wrapper.get_solc_version` | دالة |
| `سولكس_غلاف_جلب_فيرسيون_نص_فروم_سولك_بيناري` | `solcx.wrapper.get_version_str_from_solc_binary` | دالة |
| `سولكس_غلاف_سولك_غلاف` | `solcx.wrapper.solc_wrapper` | دالة |
| `سولكس_مين_جلب_سولك_فيرسيون` | `solcx.main.get_solc_version` | دالة |
| `سولكس_مين_كومبيل_ساورك` | `solcx.main.compile_source` | دالة |
| `سولكس_مين_كومبيل_ستاندارد` | `solcx.main.compile_standard` | دالة |
| `سولكس_مين_كومبيل_فيليس` | `solcx.main.compile_files` | دالة |
| `سولكس_مين_لينك_كود` | `solcx.main.link_code` | دالة |
| `سولكس_وتيلس_قفل_جلب_بروسيس_قفل` | `solcx.utils.lock.get_process_lock` | دالة |
| `سولكس_وتيلس_قفل_نوافذ_قفل` | `solcx.utils.lock.WindowsLock` | دالة |
| `سولكس_وتيلس_قفل_نوافذ_قفل_اكوير` | `solcx.utils.lock.WindowsLock.acquire` | دالة |
| `سولكس_وتيلس_قفل_نوافذ_قفل_ريليس` | `solcx.utils.lock.WindowsLock.release` | دالة |
| `سولكس_وتيلس_قفل_ونيكس_قفل` | `solcx.utils.lock.UnixLock` | دالة |
| `سولكس_وتيلس_قفل_ونيكس_قفل_اكوير` | `solcx.utils.lock.UnixLock.acquire` | دالة |
| `سولكس_وتيلس_قفل_ونيكس_قفل_ريليس` | `solcx.utils.lock.UnixLock.release` | دالة |
| `سولكس_يكسيبتيونس_دونلود_خطأ` | `solcx.exceptions.DownloadError` | دالة |
| `سولكس_يكسيبتيونس_سولك_خطأ` | `solcx.exceptions.SolcError` | دالة |
| `سولكس_يكسيبتيونس_سولك_نوت_ينستاليد` | `solcx.exceptions.SolcNotInstalled` | دالة |
| `سولكس_يكسيبتيونس_سولك_ينستالاتيون_خطأ` | `solcx.exceptions.SolcInstallationError` | دالة |
| `سولكس_يكسيبتيونس_كونتراكتس_نوت_فاوند` | `solcx.exceptions.ContractsNotFound` | دالة |
| `سولكس_يكسيبتيونس_ونسوبورتيد_فيرسيون_خطأ` | `solcx.exceptions.UnsupportedVersionError` | دالة |
| `سولكس_يكسيبتيونس_ونكنون_خيار` | `solcx.exceptions.UnknownOption` | دالة |
| `سولكس_يكسيبتيونس_ونكنون_قيمة` | `solcx.exceptions.UnknownValue` | دالة |
| `سولكس_يكسيبتيونس_ونيكسبيكتيد_فيرسيون_خطأ` | `solcx.exceptions.UnexpectedVersionError` | دالة |
| `سولكس_يكسيبتيونس_ونيكسبيكتيد_فيرسيون_وارنينج` | `solcx.exceptions.UnexpectedVersionWarning` | دالة |
| `سولكس_ينستال_جلب_افتراضي_سولك_بيناري` | `solcx.install.get_default_solc_binary` | دالة |
| `سولكس_ينستال_جلب_سولكس_ينستال_فولدير` | `solcx.install.get_solcx_install_folder` | دالة |
| `سولكس_ينستال_جلب_كومبيلابل_سولك_فيرسيونس` | `solcx.install.get_compilable_solc_versions` | دالة |
| `سولكس_ينستال_جلب_يكسيكوتابل` | `solcx.install.get_executable` | دالة |
| `سولكس_ينستال_جلب_ينستالابل_سولك_فيرسيونس` | `solcx.install.get_installable_solc_versions` | دالة |
| `سولكس_ينستال_جلب_ينستاليد_سولك_فيرسيونس` | `solcx.install.get_installed_solc_versions` | دالة |
| `سولكس_ينستال_سيليكت_براجما_فيرسيون` | `solcx.install.select_pragma_version` | دالة |
| `سولكس_ينستال_ضبط_سولك_فيرسيون` | `solcx.install.set_solc_version` | دالة |
| `سولكس_ينستال_ضبط_سولك_فيرسيون_براجما` | `solcx.install.set_solc_version_pragma` | دالة |
| `سولكس_ينستال_كومبيل_سولك` | `solcx.install.compile_solc` | دالة |
| `سولكس_ينستال_يمبورت_ينستاليد_سولك` | `solcx.install.import_installed_solc` | دالة |
| `سولكس_ينستال_ينستال_سولك` | `solcx.install.install_solc` | دالة |
| `سولكس_ينستال_ينستال_سولك_براجما` | `solcx.install.install_solc_pragma` | دالة |
| `سولكس_غلاف_فيرسيون_REGEX` | `solcx.wrapper.VERSION_REGEX` | ثابت |
| `سولكس_وتيلس_قفل_NON_بلوكينج` | `solcx.utils.lock.NON_BLOCKING` | ثابت |
| `سولكس_وتيلس_قفل_بلوكينج` | `solcx.utils.lock.BLOCKING` | ثابت |
| `سولكس_ينستال_SOLCX_بيناري_PATH_فاريابل` | `solcx.install.SOLCX_BINARY_PATH_VARIABLE` | ثابت |
| `سولكس_ينستال_بيناري_دونلود_BASE` | `solcx.install.BINARY_DOWNLOAD_BASE` | ثابت |
| `سولكس_ينستال_جيثوب_ريليسيس` | `solcx.install.GITHUB_RELEASES` | ثابت |
| `سولكس_ينستال_دونلود_CHUNK_SIZE` | `solcx.install.DOWNLOAD_CHUNK_SIZE` | ثابت |
| `سولكس_ينستال_ساورك_دونلود_BASE` | `solcx.install.SOURCE_DOWNLOAD_BASE` | ثابت |
