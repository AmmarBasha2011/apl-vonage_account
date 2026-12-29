Last updated: 2026-12-05

# مكتبة vonage_account للغة APL

مكتبة vonage_account للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `vonage_account`.

## التثبيت

```
عمار مكتبة تحميل vonage_account
```

أو من داخل مشروعك:

```apl
استورد vonage_account
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `vonage_account`، فلازم تكون متسطبة:

```
pip install vonage-account
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 22، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فوناج_اكاونت_اكاونت_اكاونت` | `vonage_account.account.Account` | دالة |
| `فوناج_اكاونت_اكاونت_اكاونت_إنشاء_سيكريت` | `vonage_account.account.Account.create_secret` | دالة |
| `فوناج_اكاونت_اكاونت_اكاونت_توب_وب` | `vonage_account.account.Account.top_up` | دالة |
| `فوناج_اكاونت_اكاونت_اكاونت_جلب_بالانك` | `vonage_account.account.Account.get_balance` | دالة |
| `فوناج_اكاونت_اكاونت_اكاونت_جلب_بريفيكس_بريسينج` | `vonage_account.account.Account.get_prefix_pricing` | دالة |
| `فوناج_اكاونت_اكاونت_اكاونت_جلب_سيكريت` | `vonage_account.account.Account.get_secret` | دالة |
| `فوناج_اكاونت_اكاونت_اكاونت_جلب_كاونتري_بريسينج` | `vonage_account.account.Account.get_country_pricing` | دالة |
| `فوناج_اكاونت_اكاونت_اكاونت_جلب_كل_كاونتريس_بريسينج` | `vonage_account.account.Account.get_all_countries_pricing` | دالة |
| `فوناج_اكاونت_اكاونت_اكاونت_حدّث_افتراضي_سمس_ويبهوك` | `vonage_account.account.Account.update_default_sms_webhook` | دالة |
| `فوناج_اكاونت_اكاونت_اكاونت_ريفوك_سيكريت` | `vonage_account.account.Account.revoke_secret` | دالة |
| `فوناج_اكاونت_اكاونت_اكاونت_قائمة_سيكريتس` | `vonage_account.account.Account.list_secrets` | دالة |
| `فوناج_اكاونت_ريسبونسيس_بالانك` | `vonage_account.responses.Balance` | دالة |
| `فوناج_اكاونت_ريسبونسيس_توب_وب_ريسبونس` | `vonage_account.responses.TopUpResponse` | دالة |
| `فوناج_اكاونت_ريسبونسيس_جلب_بريسينج_ريسبونس` | `vonage_account.responses.GetPricingResponse` | دالة |
| `فوناج_اكاونت_ريسبونسيس_جلب_مولتيبل_بريسينج_ريسبونس` | `vonage_account.responses.GetMultiplePricingResponse` | دالة |
| `فوناج_اكاونت_ريسبونسيس_سيتينجس_ريسبونس` | `vonage_account.responses.SettingsResponse` | دالة |
| `فوناج_اكاونت_ريسبونسيس_فوناج_ابي_سيكريت` | `vonage_account.responses.VonageApiSecret` | دالة |
| `فوناج_اكاونت_ريسبونسيس_نيتورك_بريسينج` | `vonage_account.responses.NetworkPricing` | دالة |
| `فوناج_اكاونت_ريكويستس_جلب_بريفيكس_بريسينج_ريكويست` | `vonage_account.requests.GetPrefixPricingRequest` | دالة |
| `فوناج_اكاونت_ريكويستس_جلب_كاونتري_بريسينج_ريكويست` | `vonage_account.requests.GetCountryPricingRequest` | دالة |
| `فوناج_اكاونت_ريكويستس_سيرفيك_نوع` | `vonage_account.requests.ServiceType` | دالة |
| `فوناج_اكاونت_يرورس_ينفاليد_سيكريت_خطأ` | `vonage_account.errors.InvalidSecretError` | دالة |
| `فوناج_اكاونت_ريكويستس_سيرفيك_نوع_SMS` | `vonage_account.requests.ServiceType.SMS` | ثابت |
| `فوناج_اكاونت_ريكويستس_سيرفيك_نوع_SMS_ترانسيت` | `vonage_account.requests.ServiceType.SMS_TRANSIT` | ثابت |
| `فوناج_اكاونت_ريكويستس_سيرفيك_نوع_VOICE` | `vonage_account.requests.ServiceType.VOICE` | ثابت |
