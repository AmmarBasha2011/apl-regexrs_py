Last updated: 2026-12-05

# مكتبة regexrs_py للغة APL

مكتبة regex_rs للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `regex_rs`.

## التثبيت

```
عمار مكتبة تحميل regexrs_py
```

أو من داخل مشروعك:

```apl
استورد regex_rs
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `regex_rs`، فلازم تكون متسطبة:

```
pip install regexrs-py
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 34، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريجيكس_رس_ريجيكس` | `regex_rs.Regex` | دالة |
| `ريجيكس_رس_ريجيكس_الأقصر_طابق` | `regex_rs.Regex.shortest_match` | دالة |
| `ريجيكس_رس_ريجيكس_جد` | `regex_rs.Regex.find` | دالة |
| `ريجيكس_رس_ريجيكس_جد_تكرار` | `regex_rs.Regex.find_iter` | دالة |
| `ريجيكس_رس_ريجيكس_ريبلاسين` | `regex_rs.Regex.replacen` | دالة |
| `ريجيكس_رس_ريجيكس_ريبلاك` | `regex_rs.Regex.replace` | دالة |
| `ريجيكس_رس_ريجيكس_ريبلاك_كل` | `regex_rs.Regex.replace_all` | دالة |
| `ريجيكس_رس_ريجيكس_سبليتن` | `regex_rs.Regex.splitn` | دالة |
| `ريجيكس_رس_ريجيكس_ضبط` | `regex_rs.RegexSet` | دالة |
| `ريجيكس_رس_ريجيكس_ضبط_مطابقات` | `regex_rs.RegexSet.matches` | دالة |
| `ريجيكس_رس_ريجيكس_ضبط_هل_طابق` | `regex_rs.RegexSet.is_match` | دالة |
| `ريجيكس_رس_ريجيكس_ضبط_يمبتي` | `regex_rs.RegexSet.empty` | دالة |
| `ريجيكس_رس_ريجيكس_قسّم` | `regex_rs.Regex.split` | دالة |
| `ريجيكس_رس_ريجيكس_كابتوريس` | `regex_rs.Regex.captures` | دالة |
| `ريجيكس_رس_ريجيكس_كابتوريس_تكرار` | `regex_rs.Regex.captures_iter` | دالة |
| `ريجيكس_رس_ريجيكس_هل_طابق` | `regex_rs.Regex.is_match` | دالة |
| `ريجيكس_رس_سوب_كابتور_مطابقات` | `regex_rs.SubCaptureMatches` | دالة |
| `ريجيكس_رس_ضبط_مطابقات` | `regex_rs.SetMatches` | دالة |
| `ريجيكس_رس_ضبط_مطابقات_تكرار` | `regex_rs.SetMatchesIter` | دالة |
| `ريجيكس_رس_ضبط_مطابقات_ماتشيد` | `regex_rs.SetMatches.matched` | دالة |
| `ريجيكس_رس_ضبط_مطابقات_ماتشيد_أي` | `regex_rs.SetMatches.matched_any` | دالة |
| `ريجيكس_رس_ضبط_مطابقات_ماتشيد_كل` | `regex_rs.SetMatches.matched_all` | دالة |
| `ريجيكس_رس_طابق` | `regex_rs.Match` | دالة |
| `ريجيكس_رس_طابق_هل_يمبتي` | `regex_rs.Match.is_empty` | دالة |
| `ريجيكس_رس_قسّم` | `regex_rs.Split` | دالة |
| `ريجيكس_رس_قسّم_N` | `regex_rs.SplitN` | دالة |
| `ريجيكس_رس_كابتور_مطابقات` | `regex_rs.CaptureMatches` | دالة |
| `ريجيكس_رس_كابتوريس` | `regex_rs.Captures` | دالة |
| `ريجيكس_رس_كابتوريس_اسم` | `regex_rs.Captures.name` | دالة |
| `ريجيكس_رس_كابتوريس_جلب` | `regex_rs.Captures.get` | دالة |
| `ريجيكس_رس_كابتوريس_جلب_طابق` | `regex_rs.Captures.get_match` | دالة |
| `ريجيكس_رس_كابتوريس_يكسباند` | `regex_rs.Captures.expand` | دالة |
| `ريجيكس_رس_كابتوريس_يكستراكت` | `regex_rs.Captures.extract` | دالة |
| `ريجيكس_رس_مطابقات` | `regex_rs.Matches` | دالة |
| `ريجيكس_رس_REGEX_فيرسيون` | `regex_rs.REGEX_VERSION` | ثابت |
