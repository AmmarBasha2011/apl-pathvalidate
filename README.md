# مكتبة pathvalidate للغة APL

مكتبة pathvalidate للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pathvalidate`.

## التثبيت

```
عمار مكتبة تحميل pathvalidate
```

أو من داخل مشروعك:

```apl
استورد pathvalidate
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pathvalidate`، فلازم تكون متسطبة:

```
pip install pathvalidate
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 27، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باثفاليدات_ارجبارس_سانيتيز_فيليباث_ارج` | `pathvalidate.argparse.sanitize_filepath_arg` | دالة |
| `باثفاليدات_ارجبارس_سانيتيز_فيلينام_ارج` | `pathvalidate.argparse.sanitize_filename_arg` | دالة |
| `باثفاليدات_ارجبارس_فاليدات_فيليباث_ارج` | `pathvalidate.argparse.validate_filepath_arg` | دالة |
| `باثفاليدات_ارجبارس_فاليدات_فيلينام_ارج` | `pathvalidate.argparse.validate_filename_arg` | دالة |
| `باثفاليدات_خطأ_خطأ_اتر_مفتاح` | `pathvalidate.error.ErrorAttrKey` | دالة |
| `باثفاليدات_خطأ_خطأ_ريسون` | `pathvalidate.error.ErrorReason` | دالة |
| `باثفاليدات_خطأ_ريسيرفيد_اسم_خطأ` | `pathvalidate.error.ReservedNameError` | دالة |
| `باثفاليدات_خطأ_فاليد_ريسيرفيد_اسم_خطأ` | `pathvalidate.error.ValidReservedNameError` | دالة |
| `باثفاليدات_خطأ_فاليداتيون_خطأ` | `pathvalidate.error.ValidationError` | دالة |
| `باثفاليدات_خطأ_فاليداتيون_خطأ_اس_سلوج` | `pathvalidate.error.ValidationError.as_slog` | دالة |
| `باثفاليدات_خطأ_نول_اسم_خطأ` | `pathvalidate.error.NullNameError` | دالة |
| `باثفاليدات_خطأ_ينفاليد_حرف_خطأ` | `pathvalidate.error.InvalidCharError` | دالة |
| `باثفاليدات_خطأ_ينفاليد_ريسيرفيد_اسم_خطأ` | `pathvalidate.error.InvalidReservedNameError` | دالة |
| `باثفاليدات_كليك_سانيتيز_فيليباث_ارج` | `pathvalidate.click.sanitize_filepath_arg` | دالة |
| `باثفاليدات_كليك_سانيتيز_فيلينام_ارج` | `pathvalidate.click.sanitize_filename_arg` | دالة |
| `باثفاليدات_كليك_فاليدات_فيليباث_ارج` | `pathvalidate.click.validate_filepath_arg` | دالة |
| `باثفاليدات_كليك_فاليدات_فيلينام_ارج` | `pathvalidate.click.validate_filename_arg` | دالة |
| `باثفاليدات_هاندلير_ريتورن_تيميستامب` | `pathvalidate.handler.return_timestamp` | دالة |
| `باثفاليدات_هاندلير_ريتورن_نول_نص` | `pathvalidate.handler.return_null_string` | دالة |
| `باثفاليدات_هاندلير_ريس_خطأ` | `pathvalidate.handler.raise_error` | دالة |
| `باثفاليدات_هاندلير_ريسيرفيد_اسم_هاندلير` | `pathvalidate.handler.ReservedNameHandler` | دالة |
| `باثفاليدات_هاندلير_ريسيرفيد_اسم_هاندلير_أضف_تريلينج_ونديرسكور` | `pathvalidate.handler.ReservedNameHandler.add_trailing_underscore` | دالة |
| `باثفاليدات_هاندلير_ريسيرفيد_اسم_هاندلير_أضف_ليدينج_ونديرسكور` | `pathvalidate.handler.ReservedNameHandler.add_leading_underscore` | دالة |
| `باثفاليدات_هاندلير_ريسيرفيد_اسم_هاندلير_اس_هل` | `pathvalidate.handler.ReservedNameHandler.as_is` | دالة |
| `باثفاليدات_هاندلير_نول_قيمة_هاندلير` | `pathvalidate.handler.NullValueHandler` | دالة |
| `باثفاليدات_هاندلير_نول_قيمة_هاندلير_ريتورن_تيميستامب` | `pathvalidate.handler.NullValueHandler.return_timestamp` | دالة |
| `باثفاليدات_هاندلير_نول_قيمة_هاندلير_ريتورن_نول_نص` | `pathvalidate.handler.NullValueHandler.return_null_string` | دالة |
| `باثفاليدات_خطأ_خطأ_اتر_مفتاح_BYTE_COUNT` | `pathvalidate.error.ErrorAttrKey.BYTE_COUNT` | ثابت |
| `باثفاليدات_خطأ_خطأ_اتر_مفتاح_FS_ينكودينج` | `pathvalidate.error.ErrorAttrKey.FS_ENCODING` | ثابت |
| `باثفاليدات_خطأ_خطأ_اتر_مفتاح_VALUE` | `pathvalidate.error.ErrorAttrKey.VALUE` | ثابت |
| `باثفاليدات_خطأ_خطأ_اتر_مفتاح_بلاتفورم` | `pathvalidate.error.ErrorAttrKey.PLATFORM` | ثابت |
| `باثفاليدات_خطأ_خطأ_اتر_مفتاح_ديسكريبتيون` | `pathvalidate.error.ErrorAttrKey.DESCRIPTION` | ثابت |
| `باثفاليدات_خطأ_خطأ_اتر_مفتاح_ريسون` | `pathvalidate.error.ErrorAttrKey.REASON` | ثابت |
| `باثفاليدات_خطأ_خطأ_اتر_مفتاح_ريسيرفيد_NAME` | `pathvalidate.error.ErrorAttrKey.RESERVED_NAME` | ثابت |
| `باثفاليدات_خطأ_خطأ_اتر_مفتاح_ريوسابل_NAME` | `pathvalidate.error.ErrorAttrKey.REUSABLE_NAME` | ثابت |
