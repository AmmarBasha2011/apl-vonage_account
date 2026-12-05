"""مولّد تلقائياً — مكتبة vonage_account لـ APL.

مكتبة vonage_account للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vonage_account، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VONAGE_ACCOUNT_FUNCS = {
    "فوناج_اكاونت_اكاونت_اكاونت": "vonage_account.account.Account",
    "فوناج_اكاونت_اكاونت_اكاونت_إنشاء_سيكريت": "vonage_account.account.Account.create_secret",
    "فوناج_اكاونت_اكاونت_اكاونت_توب_وب": "vonage_account.account.Account.top_up",
    "فوناج_اكاونت_اكاونت_اكاونت_جلب_بالانك": "vonage_account.account.Account.get_balance",
    "فوناج_اكاونت_اكاونت_اكاونت_جلب_بريفيكس_بريسينج": "vonage_account.account.Account.get_prefix_pricing",
    "فوناج_اكاونت_اكاونت_اكاونت_جلب_سيكريت": "vonage_account.account.Account.get_secret",
    "فوناج_اكاونت_اكاونت_اكاونت_جلب_كاونتري_بريسينج": "vonage_account.account.Account.get_country_pricing",
    "فوناج_اكاونت_اكاونت_اكاونت_جلب_كل_كاونتريس_بريسينج": "vonage_account.account.Account.get_all_countries_pricing",
    "فوناج_اكاونت_اكاونت_اكاونت_حدّث_افتراضي_سمس_ويبهوك": "vonage_account.account.Account.update_default_sms_webhook",
    "فوناج_اكاونت_اكاونت_اكاونت_ريفوك_سيكريت": "vonage_account.account.Account.revoke_secret",
    "فوناج_اكاونت_اكاونت_اكاونت_قائمة_سيكريتس": "vonage_account.account.Account.list_secrets",
    "فوناج_اكاونت_ريسبونسيس_بالانك": "vonage_account.responses.Balance",
    "فوناج_اكاونت_ريسبونسيس_توب_وب_ريسبونس": "vonage_account.responses.TopUpResponse",
    "فوناج_اكاونت_ريسبونسيس_جلب_بريسينج_ريسبونس": "vonage_account.responses.GetPricingResponse",
    "فوناج_اكاونت_ريسبونسيس_جلب_مولتيبل_بريسينج_ريسبونس": "vonage_account.responses.GetMultiplePricingResponse",
    "فوناج_اكاونت_ريسبونسيس_سيتينجس_ريسبونس": "vonage_account.responses.SettingsResponse",
    "فوناج_اكاونت_ريسبونسيس_فوناج_ابي_سيكريت": "vonage_account.responses.VonageApiSecret",
    "فوناج_اكاونت_ريسبونسيس_نيتورك_بريسينج": "vonage_account.responses.NetworkPricing",
    "فوناج_اكاونت_ريكويستس_جلب_بريفيكس_بريسينج_ريكويست": "vonage_account.requests.GetPrefixPricingRequest",
    "فوناج_اكاونت_ريكويستس_جلب_كاونتري_بريسينج_ريكويست": "vonage_account.requests.GetCountryPricingRequest",
    "فوناج_اكاونت_ريكويستس_سيرفيك_نوع": "vonage_account.requests.ServiceType",
    "فوناج_اكاونت_يرورس_ينفاليد_سيكريت_خطأ": "vonage_account.errors.InvalidSecretError",
}

VONAGE_ACCOUNT_CONSTS = {
    "فوناج_اكاونت_ريكويستس_سيرفيك_نوع_SMS": "vonage_account.requests.ServiceType.SMS",
    "فوناج_اكاونت_ريكويستس_سيرفيك_نوع_SMS_ترانسيت": "vonage_account.requests.ServiceType.SMS_TRANSIT",
    "فوناج_اكاونت_ريكويستس_سيرفيك_نوع_VOICE": "vonage_account.requests.ServiceType.VOICE",
}

IMPORT_MODULES = ['vonage_account', 'vonage_account.account', 'vonage_account.errors', 'vonage_account.requests', 'vonage_account.responses']
IMPORT_CHECK = r"(?<![\w.])(?:vonage_account)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VONAGE_ACCOUNT_HELP = [
    "# vonage_account - مكتبة vonage_account للغة APL",
]

_VONAGE_ACCOUNT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vonage_account_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VONAGE_ACCOUNT_CONSTS:
        return VONAGE_ACCOUNT_CONSTS[word]
    if word in VONAGE_ACCOUNT_FUNCS:
        return VONAGE_ACCOUNT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VONAGE_ACCOUNT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VONAGE_ACCOUNT_TOKEN.sub(_vonage_account_replace, text)
