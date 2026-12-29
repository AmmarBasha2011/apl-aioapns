Last updated: 2026-12-04

# مكتبة aioapns للغة APL

مكتبة aioapns للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aioapns`.

## التثبيت

```
عمار مكتبة تحميل aioapns
```

أو من داخل مشروعك:

```apl
استورد aioapns
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aioapns`، فلازم تكون متسطبة:

```
pip install aioapns
```

## الكلمات اللي بتضيفها

**76 عنصراً عربياً** (الدوال: 57، الثوابت: 19).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يوبنس_تسجيل_ضبط_هباك_ديبوجينج` | `aioapns.logging.set_hpack_debugging` | دالة |
| `يوبنس_كلينت_AP_نس` | `aioapns.client.APNs` | دالة |
| `يوبنس_كلينت_AP_نس_سيند_نوتيفيكاتيون` | `aioapns.client.APNs.send_notification` | دالة |
| `يوبنس_كومون_APNS_ريسبونس_CODE` | `aioapns.common.APNS_RESPONSE_CODE` | دالة |
| `يوبنس_كومون_بوش_نوع` | `aioapns.common.PushType` | دالة |
| `يوبنس_كومون_ديناميك_باونديد_سيمافور` | `aioapns.common.DynamicBoundedSemaphore` | دالة |
| `يوبنس_كومون_ديناميك_باونديد_سيمافور_ديستروي` | `aioapns.common.DynamicBoundedSemaphore.destroy` | دالة |
| `يوبنس_كومون_ديناميك_باونديد_سيمافور_ريليس` | `aioapns.common.DynamicBoundedSemaphore.release` | دالة |
| `يوبنس_كومون_نوتيفيكاتيون_ريكويست` | `aioapns.common.NotificationRequest` | دالة |
| `يوبنس_كومون_نوتيفيكاتيون_نتيجة` | `aioapns.common.NotificationResult` | دالة |
| `يوبنس_كونيكتيون_AP_نس_TLS_كلينت_بروتوكول` | `aioapns.connection.APNsTLSClientProtocol` | دالة |
| `يوبنس_كونيكتيون_AP_نس_TLS_كلينت_بروتوكول_أغلق` | `aioapns.connection.APNsTLSClientProtocol.close` | دالة |
| `يوبنس_كونيكتيون_AP_نس_أساس_كلينت_بروتوكول` | `aioapns.connection.APNsBaseClientProtocol` | دالة |
| `يوبنس_كونيكتيون_AP_نس_أساس_كلينت_بروتوكول_أغلق` | `aioapns.connection.APNsBaseClientProtocol.close` | دالة |
| `يوبنس_كونيكتيون_AP_نس_أساس_كلينت_بروتوكول_ريفريش_يناكتيفيتي_تيمير` | `aioapns.connection.APNsBaseClientProtocol.refresh_inactivity_timer` | دالة |
| `يوبنس_كونيكتيون_AP_نس_أساس_كلينت_بروتوكول_سيند_نوتيفيكاتيون` | `aioapns.connection.APNsBaseClientProtocol.send_notification` | دالة |
| `يوبنس_كونيكتيون_AP_نس_أساس_كلينت_بروتوكول_عند_بيانات_ريسيفيد` | `aioapns.connection.APNsBaseClientProtocol.on_data_received` | دالة |
| `يوبنس_كونيكتيون_AP_نس_أساس_كلينت_بروتوكول_عند_ريسبونس_ريسيفيد` | `aioapns.connection.APNsBaseClientProtocol.on_response_received` | دالة |
| `يوبنس_كونيكتيون_AP_نس_أساس_كلينت_بروتوكول_عند_كونيكتيون_تيرميناتيد` | `aioapns.connection.APNsBaseClientProtocol.on_connection_terminated` | دالة |
| `يوبنس_كونيكتيون_AP_نس_أساس_كلينت_بروتوكول_فلوش` | `aioapns.connection.APNsBaseClientProtocol.flush` | دالة |
| `يوبنس_كونيكتيون_AP_نس_أساس_كلينت_بروتوكول_كونيكتيون_لوست` | `aioapns.connection.APNsBaseClientProtocol.connection_lost` | دالة |
| `يوبنس_كونيكتيون_AP_نس_أساس_كلينت_بروتوكول_كونيكتيون_ماد` | `aioapns.connection.APNsBaseClientProtocol.connection_made` | دالة |
| `يوبنس_كونيكتيون_AP_نس_أساس_كونيكتيون_بول` | `aioapns.connection.APNsBaseConnectionPool` | دالة |
| `يوبنس_كونيكتيون_AP_نس_أساس_كونيكتيون_بول_أغلق` | `aioapns.connection.APNsBaseConnectionPool.close` | دالة |
| `يوبنس_كونيكتيون_AP_نس_أساس_كونيكتيون_بول_إنشاء_كونيكتيون` | `aioapns.connection.APNsBaseConnectionPool.create_connection` | دالة |
| `يوبنس_كونيكتيون_AP_نس_أساس_كونيكتيون_بول_اكوير` | `aioapns.connection.APNsBaseConnectionPool.acquire` | دالة |
| `يوبنس_كونيكتيون_AP_نس_أساس_كونيكتيون_بول_تجاهل_كونيكتيون` | `aioapns.connection.APNsBaseConnectionPool.discard_connection` | دالة |
| `يوبنس_كونيكتيون_AP_نس_أساس_كونيكتيون_بول_سيند_نوتيفيكاتيون` | `aioapns.connection.APNsBaseConnectionPool.send_notification` | دالة |
| `يوبنس_كونيكتيون_AP_نس_برودوكتيون_كلينت_بروتوكول` | `aioapns.connection.APNsProductionClientProtocol` | دالة |
| `يوبنس_كونيكتيون_AP_نس_ديفيلوبمينت_كلينت_بروتوكول` | `aioapns.connection.APNsDevelopmentClientProtocol` | دالة |
| `يوبنس_كونيكتيون_AP_نس_سيرت_كونيكتيون_بول` | `aioapns.connection.APNsCertConnectionPool` | دالة |
| `يوبنس_كونيكتيون_AP_نس_سيرت_كونيكتيون_بول_إنشاء_كونيكتيون` | `aioapns.connection.APNsCertConnectionPool.create_connection` | دالة |
| `يوبنس_كونيكتيون_AP_نس_مفتاح_كونيكتيون_بول` | `aioapns.connection.APNsKeyConnectionPool` | دالة |
| `يوبنس_كونيكتيون_AP_نس_مفتاح_كونيكتيون_بول_إنشاء_كونيكتيون` | `aioapns.connection.APNsKeyConnectionPool.create_connection` | دالة |
| `يوبنس_كونيكتيون_H_2_بروتوكول` | `aioapns.connection.H2Protocol` | دالة |
| `يوبنس_كونيكتيون_H_2_بروتوكول_بيانات_ريسيفيد` | `aioapns.connection.H2Protocol.data_received` | دالة |
| `يوبنس_كونيكتيون_H_2_بروتوكول_عند_بيانات_ريسيفيد` | `aioapns.connection.H2Protocol.on_data_received` | دالة |
| `يوبنس_كونيكتيون_H_2_بروتوكول_عند_تدفق_ينديد` | `aioapns.connection.H2Protocol.on_stream_ended` | دالة |
| `يوبنس_كونيكتيون_H_2_بروتوكول_عند_ريسبونس_ريسيفيد` | `aioapns.connection.H2Protocol.on_response_received` | دالة |
| `يوبنس_كونيكتيون_H_2_بروتوكول_عند_ريموت_سيتينجس_تشانجيد` | `aioapns.connection.H2Protocol.on_remote_settings_changed` | دالة |
| `يوبنس_كونيكتيون_H_2_بروتوكول_عند_كونيكتيون_تيرميناتيد` | `aioapns.connection.H2Protocol.on_connection_terminated` | دالة |
| `يوبنس_كونيكتيون_H_2_بروتوكول_فلوش` | `aioapns.connection.H2Protocol.flush` | دالة |
| `يوبنس_كونيكتيون_H_2_بروتوكول_كونيكتيون_ماد` | `aioapns.connection.H2Protocol.connection_made` | دالة |
| `يوبنس_كونيكتيون_JWT_اوثوريزاتيون_هيدير_بروفيدير` | `aioapns.connection.JWTAuthorizationHeaderProvider` | دالة |
| `يوبنس_كونيكتيون_JWT_اوثوريزاتيون_هيدير_بروفيدير_جلب_هيدير` | `aioapns.connection.JWTAuthorizationHeaderProvider.get_header` | دالة |
| `يوبنس_كونيكتيون_اوثوريزاتيون_هيدير_بروفيدير` | `aioapns.connection.AuthorizationHeaderProvider` | دالة |
| `يوبنس_كونيكتيون_اوثوريزاتيون_هيدير_بروفيدير_جلب_هيدير` | `aioapns.connection.AuthorizationHeaderProvider.get_header` | دالة |
| `يوبنس_كونيكتيون_تشانيل_بول` | `aioapns.connection.ChannelPool` | دالة |
| `يوبنس_كونيكتيون_تشانيل_بول_اكوير` | `aioapns.connection.ChannelPool.acquire` | دالة |
| `يوبنس_كونيكتيون_هتب_بروكسي_بروتوكول` | `aioapns.connection.HttpProxyProtocol` | دالة |
| `يوبنس_كونيكتيون_هتب_بروكسي_بروتوكول_إنشاء_ابنس_كونيكتيون` | `aioapns.connection.HttpProxyProtocol.create_apns_connection` | دالة |
| `يوبنس_كونيكتيون_هتب_بروكسي_بروتوكول_بيانات_ريسيفيد` | `aioapns.connection.HttpProxyProtocol.data_received` | دالة |
| `يوبنس_كونيكتيون_هتب_بروكسي_بروتوكول_كونيكتيون_لوست` | `aioapns.connection.HttpProxyProtocol.connection_lost` | دالة |
| `يوبنس_كونيكتيون_هتب_بروكسي_بروتوكول_كونيكتيون_ماد` | `aioapns.connection.HttpProxyProtocol.connection_made` | دالة |
| `يوبنس_يكسيبتيونس_أقصى_محاولات_يكسيديد` | `aioapns.exceptions.MaxAttemptsExceeded` | دالة |
| `يوبنس_يكسيبتيونس_كونيكتيون_خطأ` | `aioapns.exceptions.ConnectionError` | دالة |
| `يوبنس_يكسيبتيونس_كونيكتيون_كلوسيد` | `aioapns.exceptions.ConnectionClosed` | دالة |
| `يوبنس_بريوريتي_HIGH` | `aioapns.PRIORITY_HIGH` | ثابت |
| `يوبنس_بريوريتي_نورمال` | `aioapns.PRIORITY_NORMAL` | ثابت |
| `يوبنس_كومون_APNS_ريسبونس_CODE_BAD_ريكويست` | `aioapns.common.APNS_RESPONSE_CODE.BAD_REQUEST` | ثابت |
| `يوبنس_كومون_APNS_ريسبونس_CODE_GONE` | `aioapns.common.APNS_RESPONSE_CODE.GONE` | ثابت |
| `يوبنس_كومون_APNS_ريسبونس_CODE_TOO_MANY_ريكويستس` | `aioapns.common.APNS_RESPONSE_CODE.TOO_MANY_REQUESTS` | ثابت |
| `يوبنس_كومون_APNS_ريسبونس_CODE_بيلود_TOO_LARGE` | `aioapns.common.APNS_RESPONSE_CODE.PAYLOAD_TOO_LARGE` | ثابت |
| `يوبنس_كومون_APNS_ريسبونس_CODE_سوكسيس` | `aioapns.common.APNS_RESPONSE_CODE.SUCCESS` | ثابت |
| `يوبنس_كومون_APNS_ريسبونس_CODE_سيرفيك_ونافيلابل` | `aioapns.common.APNS_RESPONSE_CODE.SERVICE_UNAVAILABLE` | ثابت |
| `يوبنس_كومون_APNS_ريسبونس_CODE_فوربيدين` | `aioapns.common.APNS_RESPONSE_CODE.FORBIDDEN` | ثابت |
| `يوبنس_كومون_APNS_ريسبونس_CODE_ميثود_NOT_الويد` | `aioapns.common.APNS_RESPONSE_CODE.METHOD_NOT_ALLOWED` | ثابت |
| `يوبنس_كومون_APNS_ريسبونس_CODE_ينتيرنال_سيرفير_ERROR` | `aioapns.common.APNS_RESPONSE_CODE.INTERNAL_SERVER_ERROR` | ثابت |
| `يوبنس_كومون_بريوريتي_HIGH` | `aioapns.common.PRIORITY_HIGH` | ثابت |
| `يوبنس_كومون_بريوريتي_نورمال` | `aioapns.common.PRIORITY_NORMAL` | ثابت |
| `يوبنس_كونيكتيون_AP_نس_TLS_كلينت_بروتوكول_APNS_PORT` | `aioapns.connection.APNsTLSClientProtocol.APNS_PORT` | ثابت |
| `يوبنس_كونيكتيون_AP_نس_أساس_كلينت_بروتوكول_APNS_سيرفير` | `aioapns.connection.APNsBaseClientProtocol.APNS_SERVER` | ثابت |
| `يوبنس_كونيكتيون_AP_نس_أساس_كلينت_بروتوكول_يناكتيفيتي_TIME` | `aioapns.connection.APNsBaseClientProtocol.INACTIVITY_TIME` | ثابت |
| `يوبنس_كونيكتيون_AP_نس_برودوكتيون_كلينت_بروتوكول_APNS_سيرفير` | `aioapns.connection.APNsProductionClientProtocol.APNS_SERVER` | ثابت |
| `يوبنس_كونيكتيون_AP_نس_ديفيلوبمينت_كلينت_بروتوكول_APNS_سيرفير` | `aioapns.connection.APNsDevelopmentClientProtocol.APNS_SERVER` | ثابت |
| `يوبنس_كونيكتيون_JWT_اوثوريزاتيون_هيدير_بروفيدير_TOKEN_TTL` | `aioapns.connection.JWTAuthorizationHeaderProvider.TOKEN_TTL` | ثابت |
