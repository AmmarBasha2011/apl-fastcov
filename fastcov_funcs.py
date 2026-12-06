"""مولّد تلقائياً — مكتبة fastcov لـ APL.

مكتبة fastcov للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastcov، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTCOV_FUNCS = {
    "فاستكوف_أضف_ديكتس": "fastcov.addDicts",
    "فاستكوف_أضف_ليستس": "fastcov.addLists",
    "فاستكوف_احذف_فيليس": "fastcov.removeFiles",
    "فاستكوف_بارس_ارجس": "fastcov.parseArgs",
    "فاستكوف_بارس_اند_كومبين": "fastcov.parseAndCombine",
    "فاستكوف_بارس_فيرسيون_فروم_سطر": "fastcov.parseVersionFromLine",
    "فاستكوف_بارس_معلومات": "fastcov.parseInfo",
    "فاستكوف_بروسيس_بريفيكس": "fastcov.processPrefix",
    "فاستكوف_بروسيس_جكداس": "fastcov.processGcdas",
    "فاستكوف_بروسيس_جكوف": "fastcov.processGcov",
    "فاستكوف_بروسيس_جكوفس": "fastcov.processGcovs",
    "فاستكوف_بروسيس_يكسكلوسيون_ماركيرس": "fastcov.processExclusionMarkers",
    "فاستكوف_تري_بارس_رقم": "fastcov.tryParseNumber",
    "فاستكوف_تشونكس": "fastcov.chunks",
    "فاستكوف_تشيك_بيثون_فيرسيون": "fastcov.checkPythonVersion",
    "فاستكوف_تشيك_جكوف_فيرسيون": "fastcov.checkGcovVersion",
    "فاستكوف_تيست_كوفيراج": "fastcov.TestCoverage",
    "فاستكوف_جد_كوفيراج_فيليس": "fastcov.findCoverageFiles",
    "فاستكوف_جكوف_برانتش": "fastcov.GcovBranch",
    "فاستكوف_جكوف_جسون_اوتبوت": "fastcov.GcovJsonOutput",
    "فاستكوف_جكوف_سطر": "fastcov.GcovLine",
    "فاستكوف_جكوف_صفّي_خيارات": "fastcov.GcovFilterOptions",
    "فاستكوف_جكوف_فونكتيون": "fastcov.GcovFunction",
    "فاستكوف_جكوف_ملف": "fastcov.GcovFile",
    "فاستكوف_جكوف_وركير": "fastcov.gcovWorker",
    "فاستكوف_جلب_جكوف_صفّي_خيارات": "fastcov.getGcovFilterOptions",
    "فاستكوف_جلب_جكوف_فيرسيون": "fastcov.getGcovVersion",
    "فاستكوف_جلب_جكوف_كوفيراج": "fastcov.getGcovCoverage",
    "فاستكوف_جلب_ساورك_أسطر": "fastcov.getSourceLines",
    "فاستكوف_جلب_فيلتيريد_كوفيراج_فيليس": "fastcov.getFilteredCoverageFiles",
    "فاستكوف_جلب_كومبين_كوفيراج": "fastcov.getCombineCoverage",
    "فاستكوف_جلوب_كوفيراج_فيليس": "fastcov.globCoverageFiles",
    "فاستكوف_ديستيل_ساورك": "fastcov.distillSource",
    "فاستكوف_ديستيل_سطر": "fastcov.distillLine",
    "فاستكوف_ديستيل_فونكتيون": "fastcov.distillFunction",
    "فاستكوف_ديف_بارس_خطأ": "fastcov.DiffParseError",
    "فاستكوف_ديف_بارسير": "fastcov.DiffParser",
    "فاستكوف_ديف_بارسير_بارس_ديف_ملف": "fastcov.DiffParser.parseDiffFile",
    "فاستكوف_ديف_بارسير_صفّي_حسب_ديف": "fastcov.DiffParser.filterByDiff",
    "فاستكوف_ستوبواتش": "fastcov.stopwatch",
    "فاستكوف_سيتوب_تسجيل": "fastcov.setupLogging",
    "فاستكوف_شاولد_صفّي_ساورك": "fastcov.shouldFilterSource",
    "فاستكوف_صف_إلى_دوتيد": "fastcov.tupleToDotted",
    "فاستكوف_صفّي_فاستكوف": "fastcov.filterFastcov",
    "فاستكوف_صفّي_يكسيبتيونال_برانتشيس": "fastcov.filterExceptionalBranches",
    "فاستكوف_ضبط_يكسيت_كود": "fastcov.setExitCode",
    "فاستكوف_ضبط_يكسيت_كود_راو": "fastcov.setExitCodeRaw",
    "فاستكوف_فاستكوف_ريبورت": "fastcov.FastcovReport",
    "فاستكوف_فاستكوف_فورماتير": "fastcov.FastcovFormatter",
    "فاستكوف_فاستكوف_فورماتير_فورمات": "fastcov.FastcovFormatter.format",
    "فاستكوف_فاليدات_ساورسيس": "fastcov.validateSources",
    "فاستكوف_فرّغ_إلى_جسون": "fastcov.dumpToJson",
    "فاستكوف_فرّغ_إلى_لكوف_معلومات": "fastcov.dumpToLcovInfo",
    "فاستكوف_فرّغ_برانتش_كوفيراج_إلى_لكوف_معلومات": "fastcov.dumpBranchCoverageToLcovInfo",
    "فاستكوف_فرّغ_ستاتيستيك": "fastcov.dumpStatistic",
    "فاستكوف_فرّغ_ملف": "fastcov.dumpFile",
    "فاستكوف_فورمات_كوفيريد_عناصر": "fastcov.formatCoveredItems",
    "فاستكوف_فونكتيون_بيانات": "fastcov.FunctionData",
    "فاستكوف_كومبين_ريبورتس": "fastcov.combineReports",
    "فاستكوف_كونفيرت_مفاتيح_إلى_صحيح": "fastcov.convertKeysToInt",
    "فاستكوف_ماتشينج_برانتش_ضبط": "fastcov.matchingBranchSet",
    "فاستكوف_مين": "fastcov.main",
    "فاستكوف_يحتوي_ماركير": "fastcov.containsMarker",
    "فاستكوف_يكسكل_بروسيس_ساورك": "fastcov.exclProcessSource",
    "فاستكوف_يكسكل_ماركير_وركير": "fastcov.exclMarkerWorker",
    "فاستكوف_يمبتي_برانتش_ضبط": "fastcov.emptyBranchSet",
    "فاستكوف_ينكريمينت_كاونتيرس": "fastcov.incrementCounters",
}

FASTCOV_CONSTS = {
    "فاستكوف_EXIT_CODE": "fastcov.EXIT_CODE",
    "فاستكوف_GCOVS_TOTAL": "fastcov.GCOVS_TOTAL",
    "فاستكوف_GCOVS_سكيبيد": "fastcov.GCOVS_SKIPPED",
    "فاستكوف_GCOV_GCDA_EXT": "fastcov.GCOV_GCDA_EXT",
    "فاستكوف_GCOV_GCNO_EXT": "fastcov.GCOV_GCNO_EXT",
    "فاستكوف_START_TIME": "fastcov.START_TIME",
}

IMPORT_MODULES = ['fastcov']
IMPORT_CHECK = r"(?<![\w.])(?:fastcov)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTCOV_HELP = [
    "# fastcov - مكتبة fastcov للغة APL",
]

_FASTCOV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastcov_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTCOV_CONSTS:
        return FASTCOV_CONSTS[word]
    if word in FASTCOV_FUNCS:
        return FASTCOV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTCOV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTCOV_TOKEN.sub(_fastcov_replace, text)
