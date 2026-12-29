Last updated: 2026-12-08

# مكتبة textcompat للغة APL

مكتبة textcompat للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `textcompat`.

## التثبيت

```
عمار مكتبة تحميل textcompat
```

أو من داخل مشروعك:

```apl
استورد textcompat
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `textcompat`، فلازم تكون متسطبة:

```
pip install textcompat
```

## الكلمات اللي بتضيفها

**14 عنصراً عربياً** (الدوال: 11، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تيكستكومبات_جلب_ستداوت_ينكودينج` | `textcompat.get_stdout_encoding` | دالة |
| `تيكستكومبات_جلب_ستدين_ينكودينج` | `textcompat.get_stdin_encoding` | دالة |
| `تيكستكومبات_جلب_فيليسيستيم_ينكودينج` | `textcompat.get_filesystem_encoding` | دالة |
| `تيكستكومبات_ستدين_نص_إلى_نص` | `textcompat.stdin_str_to_text` | دالة |
| `تيكستكومبات_فيليسيستيم_نص_إلى_نص` | `textcompat.filesystem_str_to_text` | دالة |
| `تيكستكومبات_نص_إلى_ستداوت_نص` | `textcompat.text_to_stdout_str` | دالة |
| `تيكستكومبات_نص_إلى_فيليسيستيم_نص` | `textcompat.text_to_filesystem_str` | دالة |
| `تيكستكومبات_نص_إلى_وتف_8_نص` | `textcompat.text_to_utf_8_str` | دالة |
| `تيكستكومبات_نص_إلى_وري_نص` | `textcompat.text_to_uri_str` | دالة |
| `تيكستكومبات_وتف_8_نص_إلى_نص` | `textcompat.utf_8_str_to_text` | دالة |
| `تيكستكومبات_وري_نص_إلى_نص` | `textcompat.uri_str_to_text` | دالة |
| `تيكستكومبات_افتراضي_STDIN_ينكودينج` | `textcompat.DEFAULT_STDIN_ENCODING` | ثابت |
| `تيكستكومبات_افتراضي_ستداوت_ينكودينج` | `textcompat.DEFAULT_STDOUT_ENCODING` | ثابت |
| `تيكستكومبات_افتراضي_فيليسيستيم_ينكودينج` | `textcompat.DEFAULT_FILESYSTEM_ENCODING` | ثابت |
