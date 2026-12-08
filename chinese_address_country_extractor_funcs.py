"""مولّد تلقائياً — مكتبة chinese_address_country_extractor لـ APL.

مكتبة chinese_address_country_extractor للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية chinese_address_country_extractor، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHINESE_ADDRESS_COUNTRY_EXTRACTOR_FUNCS = {
    "تشينيس_ادريس_كاونتري_يكستراكتور_يكستراكتور_تشينيس_ادريس_كاونتري_يكستراكتور": "chinese_address_country_extractor.extractor.ChineseAddressCountryExtractor",
    "تشينيس_ادريس_كاونتري_يكستراكتور_يكستراكتور_تشينيس_ادريس_كاونتري_يكستراكتور_جلب_سوبورتيد_كاونتريس": "chinese_address_country_extractor.extractor.ChineseAddressCountryExtractor.get_supported_countries",
    "تشينيس_ادريس_كاونتري_يكستراكتور_يكستراكتور_تشينيس_ادريس_كاونتري_يكستراكتور_جلب_كاونتري_مابينج": "chinese_address_country_extractor.extractor.ChineseAddressCountryExtractor.get_country_mapping",
    "تشينيس_ادريس_كاونتري_يكستراكتور_يكستراكتور_تشينيس_ادريس_كاونتري_يكستراكتور_سيرتش_كاونتري_حسب_كيورد": "chinese_address_country_extractor.extractor.ChineseAddressCountryExtractor.search_country_by_keyword",
    "تشينيس_ادريس_كاونتري_يكستراكتور_يكستراكتور_تشينيس_ادريس_كاونتري_يكستراكتور_يكستراكت_كاونتري": "chinese_address_country_extractor.extractor.ChineseAddressCountryExtractor.extract_country",
    "تشينيس_ادريس_كاونتري_يكستراكتور_يكستراكتور_تشينيس_ادريس_كاونتري_يكستراكتور_يكستراكت_كاونتريس_باتش": "chinese_address_country_extractor.extractor.ChineseAddressCountryExtractor.extract_countries_batch",
    "تشينيس_ادريس_كاونتري_يكستراكتور_يكستراكتور_تشينيس_ادريس_كاونتري_يكستراكتور_يكستراكت_كاونتريس_داتافرام": "chinese_address_country_extractor.extractor.ChineseAddressCountryExtractor.extract_countries_dataframe",
    "تشينيس_ادريس_كاونتري_يكستراكتور_يكستراكتور_يكستراكت_كاونتري_فروم_ادريس": "chinese_address_country_extractor.extractor.extract_country_from_address",
    "تشينيس_ادريس_كاونتري_يكستراكتور_يكستراكتور_يكستراكت_كاونتريس_فروم_داتافرام": "chinese_address_country_extractor.extractor.extract_countries_from_dataframe",
    "تشينيس_ادريس_كاونتري_يكستراكتور_يكستراكتور_يكستراكت_كاونتريس_فروم_قائمة": "chinese_address_country_extractor.extractor.extract_countries_from_list",
}

CHINESE_ADDRESS_COUNTRY_EXTRACTOR_CONSTS = {
}

IMPORT_MODULES = ['chinese_address_country_extractor', 'chinese_address_country_extractor.extractor']
IMPORT_CHECK = r"(?<![\w.])(?:chinese_address_country_extractor)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHINESE_ADDRESS_COUNTRY_EXTRACTOR_HELP = [
    "# chinese_address_country_extractor - مكتبة chinese_address_country_extractor للغة APL",
]

_CHINESE_ADDRESS_COUNTRY_EXTRACTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _chinese_address_country_extractor_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHINESE_ADDRESS_COUNTRY_EXTRACTOR_CONSTS:
        return CHINESE_ADDRESS_COUNTRY_EXTRACTOR_CONSTS[word]
    if word in CHINESE_ADDRESS_COUNTRY_EXTRACTOR_FUNCS:
        return CHINESE_ADDRESS_COUNTRY_EXTRACTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHINESE_ADDRESS_COUNTRY_EXTRACTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHINESE_ADDRESS_COUNTRY_EXTRACTOR_TOKEN.sub(_chinese_address_country_extractor_replace, text)
