"""مولّد تلقائياً — مكتبة webp لـ APL.

مكتبة webp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية webp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WEBP_FUNCS = {
    "ويب_حمّل_يماج": "webp.load_image",
    "ويب_حمّل_يماجيس": "webp.load_images",
    "ويب_ساف_يماج": "webp.save_image",
    "ويب_ساف_يماجيس": "webp.save_images",
    "ويب_ميمريد": "webp.mimread",
    "ويب_ميموريت": "webp.mimwrite",
    "ويب_ويب_P_إعداد": "webp.WebPConfig",
    "ويب_ويب_P_إعداد_جديد": "webp.WebPConfig.new",
    "ويب_ويب_P_إعداد_فاليدات": "webp.WebPConfig.validate",
    "ويب_ويب_P_انيم_ديكودير": "webp.WebPAnimDecoder",
    "ويب_ويب_P_انيم_ديكودير_جديد": "webp.WebPAnimDecoder.new",
    "ويب_ويب_P_انيم_ديكودير_خيارات": "webp.WebPAnimDecoderOptions",
    "ويب_ويب_P_انيم_ديكودير_خيارات_جديد": "webp.WebPAnimDecoderOptions.new",
    "ويب_ويب_P_انيم_ديكودير_ديكود_فرام": "webp.WebPAnimDecoder.decode_frame",
    "ويب_ويب_P_انيم_ديكودير_ريسيت": "webp.WebPAnimDecoder.reset",
    "ويب_ويب_P_انيم_ديكودير_فراميس": "webp.WebPAnimDecoder.frames",
    "ويب_ويب_P_انيم_ديكودير_يملك_مور_فراميس": "webp.WebPAnimDecoder.has_more_frames",
    "ويب_ويب_P_انيم_معلومات": "webp.WebPAnimInfo",
    "ويب_ويب_P_انيم_معلومات_جديد": "webp.WebPAnimInfo.new",
    "ويب_ويب_P_انيم_ينكودير": "webp.WebPAnimEncoder",
    "ويب_ويب_P_انيم_ينكودير_اسيمبل": "webp.WebPAnimEncoder.assemble",
    "ويب_ويب_P_انيم_ينكودير_جديد": "webp.WebPAnimEncoder.new",
    "ويب_ويب_P_انيم_ينكودير_خيارات": "webp.WebPAnimEncoderOptions",
    "ويب_ويب_P_انيم_ينكودير_خيارات_جديد": "webp.WebPAnimEncoderOptions.new",
    "ويب_ويب_P_انيم_ينكودير_ينكود_فرام": "webp.WebPAnimEncoder.encode_frame",
    "ويب_ويب_P_بريسيت": "webp.WebPPreset",
    "ويب_ويب_P_بيانات": "webp.WebPData",
    "ويب_ويب_P_بيانات_بوفير": "webp.WebPData.buffer",
    "ويب_ويب_P_بيانات_ديكود": "webp.WebPData.decode",
    "ويب_ويب_P_بيانات_فروم_بوفير": "webp.WebPData.from_buffer",
    "ويب_ويب_P_بيكتور": "webp.WebPPicture",
    "ويب_ويب_P_بيكتور_جديد": "webp.WebPPicture.new",
    "ويب_ويب_P_بيكتور_ساف": "webp.WebPPicture.save",
    "ويب_ويب_P_بيكتور_فروم_بيل": "webp.WebPPicture.from_pil",
    "ويب_ويب_P_بيكتور_فروم_نومبي": "webp.WebPPicture.from_numpy",
    "ويب_ويب_P_بيكتور_ينكود": "webp.WebPPicture.encode",
    "ويب_ويب_P_خطأ": "webp.WebPError",
    "ويب_ويب_P_ديكودير_إعداد": "webp.WebPDecoderConfig",
    "ويب_ويب_P_ديكودير_إعداد_اقرأ_فيتوريس": "webp.WebPDecoderConfig.read_features",
    "ويب_ويب_P_ديكودير_إعداد_جديد": "webp.WebPDecoderConfig.new",
    "ويب_ويب_P_كولور_نمط": "webp.WebPColorMode",
    "ويب_ويب_P_ميموري_وريتير": "webp.WebPMemoryWriter",
    "ويب_ويب_P_ميموري_وريتير_إلى_ويب_بيانات": "webp.WebPMemoryWriter.to_webp_data",
    "ويب_ويب_P_ميموري_وريتير_جديد": "webp.WebPMemoryWriter.new",
    "ويب_يمريد": "webp.imread",
    "ويب_يموريت": "webp.imwrite",
}

WEBP_CONSTS = {
    "ويب_ويب_P_إعداد_افتراضي_كواليتي": "webp.WebPConfig.DEFAULT_QUALITY",
}

IMPORT_MODULES = ['webp']
IMPORT_CHECK = r"(?<![\w.])(?:webp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WEBP_HELP = [
    "# webp - مكتبة webp للغة APL",
]

_WEBP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _webp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WEBP_CONSTS:
        return WEBP_CONSTS[word]
    if word in WEBP_FUNCS:
        return WEBP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WEBP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WEBP_TOKEN.sub(_webp_replace, text)
