# مكتبة django_seal للغة APL

مكتبة seal للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `seal`.

## التثبيت

```
عمار مكتبة تحميل django_seal
```

أو من داخل مشروعك:

```apl
استورد seal
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `seal`، فلازم تكون متسطبة:

```
pip install django-seal
```

## الكلمات اللي بتضيفها

**10 عنصراً عربياً** (الدوال: 10، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيل_ابس_سيل_اب_إعداد` | `seal.apps.SealAppConfig` | دالة |
| `سيل_ابس_سيل_اب_إعداد_ريدي` | `seal.apps.SealAppConfig.ready` | دالة |
| `سيل_كويري_جلب_ريستريكتيد_سيليكت_ريلاتيد_جيتيرس` | `seal.query.get_restricted_select_related_getters` | دالة |
| `سيل_كويري_جلب_ونريستريكتيد_سيليكت_ريلاتيد_جيتيرس` | `seal.query.get_unrestricted_select_related_getters` | دالة |
| `سيل_كويري_سيلابل_كويري_ضبط` | `seal.query.SealableQuerySet` | دالة |
| `سيل_كويري_سيلابل_كويري_ضبط_اس_ماناجير` | `seal.query.SealableQuerySet.as_manager` | دالة |
| `سيل_كويري_سيلابل_كويري_ضبط_سيل` | `seal.query.SealableQuerySet.seal` | دالة |
| `سيل_كويري_سيليد_موديل_يتيرابل` | `seal.query.SealedModelIterable` | دالة |
| `سيل_كويري_والك_سيليكت_ريلاتيدس` | `seal.query.walk_select_relateds` | دالة |
| `سيل_يكسيبتيونس_ونسيليد_اتريبوت_اكسيس` | `seal.exceptions.UnsealedAttributeAccess` | دالة |
