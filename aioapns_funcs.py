"""مولّد تلقائياً — مكتبة aioapns لـ APL.

مكتبة aioapns للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aioapns، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOAPNS_FUNCS = {
    "يوبنس_تسجيل_ضبط_هباك_ديبوجينج": "aioapns.logging.set_hpack_debugging",
    "يوبنس_كلينت_AP_نس": "aioapns.client.APNs",
    "يوبنس_كلينت_AP_نس_سيند_نوتيفيكاتيون": "aioapns.client.APNs.send_notification",
    "يوبنس_كومون_APNS_ريسبونس_CODE": "aioapns.common.APNS_RESPONSE_CODE",
    "يوبنس_كومون_بوش_نوع": "aioapns.common.PushType",
    "يوبنس_كومون_ديناميك_باونديد_سيمافور": "aioapns.common.DynamicBoundedSemaphore",
    "يوبنس_كومون_ديناميك_باونديد_سيمافور_ديستروي": "aioapns.common.DynamicBoundedSemaphore.destroy",
    "يوبنس_كومون_ديناميك_باونديد_سيمافور_ريليس": "aioapns.common.DynamicBoundedSemaphore.release",
    "يوبنس_كومون_نوتيفيكاتيون_ريكويست": "aioapns.common.NotificationRequest",
    "يوبنس_كومون_نوتيفيكاتيون_نتيجة": "aioapns.common.NotificationResult",
    "يوبنس_كونيكتيون_AP_نس_TLS_كلينت_بروتوكول": "aioapns.connection.APNsTLSClientProtocol",
    "يوبنس_كونيكتيون_AP_نس_TLS_كلينت_بروتوكول_أغلق": "aioapns.connection.APNsTLSClientProtocol.close",
    "يوبنس_كونيكتيون_AP_نس_أساس_كلينت_بروتوكول": "aioapns.connection.APNsBaseClientProtocol",
    "يوبنس_كونيكتيون_AP_نس_أساس_كلينت_بروتوكول_أغلق": "aioapns.connection.APNsBaseClientProtocol.close",
    "يوبنس_كونيكتيون_AP_نس_أساس_كلينت_بروتوكول_ريفريش_يناكتيفيتي_تيمير": "aioapns.connection.APNsBaseClientProtocol.refresh_inactivity_timer",
    "يوبنس_كونيكتيون_AP_نس_أساس_كلينت_بروتوكول_سيند_نوتيفيكاتيون": "aioapns.connection.APNsBaseClientProtocol.send_notification",
    "يوبنس_كونيكتيون_AP_نس_أساس_كلينت_بروتوكول_عند_بيانات_ريسيفيد": "aioapns.connection.APNsBaseClientProtocol.on_data_received",
    "يوبنس_كونيكتيون_AP_نس_أساس_كلينت_بروتوكول_عند_ريسبونس_ريسيفيد": "aioapns.connection.APNsBaseClientProtocol.on_response_received",
    "يوبنس_كونيكتيون_AP_نس_أساس_كلينت_بروتوكول_عند_كونيكتيون_تيرميناتيد": "aioapns.connection.APNsBaseClientProtocol.on_connection_terminated",
    "يوبنس_كونيكتيون_AP_نس_أساس_كلينت_بروتوكول_فلوش": "aioapns.connection.APNsBaseClientProtocol.flush",
    "يوبنس_كونيكتيون_AP_نس_أساس_كلينت_بروتوكول_كونيكتيون_لوست": "aioapns.connection.APNsBaseClientProtocol.connection_lost",
    "يوبنس_كونيكتيون_AP_نس_أساس_كلينت_بروتوكول_كونيكتيون_ماد": "aioapns.connection.APNsBaseClientProtocol.connection_made",
    "يوبنس_كونيكتيون_AP_نس_أساس_كونيكتيون_بول": "aioapns.connection.APNsBaseConnectionPool",
    "يوبنس_كونيكتيون_AP_نس_أساس_كونيكتيون_بول_أغلق": "aioapns.connection.APNsBaseConnectionPool.close",
    "يوبنس_كونيكتيون_AP_نس_أساس_كونيكتيون_بول_إنشاء_كونيكتيون": "aioapns.connection.APNsBaseConnectionPool.create_connection",
    "يوبنس_كونيكتيون_AP_نس_أساس_كونيكتيون_بول_اكوير": "aioapns.connection.APNsBaseConnectionPool.acquire",
    "يوبنس_كونيكتيون_AP_نس_أساس_كونيكتيون_بول_تجاهل_كونيكتيون": "aioapns.connection.APNsBaseConnectionPool.discard_connection",
    "يوبنس_كونيكتيون_AP_نس_أساس_كونيكتيون_بول_سيند_نوتيفيكاتيون": "aioapns.connection.APNsBaseConnectionPool.send_notification",
    "يوبنس_كونيكتيون_AP_نس_برودوكتيون_كلينت_بروتوكول": "aioapns.connection.APNsProductionClientProtocol",
    "يوبنس_كونيكتيون_AP_نس_ديفيلوبمينت_كلينت_بروتوكول": "aioapns.connection.APNsDevelopmentClientProtocol",
    "يوبنس_كونيكتيون_AP_نس_سيرت_كونيكتيون_بول": "aioapns.connection.APNsCertConnectionPool",
    "يوبنس_كونيكتيون_AP_نس_سيرت_كونيكتيون_بول_إنشاء_كونيكتيون": "aioapns.connection.APNsCertConnectionPool.create_connection",
    "يوبنس_كونيكتيون_AP_نس_مفتاح_كونيكتيون_بول": "aioapns.connection.APNsKeyConnectionPool",
    "يوبنس_كونيكتيون_AP_نس_مفتاح_كونيكتيون_بول_إنشاء_كونيكتيون": "aioapns.connection.APNsKeyConnectionPool.create_connection",
    "يوبنس_كونيكتيون_H_2_بروتوكول": "aioapns.connection.H2Protocol",
    "يوبنس_كونيكتيون_H_2_بروتوكول_بيانات_ريسيفيد": "aioapns.connection.H2Protocol.data_received",
    "يوبنس_كونيكتيون_H_2_بروتوكول_عند_بيانات_ريسيفيد": "aioapns.connection.H2Protocol.on_data_received",
    "يوبنس_كونيكتيون_H_2_بروتوكول_عند_تدفق_ينديد": "aioapns.connection.H2Protocol.on_stream_ended",
    "يوبنس_كونيكتيون_H_2_بروتوكول_عند_ريسبونس_ريسيفيد": "aioapns.connection.H2Protocol.on_response_received",
    "يوبنس_كونيكتيون_H_2_بروتوكول_عند_ريموت_سيتينجس_تشانجيد": "aioapns.connection.H2Protocol.on_remote_settings_changed",
    "يوبنس_كونيكتيون_H_2_بروتوكول_عند_كونيكتيون_تيرميناتيد": "aioapns.connection.H2Protocol.on_connection_terminated",
    "يوبنس_كونيكتيون_H_2_بروتوكول_فلوش": "aioapns.connection.H2Protocol.flush",
    "يوبنس_كونيكتيون_H_2_بروتوكول_كونيكتيون_ماد": "aioapns.connection.H2Protocol.connection_made",
    "يوبنس_كونيكتيون_JWT_اوثوريزاتيون_هيدير_بروفيدير": "aioapns.connection.JWTAuthorizationHeaderProvider",
    "يوبنس_كونيكتيون_JWT_اوثوريزاتيون_هيدير_بروفيدير_جلب_هيدير": "aioapns.connection.JWTAuthorizationHeaderProvider.get_header",
    "يوبنس_كونيكتيون_اوثوريزاتيون_هيدير_بروفيدير": "aioapns.connection.AuthorizationHeaderProvider",
    "يوبنس_كونيكتيون_اوثوريزاتيون_هيدير_بروفيدير_جلب_هيدير": "aioapns.connection.AuthorizationHeaderProvider.get_header",
    "يوبنس_كونيكتيون_تشانيل_بول": "aioapns.connection.ChannelPool",
    "يوبنس_كونيكتيون_تشانيل_بول_اكوير": "aioapns.connection.ChannelPool.acquire",
    "يوبنس_كونيكتيون_هتب_بروكسي_بروتوكول": "aioapns.connection.HttpProxyProtocol",
    "يوبنس_كونيكتيون_هتب_بروكسي_بروتوكول_إنشاء_ابنس_كونيكتيون": "aioapns.connection.HttpProxyProtocol.create_apns_connection",
    "يوبنس_كونيكتيون_هتب_بروكسي_بروتوكول_بيانات_ريسيفيد": "aioapns.connection.HttpProxyProtocol.data_received",
    "يوبنس_كونيكتيون_هتب_بروكسي_بروتوكول_كونيكتيون_لوست": "aioapns.connection.HttpProxyProtocol.connection_lost",
    "يوبنس_كونيكتيون_هتب_بروكسي_بروتوكول_كونيكتيون_ماد": "aioapns.connection.HttpProxyProtocol.connection_made",
    "يوبنس_يكسيبتيونس_أقصى_محاولات_يكسيديد": "aioapns.exceptions.MaxAttemptsExceeded",
    "يوبنس_يكسيبتيونس_كونيكتيون_خطأ": "aioapns.exceptions.ConnectionError",
    "يوبنس_يكسيبتيونس_كونيكتيون_كلوسيد": "aioapns.exceptions.ConnectionClosed",
}

AIOAPNS_CONSTS = {
    "يوبنس_بريوريتي_HIGH": "aioapns.PRIORITY_HIGH",
    "يوبنس_بريوريتي_نورمال": "aioapns.PRIORITY_NORMAL",
    "يوبنس_كومون_APNS_ريسبونس_CODE_BAD_ريكويست": "aioapns.common.APNS_RESPONSE_CODE.BAD_REQUEST",
    "يوبنس_كومون_APNS_ريسبونس_CODE_GONE": "aioapns.common.APNS_RESPONSE_CODE.GONE",
    "يوبنس_كومون_APNS_ريسبونس_CODE_TOO_MANY_ريكويستس": "aioapns.common.APNS_RESPONSE_CODE.TOO_MANY_REQUESTS",
    "يوبنس_كومون_APNS_ريسبونس_CODE_بيلود_TOO_LARGE": "aioapns.common.APNS_RESPONSE_CODE.PAYLOAD_TOO_LARGE",
    "يوبنس_كومون_APNS_ريسبونس_CODE_سوكسيس": "aioapns.common.APNS_RESPONSE_CODE.SUCCESS",
    "يوبنس_كومون_APNS_ريسبونس_CODE_سيرفيك_ونافيلابل": "aioapns.common.APNS_RESPONSE_CODE.SERVICE_UNAVAILABLE",
    "يوبنس_كومون_APNS_ريسبونس_CODE_فوربيدين": "aioapns.common.APNS_RESPONSE_CODE.FORBIDDEN",
    "يوبنس_كومون_APNS_ريسبونس_CODE_ميثود_NOT_الويد": "aioapns.common.APNS_RESPONSE_CODE.METHOD_NOT_ALLOWED",
    "يوبنس_كومون_APNS_ريسبونس_CODE_ينتيرنال_سيرفير_ERROR": "aioapns.common.APNS_RESPONSE_CODE.INTERNAL_SERVER_ERROR",
    "يوبنس_كومون_بريوريتي_HIGH": "aioapns.common.PRIORITY_HIGH",
    "يوبنس_كومون_بريوريتي_نورمال": "aioapns.common.PRIORITY_NORMAL",
    "يوبنس_كونيكتيون_AP_نس_TLS_كلينت_بروتوكول_APNS_PORT": "aioapns.connection.APNsTLSClientProtocol.APNS_PORT",
    "يوبنس_كونيكتيون_AP_نس_أساس_كلينت_بروتوكول_APNS_سيرفير": "aioapns.connection.APNsBaseClientProtocol.APNS_SERVER",
    "يوبنس_كونيكتيون_AP_نس_أساس_كلينت_بروتوكول_يناكتيفيتي_TIME": "aioapns.connection.APNsBaseClientProtocol.INACTIVITY_TIME",
    "يوبنس_كونيكتيون_AP_نس_برودوكتيون_كلينت_بروتوكول_APNS_سيرفير": "aioapns.connection.APNsProductionClientProtocol.APNS_SERVER",
    "يوبنس_كونيكتيون_AP_نس_ديفيلوبمينت_كلينت_بروتوكول_APNS_سيرفير": "aioapns.connection.APNsDevelopmentClientProtocol.APNS_SERVER",
    "يوبنس_كونيكتيون_JWT_اوثوريزاتيون_هيدير_بروفيدير_TOKEN_TTL": "aioapns.connection.JWTAuthorizationHeaderProvider.TOKEN_TTL",
}

IMPORT_MODULES = ['aioapns', 'aioapns.client', 'aioapns.common', 'aioapns.connection', 'aioapns.exceptions', 'aioapns.logging']
IMPORT_CHECK = r"(?<![\w.])(?:aioapns)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOAPNS_HELP = [
    "# aioapns - مكتبة aioapns للغة APL",
]

_AIOAPNS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aioapns_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOAPNS_CONSTS:
        return AIOAPNS_CONSTS[word]
    if word in AIOAPNS_FUNCS:
        return AIOAPNS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOAPNS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOAPNS_TOKEN.sub(_aioapns_replace, text)
