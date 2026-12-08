# مكتبة netstealth للغة APL

مكتبة netstealth للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `netstealth`.

## التثبيت

```
عمار مكتبة تحميل netstealth
```

أو من داخل مشروعك:

```apl
استورد netstealth
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `netstealth`، فلازم تكون متسطبة:

```
pip install netstealth
```

## الكلمات اللي بتضيفها

**96 عنصراً عربياً** (الدوال: 78، الثوابت: 18).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نيتستيلث_جلب_فيرسيون` | `netstealth.get_version` | دالة |
| `نيتستيلث_جلب_معلومات` | `netstealth.get_info` | دالة |
| `نيتستيلث_سيتوب_تسجيل` | `netstealth.setup_logging` | دالة |
| `نيتستيلث_كور_سيسيون_أساس_ستيلث_سيسيون` | `netstealth.core.session.BaseStealthSession` | دالة |
| `نيتستيلث_كور_سيسيون_أساس_ستيلث_سيسيون_اوثينتيكات` | `netstealth.core.session.BaseStealthSession.authenticate` | دالة |
| `نيتستيلث_كور_سيسيون_أساس_ستيلث_سيسيون_جلب_ستاتوس` | `netstealth.core.session.BaseStealthSession.get_status` | دالة |
| `نيتستيلث_كور_سيسيون_أساس_ستيلث_سيسيون_ريجيستير_كومبونينت` | `netstealth.core.session.BaseStealthSession.register_component` | دالة |
| `نيتستيلث_كور_سيسيون_أساس_ستيلث_سيسيون_ضبط_ابي_كلينت` | `netstealth.core.session.BaseStealthSession.set_api_client` | دالة |
| `نيتستيلث_كور_سيسيون_أساس_ستيلث_سيسيون_ضبط_اوث_بروفيدير` | `netstealth.core.session.BaseStealthSession.set_auth_provider` | دالة |
| `نيتستيلث_كور_سيسيون_أساس_ستيلث_سيسيون_ضبط_بروسير` | `netstealth.core.session.BaseStealthSession.set_browser` | دالة |
| `نيتستيلث_كور_سيسيون_أساس_ستيلث_سيسيون_ضبط_بروكسي` | `netstealth.core.session.BaseStealthSession.set_proxy` | دالة |
| `نيتستيلث_كور_سيسيون_أساس_ستيلث_سيسيون_فروم_إعداد` | `netstealth.core.session.BaseStealthSession.from_config` | دالة |
| `نيتستيلث_كور_سيسيون_أساس_ستيلث_سيسيون_كلينوب` | `netstealth.core.session.BaseStealthSession.cleanup` | دالة |
| `نيتستيلث_كور_سيسيون_أساس_ستيلث_سيسيون_هل_هيلثي` | `netstealth.core.session.BaseStealthSession.is_healthy` | دالة |
| `نيتستيلث_كور_سيسيون_أساس_ستيلث_سيسيون_ينيتياليز` | `netstealth.core.session.BaseStealthSession.initialize` | دالة |
| `نيتستيلث_كور_يكسيبتيونس_اوثينتيكاتيون_خطأ` | `netstealth.core.exceptions.AuthenticationError` | دالة |
| `نيتستيلث_كور_يكسيبتيونس_بروسير_خطأ` | `netstealth.core.exceptions.BrowserError` | دالة |
| `نيتستيلث_كور_يكسيبتيونس_بروكسي_خطأ` | `netstealth.core.exceptions.ProxyError` | دالة |
| `نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس` | `netstealth.core.exceptions.ErrorCodes` | دالة |
| `نيتستيلث_كور_يكسيبتيونس_سيسيون_خطأ` | `netstealth.core.exceptions.SessionError` | دالة |
| `نيتستيلث_كور_يكسيبتيونس_فينجيربرينت_خطأ` | `netstealth.core.exceptions.FingerprintError` | دالة |
| `نيتستيلث_كور_يكسيبتيونس_كومبونينت_خطأ` | `netstealth.core.exceptions.ComponentError` | دالة |
| `نيتستيلث_كور_يكسيبتيونس_كونفيجوراتيون_خطأ` | `netstealth.core.exceptions.ConfigurationError` | دالة |
| `نيتستيلث_كور_يكسيبتيونس_نيت_ستيلث_خطأ` | `netstealth.core.exceptions.NetStealthError` | دالة |
| `نيتستيلث_كور_يكسيبتيونس_نيت_ستيلث_خطأ_إلى_قاموس` | `netstealth.core.exceptions.NetStealthError.to_dict` | دالة |
| `نيتستيلث_كور_يكسيبتيونس_نيتورك_خطأ` | `netstealth.core.exceptions.NetworkError` | دالة |
| `نيتستيلث_كور_يكسيبتيونس_هاندل_استثناء` | `netstealth.core.exceptions.handle_exception` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_API_كلينت` | `netstealth.core.interfaces.APIClient` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_API_كلينت_ضبط_سيسيون` | `netstealth.core.interfaces.APIClient.set_session` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_API_كلينت_ماك_ريكويست` | `netstealth.core.interfaces.APIClient.make_request` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_اوث_بروفيدير` | `netstealth.core.interfaces.AuthProvider` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_اوث_بروفيدير_اوثينتيكات` | `netstealth.core.interfaces.AuthProvider.authenticate` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_اوث_بروفيدير_ريفريش_اوث` | `netstealth.core.interfaces.AuthProvider.refresh_auth` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_اوث_بروفيدير_هل_اوثينتيكاتيد` | `netstealth.core.interfaces.AuthProvider.is_authenticated` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_بروسير_ينتيرفاك` | `netstealth.core.interfaces.BrowserInterface` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_بروسير_ينتيرفاك_انتظار_فور_يليمينت` | `netstealth.core.interfaces.BrowserInterface.wait_for_element` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_بروسير_ينتيرفاك_خذ_سكرينشوت` | `netstealth.core.interfaces.BrowserInterface.take_screenshot` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_بروسير_ينتيرفاك_نافيجات` | `netstealth.core.interfaces.BrowserInterface.navigate` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_بروسير_ينتيرفاك_يكسيكوت_سكريبت` | `netstealth.core.interfaces.BrowserInterface.execute_script` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_بروكسي_ينتيرفاك` | `netstealth.core.interfaces.ProxyInterface` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_بروكسي_ينتيرفاك_إيقاف` | `netstealth.core.interfaces.ProxyInterface.stop` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_بروكسي_ينتيرفاك_بدء` | `netstealth.core.interfaces.ProxyInterface.start` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_بروكسي_ينتيرفاك_جلب_لوكال_بورت` | `netstealth.core.interfaces.ProxyInterface.get_local_port` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_بروكسي_ينتيرفاك_هل_رونينج` | `netstealth.core.interfaces.ProxyInterface.is_running` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_ستيلث_كومبونينت` | `netstealth.core.interfaces.StealthComponent` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_ستيلث_كومبونينت_جلب_ستاتوس` | `netstealth.core.interfaces.StealthComponent.get_status` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_ستيلث_كومبونينت_كلينوب` | `netstealth.core.interfaces.StealthComponent.cleanup` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_ستيلث_كومبونينت_ينيتياليز` | `netstealth.core.interfaces.StealthComponent.initialize` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_فينجيربرينت_ماناجير` | `netstealth.core.interfaces.FingerprintManager` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_فينجيربرينت_ماناجير_جلب_فينجيربرينت_بيانات` | `netstealth.core.interfaces.FingerprintManager.get_fingerprint_data` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_فينجيربرينت_ماناجير_فيريفي_كونسيستينسي` | `netstealth.core.interfaces.FingerprintManager.verify_consistency` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_فينجيربرينت_ماناجير_كابتور` | `netstealth.core.interfaces.FingerprintManager.capture` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_هومان_بيهافيور_سيمولاتور` | `netstealth.core.interfaces.HumanBehaviorSimulator` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_هومان_بيهافيور_سيمولاتور_انتظار_ليك_هومان` | `netstealth.core.interfaces.HumanBehaviorSimulator.wait_like_human` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_هومان_بيهافيور_سيمولاتور_هومان_ليك_تيبينج` | `netstealth.core.interfaces.HumanBehaviorSimulator.human_like_typing` | دالة |
| `نيتستيلث_كور_ينتيرفاسيس_هومان_بيهافيور_سيمولاتور_هومان_ليك_ماوس_موف` | `netstealth.core.interfaces.HumanBehaviorSimulator.human_like_mouse_move` | دالة |
| `نيتستيلث_كومبونينتس_بروسير_ستيلث_بروسير_ماناجير` | `netstealth.components.browser.StealthBrowserManager` | دالة |
| `نيتستيلث_كومبونينتس_بروسير_ستيلث_بروسير_ماناجير_انتظار_فور_يليمينت` | `netstealth.components.browser.StealthBrowserManager.wait_for_element` | دالة |
| `نيتستيلث_كومبونينتس_بروسير_ستيلث_بروسير_ماناجير_جلب_باج_تيتل` | `netstealth.components.browser.StealthBrowserManager.get_page_title` | دالة |
| `نيتستيلث_كومبونينتس_بروسير_ستيلث_بروسير_ماناجير_جلب_ستاتوس` | `netstealth.components.browser.StealthBrowserManager.get_status` | دالة |
| `نيتستيلث_كومبونينتس_بروسير_ستيلث_بروسير_ماناجير_جلب_كورينت_ورل` | `netstealth.components.browser.StealthBrowserManager.get_current_url` | دالة |
| `نيتستيلث_كومبونينتس_بروسير_ستيلث_بروسير_ماناجير_جلب_كونسول_لوجس` | `netstealth.components.browser.StealthBrowserManager.get_console_logs` | دالة |
| `نيتستيلث_كومبونينتس_بروسير_ستيلث_بروسير_ماناجير_خذ_سكرينشوت` | `netstealth.components.browser.StealthBrowserManager.take_screenshot` | دالة |
| `نيتستيلث_كومبونينتس_بروسير_ستيلث_بروسير_ماناجير_كلينوب` | `netstealth.components.browser.StealthBrowserManager.cleanup` | دالة |
| `نيتستيلث_كومبونينتس_بروسير_ستيلث_بروسير_ماناجير_نافيجات` | `netstealth.components.browser.StealthBrowserManager.navigate` | دالة |
| `نيتستيلث_كومبونينتس_بروسير_ستيلث_بروسير_ماناجير_هل_رونينج` | `netstealth.components.browser.StealthBrowserManager.is_running` | دالة |
| `نيتستيلث_كومبونينتس_بروسير_ستيلث_بروسير_ماناجير_يكسيكوت_سكريبت` | `netstealth.components.browser.StealthBrowserManager.execute_script` | دالة |
| `نيتستيلث_كومبونينتس_بروسير_ستيلث_بروسير_ماناجير_ينيتياليز` | `netstealth.components.browser.StealthBrowserManager.initialize` | دالة |
| `نيتستيلث_وتيلس_كسول_يمبورتس_بروسير_ديبيندينسيس` | `netstealth.utils.lazy_imports.BrowserDependencies` | دالة |
| `نيتستيلث_وتيلس_كسول_يمبورتس_بروكسي_ديبيندينسيس` | `netstealth.utils.lazy_imports.ProxyDependencies` | دالة |
| `نيتستيلث_وتيلس_كسول_يمبورتس_برينت_ديبيندينسي_ستاتوس` | `netstealth.utils.lazy_imports.print_dependency_status` | دالة |
| `نيتستيلث_وتيلس_كسول_يمبورتس_تشيك_وبتيونال_ديبيندينسيس` | `netstealth.utils.lazy_imports.check_optional_dependencies` | دالة |
| `نيتستيلث_وتيلس_كسول_يمبورتس_جلب_ميسينج_ديبيندينسيس` | `netstealth.utils.lazy_imports.get_missing_dependencies` | دالة |
| `نيتستيلث_وتيلس_كسول_يمبورتس_فينجيربرينت_ديبيندينسيس` | `netstealth.utils.lazy_imports.FingerprintDependencies` | دالة |
| `نيتستيلث_وتيلس_كسول_يمبورتس_كسول_يمبورت_بروسير_ديبس` | `netstealth.utils.lazy_imports.lazy_import_browser_deps` | دالة |
| `نيتستيلث_وتيلس_كسول_يمبورتس_كسول_يمبورت_بروكسي_ديبس` | `netstealth.utils.lazy_imports.lazy_import_proxy_deps` | دالة |
| `نيتستيلث_وتيلس_كسول_يمبورتس_كسول_يمبورت_خطأ` | `netstealth.utils.lazy_imports.LazyImportError` | دالة |
| `نيتستيلث_وتيلس_كسول_يمبورتس_كسول_يمبورت_فينجيربرينت_ديبس` | `netstealth.utils.lazy_imports.lazy_import_fingerprint_deps` | دالة |
| `نيتستيلث_افتراضي_USER_AGENT` | `netstealth.DEFAULT_USER_AGENT` | ثابت |
| `نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_AUTH_FLOW_فيليد` | `netstealth.core.exceptions.ErrorCodes.AUTH_FLOW_FAILED` | ثابت |
| `نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_DNS_ريسولوتيون_فيليد` | `netstealth.core.exceptions.ErrorCodes.DNS_RESOLUTION_FAILED` | ثابت |
| `نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_HTTP_ERROR` | `netstealth.core.exceptions.ErrorCodes.HTTP_ERROR` | ثابت |
| `نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_PROXY_AUTH_فيليد` | `netstealth.core.exceptions.ErrorCodes.PROXY_AUTH_FAILED` | ثابت |
| `نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_PROXY_ستارتوب_فيليد` | `netstealth.core.exceptions.ErrorCodes.PROXY_STARTUP_FAILED` | ثابت |
| `نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_PROXY_كونيكتيون_فيليد` | `netstealth.core.exceptions.ErrorCodes.PROXY_CONNECTION_FAILED` | ثابت |
| `نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_TOKEN_منتهي` | `netstealth.core.exceptions.ErrorCodes.TOKEN_EXPIRED` | ثابت |
| `نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_بروسير_ستارتوب_فيليد` | `netstealth.core.exceptions.ErrorCodes.BROWSER_STARTUP_FAILED` | ثابت |
| `نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_بروسير_نافيجاتيون_فيليد` | `netstealth.core.exceptions.ErrorCodes.BROWSER_NAVIGATION_FAILED` | ثابت |
| `نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_سكريبت_يكسيكوتيون_فيليد` | `netstealth.core.exceptions.ErrorCodes.SCRIPT_EXECUTION_FAILED` | ثابت |
| `نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_سيرتيفيكات_ERROR` | `netstealth.core.exceptions.ErrorCodes.CERTIFICATE_ERROR` | ثابت |
| `نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_كونيكتيون_مهلة` | `netstealth.core.exceptions.ErrorCodes.CONNECTION_TIMEOUT` | ثابت |
| `نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_ميسينج_إعداد` | `netstealth.core.exceptions.ErrorCodes.MISSING_CONFIG` | ثابت |
| `نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_يليمينت_NOT_FOUND` | `netstealth.core.exceptions.ErrorCodes.ELEMENT_NOT_FOUND` | ثابت |
| `نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_ينفاليد_إعداد` | `netstealth.core.exceptions.ErrorCodes.INVALID_CONFIG` | ثابت |
| `نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_ينفاليد_كريدينتيالس` | `netstealth.core.exceptions.ErrorCodes.INVALID_CREDENTIALS` | ثابت |
| `نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_ينكومباتيبل_إعداد` | `netstealth.core.exceptions.ErrorCodes.INCOMPATIBLE_CONFIG` | ثابت |
