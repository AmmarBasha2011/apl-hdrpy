# مكتبة hdrpy للغة APL

مكتبة hdrpy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `hdrpy`.

## التثبيت

```
عمار مكتبة تحميل hdrpy
```

أو من داخل مشروعك:

```apl
استورد hdrpy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `hdrpy`، فلازم تكون متسطبة:

```
pip install hdrpy
```

## الكلمات اللي بتضيفها

**40 عنصراً عربياً** (الدوال: 40، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هدربي_جلب_بوكيت_عدد` | `hdrpy.get_bucket_count` | دالة |
| `هدربي_ريكورديد_مكرر` | `hdrpy.RecordedIterator` | دالة |
| `هدربي_ريكورديد_مكرر_ريتشيد_يتيراتيون_ليفيل` | `hdrpy.RecordedIterator.reached_iteration_level` | دالة |
| `هدربي_ريكورديد_مكرر_ريسيت` | `hdrpy.RecordedIterator.reset` | دالة |
| `هدربي_ريكورديد_مكرر_ينكريمينت_يتيراتيون_ليفيل` | `hdrpy.RecordedIterator.increment_iteration_level` | دالة |
| `هدربي_مجرد_هدر_مكرر` | `hdrpy.AbstractHdrIterator` | دالة |
| `هدربي_مجرد_هدر_مكرر_التالي` | `hdrpy.AbstractHdrIterator.next` | دالة |
| `هدربي_مجرد_هدر_مكرر_جلب_بيرسينتيل_يتيراتيد_إلى` | `hdrpy.AbstractHdrIterator.get_percentile_iterated_to` | دالة |
| `هدربي_مجرد_هدر_مكرر_جلب_بيرسينتيل_يتيراتيد_فروم` | `hdrpy.AbstractHdrIterator.get_percentile_iterated_from` | دالة |
| `هدربي_مجرد_هدر_مكرر_جلب_قيمة_يتيراتيد_إلى` | `hdrpy.AbstractHdrIterator.get_value_iterated_to` | دالة |
| `هدربي_مجرد_هدر_مكرر_ريتشيد_يتيراتيون_ليفيل` | `hdrpy.AbstractHdrIterator.reached_iteration_level` | دالة |
| `هدربي_مجرد_هدر_مكرر_ريسيت_مكرر` | `hdrpy.AbstractHdrIterator.reset_iterator` | دالة |
| `هدربي_مجرد_هدر_مكرر_يملك_التالي` | `hdrpy.AbstractHdrIterator.has_next` | دالة |
| `هدربي_مجرد_هدر_مكرر_ينكريمينت_سوب_بوكيت` | `hdrpy.AbstractHdrIterator.increment_sub_bucket` | دالة |
| `هدربي_مجرد_هدر_مكرر_ينكريمينت_يتيراتيون_ليفيل` | `hdrpy.AbstractHdrIterator.increment_iteration_level` | دالة |
| `هدربي_هدر_كونكورينت_موديفيكاتيون_استثناء` | `hdrpy.HdrConcurrentModificationException` | دالة |
| `هدربي_هدر_هيستوجرام` | `hdrpy.HdrHistogram` | دالة |
| `هدربي_هدر_هيستوجرام_أضف` | `hdrpy.HdrHistogram.add` | دالة |
| `هدربي_هدر_هيستوجرام_جلب_أدنى_قيمة` | `hdrpy.HdrHistogram.get_min_value` | دالة |
| `هدربي_هدر_هيستوجرام_جلب_أقصى_قيمة` | `hdrpy.HdrHistogram.get_max_value` | دالة |
| `هدربي_هدر_هيستوجرام_جلب_إجمالي_عدد` | `hdrpy.HdrHistogram.get_total_count` | دالة |
| `هدربي_هدر_هيستوجرام_جلب_بيرسينتيل_إلى_قيمة_قاموس` | `hdrpy.HdrHistogram.get_percentile_to_value_dict` | دالة |
| `هدربي_هدر_هيستوجرام_جلب_تارجيت_عدد_عند_بيرسينتيل` | `hdrpy.HdrHistogram.get_target_count_at_percentile` | دالة |
| `هدربي_هدر_هيستوجرام_جلب_ريكورديد_مكرر` | `hdrpy.HdrHistogram.get_recorded_iterator` | دالة |
| `هدربي_هدر_هيستوجرام_جلب_ستديف` | `hdrpy.HdrHistogram.get_stddev` | دالة |
| `هدربي_هدر_هيستوجرام_جلب_عدد_عند_فهرس` | `hdrpy.HdrHistogram.get_count_at_index` | دالة |
| `هدربي_هدر_هيستوجرام_جلب_عدد_عند_قيمة` | `hdrpy.HdrHistogram.get_count_at_value` | دالة |
| `هدربي_هدر_هيستوجرام_جلب_قيمة_عند_بيرسينتيل` | `hdrpy.HdrHistogram.get_value_at_percentile` | دالة |
| `هدربي_هدر_هيستوجرام_جلب_قيمة_فروم_سوب_بوكيت` | `hdrpy.HdrHistogram.get_value_from_sub_bucket` | دالة |
| `هدربي_هدر_هيستوجرام_جلب_قيمة_فروم_فهرس` | `hdrpy.HdrHistogram.get_value_from_index` | دالة |
| `هدربي_هدر_هيستوجرام_جلب_قيمة_كاونتس` | `hdrpy.HdrHistogram.get_value_counts` | دالة |
| `هدربي_هدر_هيستوجرام_جلب_لويست_يكويفالينت_قيمة` | `hdrpy.HdrHistogram.get_lowest_equivalent_value` | دالة |
| `هدربي_هدر_هيستوجرام_جلب_متوسط_قيمة` | `hdrpy.HdrHistogram.get_mean_value` | دالة |
| `هدربي_هدر_هيستوجرام_جلب_هيغيست_يكويفالينت_قيمة` | `hdrpy.HdrHistogram.get_highest_equivalent_value` | دالة |
| `هدربي_هدر_هيستوجرام_ريسيت` | `hdrpy.HdrHistogram.reset` | دالة |
| `هدربي_هدر_هيستوجرام_ريكورد_قيمة` | `hdrpy.HdrHistogram.record_value` | دالة |
| `هدربي_هدر_هيستوجرام_ريكورد_كوريكتيد_قيمة` | `hdrpy.HdrHistogram.record_corrected_value` | دالة |
| `هدربي_هدر_هيستوجرام_قيم_ار_يكويفالينت` | `hdrpy.HdrHistogram.values_are_equivalent` | دالة |
| `هدربي_هدر_يتيراتيون_قيمة` | `hdrpy.HdrIterationValue` | دالة |
| `هدربي_هدر_يتيراتيون_قيمة_ضبط` | `hdrpy.HdrIterationValue.set` | دالة |
