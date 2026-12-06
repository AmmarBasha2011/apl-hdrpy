"""مولّد تلقائياً — مكتبة hdrpy لـ APL.

مكتبة hdrpy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hdrpy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HDRPY_FUNCS = {
    "هدربي_جلب_بوكيت_عدد": "hdrpy.get_bucket_count",
    "هدربي_ريكورديد_مكرر": "hdrpy.RecordedIterator",
    "هدربي_ريكورديد_مكرر_ريتشيد_يتيراتيون_ليفيل": "hdrpy.RecordedIterator.reached_iteration_level",
    "هدربي_ريكورديد_مكرر_ريسيت": "hdrpy.RecordedIterator.reset",
    "هدربي_ريكورديد_مكرر_ينكريمينت_يتيراتيون_ليفيل": "hdrpy.RecordedIterator.increment_iteration_level",
    "هدربي_مجرد_هدر_مكرر": "hdrpy.AbstractHdrIterator",
    "هدربي_مجرد_هدر_مكرر_التالي": "hdrpy.AbstractHdrIterator.next",
    "هدربي_مجرد_هدر_مكرر_جلب_بيرسينتيل_يتيراتيد_إلى": "hdrpy.AbstractHdrIterator.get_percentile_iterated_to",
    "هدربي_مجرد_هدر_مكرر_جلب_بيرسينتيل_يتيراتيد_فروم": "hdrpy.AbstractHdrIterator.get_percentile_iterated_from",
    "هدربي_مجرد_هدر_مكرر_جلب_قيمة_يتيراتيد_إلى": "hdrpy.AbstractHdrIterator.get_value_iterated_to",
    "هدربي_مجرد_هدر_مكرر_ريتشيد_يتيراتيون_ليفيل": "hdrpy.AbstractHdrIterator.reached_iteration_level",
    "هدربي_مجرد_هدر_مكرر_ريسيت_مكرر": "hdrpy.AbstractHdrIterator.reset_iterator",
    "هدربي_مجرد_هدر_مكرر_يملك_التالي": "hdrpy.AbstractHdrIterator.has_next",
    "هدربي_مجرد_هدر_مكرر_ينكريمينت_سوب_بوكيت": "hdrpy.AbstractHdrIterator.increment_sub_bucket",
    "هدربي_مجرد_هدر_مكرر_ينكريمينت_يتيراتيون_ليفيل": "hdrpy.AbstractHdrIterator.increment_iteration_level",
    "هدربي_هدر_كونكورينت_موديفيكاتيون_استثناء": "hdrpy.HdrConcurrentModificationException",
    "هدربي_هدر_هيستوجرام": "hdrpy.HdrHistogram",
    "هدربي_هدر_هيستوجرام_أضف": "hdrpy.HdrHistogram.add",
    "هدربي_هدر_هيستوجرام_جلب_أدنى_قيمة": "hdrpy.HdrHistogram.get_min_value",
    "هدربي_هدر_هيستوجرام_جلب_أقصى_قيمة": "hdrpy.HdrHistogram.get_max_value",
    "هدربي_هدر_هيستوجرام_جلب_إجمالي_عدد": "hdrpy.HdrHistogram.get_total_count",
    "هدربي_هدر_هيستوجرام_جلب_بيرسينتيل_إلى_قيمة_قاموس": "hdrpy.HdrHistogram.get_percentile_to_value_dict",
    "هدربي_هدر_هيستوجرام_جلب_تارجيت_عدد_عند_بيرسينتيل": "hdrpy.HdrHistogram.get_target_count_at_percentile",
    "هدربي_هدر_هيستوجرام_جلب_ريكورديد_مكرر": "hdrpy.HdrHistogram.get_recorded_iterator",
    "هدربي_هدر_هيستوجرام_جلب_ستديف": "hdrpy.HdrHistogram.get_stddev",
    "هدربي_هدر_هيستوجرام_جلب_عدد_عند_فهرس": "hdrpy.HdrHistogram.get_count_at_index",
    "هدربي_هدر_هيستوجرام_جلب_عدد_عند_قيمة": "hdrpy.HdrHistogram.get_count_at_value",
    "هدربي_هدر_هيستوجرام_جلب_قيمة_عند_بيرسينتيل": "hdrpy.HdrHistogram.get_value_at_percentile",
    "هدربي_هدر_هيستوجرام_جلب_قيمة_فروم_سوب_بوكيت": "hdrpy.HdrHistogram.get_value_from_sub_bucket",
    "هدربي_هدر_هيستوجرام_جلب_قيمة_فروم_فهرس": "hdrpy.HdrHistogram.get_value_from_index",
    "هدربي_هدر_هيستوجرام_جلب_قيمة_كاونتس": "hdrpy.HdrHistogram.get_value_counts",
    "هدربي_هدر_هيستوجرام_جلب_لويست_يكويفالينت_قيمة": "hdrpy.HdrHistogram.get_lowest_equivalent_value",
    "هدربي_هدر_هيستوجرام_جلب_متوسط_قيمة": "hdrpy.HdrHistogram.get_mean_value",
    "هدربي_هدر_هيستوجرام_جلب_هيغيست_يكويفالينت_قيمة": "hdrpy.HdrHistogram.get_highest_equivalent_value",
    "هدربي_هدر_هيستوجرام_ريسيت": "hdrpy.HdrHistogram.reset",
    "هدربي_هدر_هيستوجرام_ريكورد_قيمة": "hdrpy.HdrHistogram.record_value",
    "هدربي_هدر_هيستوجرام_ريكورد_كوريكتيد_قيمة": "hdrpy.HdrHistogram.record_corrected_value",
    "هدربي_هدر_هيستوجرام_قيم_ار_يكويفالينت": "hdrpy.HdrHistogram.values_are_equivalent",
    "هدربي_هدر_يتيراتيون_قيمة": "hdrpy.HdrIterationValue",
    "هدربي_هدر_يتيراتيون_قيمة_ضبط": "hdrpy.HdrIterationValue.set",
}

HDRPY_CONSTS = {
}

IMPORT_MODULES = ['hdrpy']
IMPORT_CHECK = r"(?<![\w.])(?:hdrpy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HDRPY_HELP = [
    "# hdrpy - مكتبة hdrpy للغة APL",
]

_HDRPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hdrpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HDRPY_CONSTS:
        return HDRPY_CONSTS[word]
    if word in HDRPY_FUNCS:
        return HDRPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HDRPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HDRPY_TOKEN.sub(_hdrpy_replace, text)
