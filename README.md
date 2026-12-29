Last updated: 2026-12-07

# مكتبة json_source_map للغة APL

مكتبة json_source_map للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `json_source_map`.

## التثبيت

```
عمار مكتبة تحميل json_source_map
```

أو من داخل مشروعك:

```apl
استورد json_source_map
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `json_source_map`، فلازم تكون متسطبة:

```
pip install json-source-map
```

## الكلمات اللي بتضيفها

**29 عنصراً عربياً** (الدوال: 17، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جسون_ساورك_طبّق_أنواع_T_لوكاتيون_قاموس` | `json_source_map.types.TLocationDict` | دالة |
| `جسون_ساورك_طبّق_أنواع_T_ينتري_قاموس` | `json_source_map.types.TEntryDict` | دالة |
| `جسون_ساورك_طبّق_أنواع_T_ينتري_قاموس_أساس` | `json_source_map.types.TEntryDictBase` | دالة |
| `جسون_ساورك_طبّق_أنواع_لوكاتيون` | `json_source_map.types.Location` | دالة |
| `جسون_ساورك_طبّق_أنواع_لوكاتيون_إلى_قاموس` | `json_source_map.types.Location.to_dict` | دالة |
| `جسون_ساورك_طبّق_أنواع_ينتري` | `json_source_map.types.Entry` | دالة |
| `جسون_ساورك_طبّق_أنواع_ينتري_إلى_قاموس` | `json_source_map.types.Entry.to_dict` | دالة |
| `جسون_ساورك_طبّق_ادفانك_إلى_التالي_نون_وهيتيسباك` | `json_source_map.advance.to_next_non_whitespace` | دالة |
| `جسون_ساورك_طبّق_تشيك_نوت_نهاية` | `json_source_map.check.not_end` | دالة |
| `جسون_ساورك_طبّق_كالكولات` | `json_source_map.calculate` | دالة |
| `جسون_ساورك_طبّق_هاندل_اري` | `json_source_map.handle.array` | دالة |
| `جسون_ساورك_طبّق_هاندل_بريميتيف` | `json_source_map.handle.primitive` | دالة |
| `جسون_ساورك_طبّق_هاندل_قيمة` | `json_source_map.handle.value` | دالة |
| `جسون_ساورك_طبّق_هاندل_وبجيكت` | `json_source_map.handle.object_` | دالة |
| `جسون_ساورك_طبّق_يرورس_أساس_خطأ` | `json_source_map.errors.BaseError` | دالة |
| `جسون_ساورك_طبّق_يرورس_ينفاليد_جسون_خطأ` | `json_source_map.errors.InvalidJsonError` | دالة |
| `جسون_ساورك_طبّق_يرورس_ينفاليد_ينبوت_خطأ` | `json_source_map.errors.InvalidInputError` | دالة |
| `جسون_ساورك_طبّق_كونستانتس_BEGIN_ARRAY` | `json_source_map.constants.BEGIN_ARRAY` | ثابت |
| `جسون_ساورك_طبّق_كونستانتس_BEGIN_وبجيكت` | `json_source_map.constants.BEGIN_OBJECT` | ثابت |
| `جسون_ساورك_طبّق_كونستانتس_END_ARRAY` | `json_source_map.constants.END_ARRAY` | ثابت |
| `جسون_ساورك_طبّق_كونستانتس_END_وبجيكت` | `json_source_map.constants.END_OBJECT` | ثابت |
| `جسون_ساورك_طبّق_كونستانتس_NAME_سيباراتور` | `json_source_map.constants.NAME_SEPARATOR` | ثابت |
| `جسون_ساورك_طبّق_كونستانتس_SPACE` | `json_source_map.constants.SPACE` | ثابت |
| `جسون_ساورك_طبّق_كونستانتس_TAB` | `json_source_map.constants.TAB` | ثابت |
| `جسون_ساورك_طبّق_كونستانتس_VALUE_سيباراتور` | `json_source_map.constants.VALUE_SEPARATOR` | ثابت |
| `جسون_ساورك_طبّق_كونستانتس_ريتورن` | `json_source_map.constants.RETURN` | ثابت |
| `جسون_ساورك_طبّق_كونستانتس_كارياج_ريتورن` | `json_source_map.constants.CARRIAGE_RETURN` | ثابت |
| `جسون_ساورك_طبّق_كونستانتس_كوتاتيون_MARK` | `json_source_map.constants.QUOTATION_MARK` | ثابت |
| `جسون_ساورك_طبّق_كونستانتس_يسكاب` | `json_source_map.constants.ESCAPE` | ثابت |
