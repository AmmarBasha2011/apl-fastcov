# مكتبة fastcov للغة APL

مكتبة fastcov للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fastcov`.

## التثبيت

```
عمار مكتبة تحميل fastcov
```

أو من داخل مشروعك:

```apl
استورد fastcov
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fastcov`، فلازم تكون متسطبة:

```
pip install fastcov
```

## الكلمات اللي بتضيفها

**73 عنصراً عربياً** (الدوال: 67، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فاستكوف_أضف_ديكتس` | `fastcov.addDicts` | دالة |
| `فاستكوف_أضف_ليستس` | `fastcov.addLists` | دالة |
| `فاستكوف_احذف_فيليس` | `fastcov.removeFiles` | دالة |
| `فاستكوف_بارس_ارجس` | `fastcov.parseArgs` | دالة |
| `فاستكوف_بارس_اند_كومبين` | `fastcov.parseAndCombine` | دالة |
| `فاستكوف_بارس_فيرسيون_فروم_سطر` | `fastcov.parseVersionFromLine` | دالة |
| `فاستكوف_بارس_معلومات` | `fastcov.parseInfo` | دالة |
| `فاستكوف_بروسيس_بريفيكس` | `fastcov.processPrefix` | دالة |
| `فاستكوف_بروسيس_جكداس` | `fastcov.processGcdas` | دالة |
| `فاستكوف_بروسيس_جكوف` | `fastcov.processGcov` | دالة |
| `فاستكوف_بروسيس_جكوفس` | `fastcov.processGcovs` | دالة |
| `فاستكوف_بروسيس_يكسكلوسيون_ماركيرس` | `fastcov.processExclusionMarkers` | دالة |
| `فاستكوف_تري_بارس_رقم` | `fastcov.tryParseNumber` | دالة |
| `فاستكوف_تشونكس` | `fastcov.chunks` | دالة |
| `فاستكوف_تشيك_بيثون_فيرسيون` | `fastcov.checkPythonVersion` | دالة |
| `فاستكوف_تشيك_جكوف_فيرسيون` | `fastcov.checkGcovVersion` | دالة |
| `فاستكوف_تيست_كوفيراج` | `fastcov.TestCoverage` | دالة |
| `فاستكوف_جد_كوفيراج_فيليس` | `fastcov.findCoverageFiles` | دالة |
| `فاستكوف_جكوف_برانتش` | `fastcov.GcovBranch` | دالة |
| `فاستكوف_جكوف_جسون_اوتبوت` | `fastcov.GcovJsonOutput` | دالة |
| `فاستكوف_جكوف_سطر` | `fastcov.GcovLine` | دالة |
| `فاستكوف_جكوف_صفّي_خيارات` | `fastcov.GcovFilterOptions` | دالة |
| `فاستكوف_جكوف_فونكتيون` | `fastcov.GcovFunction` | دالة |
| `فاستكوف_جكوف_ملف` | `fastcov.GcovFile` | دالة |
| `فاستكوف_جكوف_وركير` | `fastcov.gcovWorker` | دالة |
| `فاستكوف_جلب_جكوف_صفّي_خيارات` | `fastcov.getGcovFilterOptions` | دالة |
| `فاستكوف_جلب_جكوف_فيرسيون` | `fastcov.getGcovVersion` | دالة |
| `فاستكوف_جلب_جكوف_كوفيراج` | `fastcov.getGcovCoverage` | دالة |
| `فاستكوف_جلب_ساورك_أسطر` | `fastcov.getSourceLines` | دالة |
| `فاستكوف_جلب_فيلتيريد_كوفيراج_فيليس` | `fastcov.getFilteredCoverageFiles` | دالة |
| `فاستكوف_جلب_كومبين_كوفيراج` | `fastcov.getCombineCoverage` | دالة |
| `فاستكوف_جلوب_كوفيراج_فيليس` | `fastcov.globCoverageFiles` | دالة |
| `فاستكوف_ديستيل_ساورك` | `fastcov.distillSource` | دالة |
| `فاستكوف_ديستيل_سطر` | `fastcov.distillLine` | دالة |
| `فاستكوف_ديستيل_فونكتيون` | `fastcov.distillFunction` | دالة |
| `فاستكوف_ديف_بارس_خطأ` | `fastcov.DiffParseError` | دالة |
| `فاستكوف_ديف_بارسير` | `fastcov.DiffParser` | دالة |
| `فاستكوف_ديف_بارسير_بارس_ديف_ملف` | `fastcov.DiffParser.parseDiffFile` | دالة |
| `فاستكوف_ديف_بارسير_صفّي_حسب_ديف` | `fastcov.DiffParser.filterByDiff` | دالة |
| `فاستكوف_ستوبواتش` | `fastcov.stopwatch` | دالة |
| `فاستكوف_سيتوب_تسجيل` | `fastcov.setupLogging` | دالة |
| `فاستكوف_شاولد_صفّي_ساورك` | `fastcov.shouldFilterSource` | دالة |
| `فاستكوف_صف_إلى_دوتيد` | `fastcov.tupleToDotted` | دالة |
| `فاستكوف_صفّي_فاستكوف` | `fastcov.filterFastcov` | دالة |
| `فاستكوف_صفّي_يكسيبتيونال_برانتشيس` | `fastcov.filterExceptionalBranches` | دالة |
| `فاستكوف_ضبط_يكسيت_كود` | `fastcov.setExitCode` | دالة |
| `فاستكوف_ضبط_يكسيت_كود_راو` | `fastcov.setExitCodeRaw` | دالة |
| `فاستكوف_فاستكوف_ريبورت` | `fastcov.FastcovReport` | دالة |
| `فاستكوف_فاستكوف_فورماتير` | `fastcov.FastcovFormatter` | دالة |
| `فاستكوف_فاستكوف_فورماتير_فورمات` | `fastcov.FastcovFormatter.format` | دالة |
| `فاستكوف_فاليدات_ساورسيس` | `fastcov.validateSources` | دالة |
| `فاستكوف_فرّغ_إلى_جسون` | `fastcov.dumpToJson` | دالة |
| `فاستكوف_فرّغ_إلى_لكوف_معلومات` | `fastcov.dumpToLcovInfo` | دالة |
| `فاستكوف_فرّغ_برانتش_كوفيراج_إلى_لكوف_معلومات` | `fastcov.dumpBranchCoverageToLcovInfo` | دالة |
| `فاستكوف_فرّغ_ستاتيستيك` | `fastcov.dumpStatistic` | دالة |
| `فاستكوف_فرّغ_ملف` | `fastcov.dumpFile` | دالة |
| `فاستكوف_فورمات_كوفيريد_عناصر` | `fastcov.formatCoveredItems` | دالة |
| `فاستكوف_فونكتيون_بيانات` | `fastcov.FunctionData` | دالة |
| `فاستكوف_كومبين_ريبورتس` | `fastcov.combineReports` | دالة |
| `فاستكوف_كونفيرت_مفاتيح_إلى_صحيح` | `fastcov.convertKeysToInt` | دالة |
| `فاستكوف_ماتشينج_برانتش_ضبط` | `fastcov.matchingBranchSet` | دالة |
| `فاستكوف_مين` | `fastcov.main` | دالة |
| `فاستكوف_يحتوي_ماركير` | `fastcov.containsMarker` | دالة |
| `فاستكوف_يكسكل_بروسيس_ساورك` | `fastcov.exclProcessSource` | دالة |
| `فاستكوف_يكسكل_ماركير_وركير` | `fastcov.exclMarkerWorker` | دالة |
| `فاستكوف_يمبتي_برانتش_ضبط` | `fastcov.emptyBranchSet` | دالة |
| `فاستكوف_ينكريمينت_كاونتيرس` | `fastcov.incrementCounters` | دالة |
| `فاستكوف_EXIT_CODE` | `fastcov.EXIT_CODE` | ثابت |
| `فاستكوف_GCOVS_TOTAL` | `fastcov.GCOVS_TOTAL` | ثابت |
| `فاستكوف_GCOVS_سكيبيد` | `fastcov.GCOVS_SKIPPED` | ثابت |
| `فاستكوف_GCOV_GCDA_EXT` | `fastcov.GCOV_GCDA_EXT` | ثابت |
| `فاستكوف_GCOV_GCNO_EXT` | `fastcov.GCOV_GCNO_EXT` | ثابت |
| `فاستكوف_START_TIME` | `fastcov.START_TIME` | ثابت |
