"""مولّد تلقائياً — مكتبة fastapi_profiler لـ APL.

مكتبة fastapi_profiler للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastapi_profiler، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTAPI_PROFILER_FUNCS = {
    "فاستابي_بروفيلير_إحصاءات_إحصاءات_كوليكتور": "fastapi_profiler.stats.StatsCollector",
    "فاستابي_بروفيلير_إحصاءات_إحصاءات_كوليكتور_جلب_راوت_هيستوري": "fastapi_profiler.stats.StatsCollector.get_route_history",
    "فاستابي_بروفيلير_إحصاءات_إحصاءات_كوليكتور_جلب_كل_إحصاءات": "fastapi_profiler.stats.StatsCollector.get_all_stats",
    "فاستابي_بروفيلير_إحصاءات_إحصاءات_كوليكتور_ريسيت": "fastapi_profiler.stats.StatsCollector.reset",
    "فاستابي_بروفيلير_إحصاءات_إحصاءات_كوليكتور_ريكورد": "fastapi_profiler.stats.StatsCollector.record",
    "فاستابي_بروفيلير_إحصاءات_بروفيل_ريكورد": "fastapi_profiler.stats.ProfileRecord",
    "فاستابي_بروفيلير_إحصاءات_بروفيل_ريكورد_إنشاء": "fastapi_profiler.stats.ProfileRecord.create",
    "فاستابي_بروفيلير_إحصاءات_راوت_إحصاءات": "fastapi_profiler.stats.RouteStats",
    "فاستابي_بروفيلير_إحصاءات_راوت_إحصاءات_إلى_قاموس": "fastapi_profiler.stats.RouteStats.to_dict",
    "فاستابي_بروفيلير_إحصاءات_راوت_إحصاءات_ريكورد": "fastapi_profiler.stats.RouteStats.record",
    "فاستابي_بروفيلير_بروفيلير_بي_ينسترومينت_بروفيلير_ميدليوار": "fastapi_profiler.profiler.PyInstrumentProfilerMiddleware",
    "فاستابي_بروفيلير_بروفيلير_بي_ينسترومينت_بروفيلير_ميدليوار_جلب_بروفيلير_نتيجة": "fastapi_profiler.profiler.PyInstrumentProfilerMiddleware.get_profiler_result",
    "فاستابي_بروفيلير_داشبورد_إنشاء_داشبورد_راوتير": "fastapi_profiler.dashboard.create_dashboard_router",
}

FASTAPI_PROFILER_CONSTS = {
    "فاستابي_بروفيلير_بروفيلير_LOG_فورمات_JSON": "fastapi_profiler.profiler.LOG_FORMAT_JSON",
    "فاستابي_بروفيلير_بروفيلير_LOG_فورمات_TEXT": "fastapi_profiler.profiler.LOG_FORMAT_TEXT",
    "فاستابي_بروفيلير_بروفيلير_اوتبوت_TYPE_HTML": "fastapi_profiler.profiler.OUTPUT_TYPE_HTML",
    "فاستابي_بروفيلير_بروفيلير_اوتبوت_TYPE_JSON": "fastapi_profiler.profiler.OUTPUT_TYPE_JSON",
    "فاستابي_بروفيلير_بروفيلير_اوتبوت_TYPE_PROF": "fastapi_profiler.profiler.OUTPUT_TYPE_PROF",
    "فاستابي_بروفيلير_بروفيلير_اوتبوت_TYPE_TEXT": "fastapi_profiler.profiler.OUTPUT_TYPE_TEXT",
    "فاستابي_بروفيلير_بروفيلير_اوتبوت_TYPE_سبيدسكوب": "fastapi_profiler.profiler.OUTPUT_TYPE_SPEEDSCOPE",
    "فاستابي_بروفيلير_بروفيلير_بي_ينسترومينت_بروفيلير_ميدليوار_افتراضي_HTML_فيلينام": "fastapi_profiler.profiler.PyInstrumentProfilerMiddleware.DEFAULT_HTML_FILENAME",
    "فاستابي_بروفيلير_بروفيلير_بي_ينسترومينت_بروفيلير_ميدليوار_افتراضي_JSON_فيلينام": "fastapi_profiler.profiler.PyInstrumentProfilerMiddleware.DEFAULT_JSON_FILENAME",
    "فاستابي_بروفيلير_بروفيلير_بي_ينسترومينت_بروفيلير_ميدليوار_افتراضي_PROF_فيلينام": "fastapi_profiler.profiler.PyInstrumentProfilerMiddleware.DEFAULT_PROF_FILENAME",
    "فاستابي_بروفيلير_بروفيلير_بي_ينسترومينت_بروفيلير_ميدليوار_افتراضي_سبيدسكوب_فيلينام": "fastapi_profiler.profiler.PyInstrumentProfilerMiddleware.DEFAULT_SPEEDSCOPE_FILENAME",
}

IMPORT_MODULES = ['fastapi_profiler', 'fastapi_profiler.dashboard', 'fastapi_profiler.profiler', 'fastapi_profiler.stats']
IMPORT_CHECK = r"(?<![\w.])(?:fastapi_profiler)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTAPI_PROFILER_HELP = [
    "# fastapi_profiler - مكتبة fastapi_profiler للغة APL",
]

_FASTAPI_PROFILER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastapi_profiler_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTAPI_PROFILER_CONSTS:
        return FASTAPI_PROFILER_CONSTS[word]
    if word in FASTAPI_PROFILER_FUNCS:
        return FASTAPI_PROFILER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTAPI_PROFILER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTAPI_PROFILER_TOKEN.sub(_fastapi_profiler_replace, text)
