"""مولّد تلقائياً — مكتبة netstealth لـ APL.

مكتبة netstealth للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية netstealth، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NETSTEALTH_FUNCS = {
    "نيتستيلث_جلب_فيرسيون": "netstealth.get_version",
    "نيتستيلث_جلب_معلومات": "netstealth.get_info",
    "نيتستيلث_سيتوب_تسجيل": "netstealth.setup_logging",
    "نيتستيلث_كور_سيسيون_أساس_ستيلث_سيسيون": "netstealth.core.session.BaseStealthSession",
    "نيتستيلث_كور_سيسيون_أساس_ستيلث_سيسيون_اوثينتيكات": "netstealth.core.session.BaseStealthSession.authenticate",
    "نيتستيلث_كور_سيسيون_أساس_ستيلث_سيسيون_جلب_ستاتوس": "netstealth.core.session.BaseStealthSession.get_status",
    "نيتستيلث_كور_سيسيون_أساس_ستيلث_سيسيون_ريجيستير_كومبونينت": "netstealth.core.session.BaseStealthSession.register_component",
    "نيتستيلث_كور_سيسيون_أساس_ستيلث_سيسيون_ضبط_ابي_كلينت": "netstealth.core.session.BaseStealthSession.set_api_client",
    "نيتستيلث_كور_سيسيون_أساس_ستيلث_سيسيون_ضبط_اوث_بروفيدير": "netstealth.core.session.BaseStealthSession.set_auth_provider",
    "نيتستيلث_كور_سيسيون_أساس_ستيلث_سيسيون_ضبط_بروسير": "netstealth.core.session.BaseStealthSession.set_browser",
    "نيتستيلث_كور_سيسيون_أساس_ستيلث_سيسيون_ضبط_بروكسي": "netstealth.core.session.BaseStealthSession.set_proxy",
    "نيتستيلث_كور_سيسيون_أساس_ستيلث_سيسيون_فروم_إعداد": "netstealth.core.session.BaseStealthSession.from_config",
    "نيتستيلث_كور_سيسيون_أساس_ستيلث_سيسيون_كلينوب": "netstealth.core.session.BaseStealthSession.cleanup",
    "نيتستيلث_كور_سيسيون_أساس_ستيلث_سيسيون_هل_هيلثي": "netstealth.core.session.BaseStealthSession.is_healthy",
    "نيتستيلث_كور_سيسيون_أساس_ستيلث_سيسيون_ينيتياليز": "netstealth.core.session.BaseStealthSession.initialize",
    "نيتستيلث_كور_يكسيبتيونس_اوثينتيكاتيون_خطأ": "netstealth.core.exceptions.AuthenticationError",
    "نيتستيلث_كور_يكسيبتيونس_بروسير_خطأ": "netstealth.core.exceptions.BrowserError",
    "نيتستيلث_كور_يكسيبتيونس_بروكسي_خطأ": "netstealth.core.exceptions.ProxyError",
    "نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس": "netstealth.core.exceptions.ErrorCodes",
    "نيتستيلث_كور_يكسيبتيونس_سيسيون_خطأ": "netstealth.core.exceptions.SessionError",
    "نيتستيلث_كور_يكسيبتيونس_فينجيربرينت_خطأ": "netstealth.core.exceptions.FingerprintError",
    "نيتستيلث_كور_يكسيبتيونس_كومبونينت_خطأ": "netstealth.core.exceptions.ComponentError",
    "نيتستيلث_كور_يكسيبتيونس_كونفيجوراتيون_خطأ": "netstealth.core.exceptions.ConfigurationError",
    "نيتستيلث_كور_يكسيبتيونس_نيت_ستيلث_خطأ": "netstealth.core.exceptions.NetStealthError",
    "نيتستيلث_كور_يكسيبتيونس_نيت_ستيلث_خطأ_إلى_قاموس": "netstealth.core.exceptions.NetStealthError.to_dict",
    "نيتستيلث_كور_يكسيبتيونس_نيتورك_خطأ": "netstealth.core.exceptions.NetworkError",
    "نيتستيلث_كور_يكسيبتيونس_هاندل_استثناء": "netstealth.core.exceptions.handle_exception",
    "نيتستيلث_كور_ينتيرفاسيس_API_كلينت": "netstealth.core.interfaces.APIClient",
    "نيتستيلث_كور_ينتيرفاسيس_API_كلينت_ضبط_سيسيون": "netstealth.core.interfaces.APIClient.set_session",
    "نيتستيلث_كور_ينتيرفاسيس_API_كلينت_ماك_ريكويست": "netstealth.core.interfaces.APIClient.make_request",
    "نيتستيلث_كور_ينتيرفاسيس_اوث_بروفيدير": "netstealth.core.interfaces.AuthProvider",
    "نيتستيلث_كور_ينتيرفاسيس_اوث_بروفيدير_اوثينتيكات": "netstealth.core.interfaces.AuthProvider.authenticate",
    "نيتستيلث_كور_ينتيرفاسيس_اوث_بروفيدير_ريفريش_اوث": "netstealth.core.interfaces.AuthProvider.refresh_auth",
    "نيتستيلث_كور_ينتيرفاسيس_اوث_بروفيدير_هل_اوثينتيكاتيد": "netstealth.core.interfaces.AuthProvider.is_authenticated",
    "نيتستيلث_كور_ينتيرفاسيس_بروسير_ينتيرفاك": "netstealth.core.interfaces.BrowserInterface",
    "نيتستيلث_كور_ينتيرفاسيس_بروسير_ينتيرفاك_انتظار_فور_يليمينت": "netstealth.core.interfaces.BrowserInterface.wait_for_element",
    "نيتستيلث_كور_ينتيرفاسيس_بروسير_ينتيرفاك_خذ_سكرينشوت": "netstealth.core.interfaces.BrowserInterface.take_screenshot",
    "نيتستيلث_كور_ينتيرفاسيس_بروسير_ينتيرفاك_نافيجات": "netstealth.core.interfaces.BrowserInterface.navigate",
    "نيتستيلث_كور_ينتيرفاسيس_بروسير_ينتيرفاك_يكسيكوت_سكريبت": "netstealth.core.interfaces.BrowserInterface.execute_script",
    "نيتستيلث_كور_ينتيرفاسيس_بروكسي_ينتيرفاك": "netstealth.core.interfaces.ProxyInterface",
    "نيتستيلث_كور_ينتيرفاسيس_بروكسي_ينتيرفاك_إيقاف": "netstealth.core.interfaces.ProxyInterface.stop",
    "نيتستيلث_كور_ينتيرفاسيس_بروكسي_ينتيرفاك_بدء": "netstealth.core.interfaces.ProxyInterface.start",
    "نيتستيلث_كور_ينتيرفاسيس_بروكسي_ينتيرفاك_جلب_لوكال_بورت": "netstealth.core.interfaces.ProxyInterface.get_local_port",
    "نيتستيلث_كور_ينتيرفاسيس_بروكسي_ينتيرفاك_هل_رونينج": "netstealth.core.interfaces.ProxyInterface.is_running",
    "نيتستيلث_كور_ينتيرفاسيس_ستيلث_كومبونينت": "netstealth.core.interfaces.StealthComponent",
    "نيتستيلث_كور_ينتيرفاسيس_ستيلث_كومبونينت_جلب_ستاتوس": "netstealth.core.interfaces.StealthComponent.get_status",
    "نيتستيلث_كور_ينتيرفاسيس_ستيلث_كومبونينت_كلينوب": "netstealth.core.interfaces.StealthComponent.cleanup",
    "نيتستيلث_كور_ينتيرفاسيس_ستيلث_كومبونينت_ينيتياليز": "netstealth.core.interfaces.StealthComponent.initialize",
    "نيتستيلث_كور_ينتيرفاسيس_فينجيربرينت_ماناجير": "netstealth.core.interfaces.FingerprintManager",
    "نيتستيلث_كور_ينتيرفاسيس_فينجيربرينت_ماناجير_جلب_فينجيربرينت_بيانات": "netstealth.core.interfaces.FingerprintManager.get_fingerprint_data",
    "نيتستيلث_كور_ينتيرفاسيس_فينجيربرينت_ماناجير_فيريفي_كونسيستينسي": "netstealth.core.interfaces.FingerprintManager.verify_consistency",
    "نيتستيلث_كور_ينتيرفاسيس_فينجيربرينت_ماناجير_كابتور": "netstealth.core.interfaces.FingerprintManager.capture",
    "نيتستيلث_كور_ينتيرفاسيس_هومان_بيهافيور_سيمولاتور": "netstealth.core.interfaces.HumanBehaviorSimulator",
    "نيتستيلث_كور_ينتيرفاسيس_هومان_بيهافيور_سيمولاتور_انتظار_ليك_هومان": "netstealth.core.interfaces.HumanBehaviorSimulator.wait_like_human",
    "نيتستيلث_كور_ينتيرفاسيس_هومان_بيهافيور_سيمولاتور_هومان_ليك_تيبينج": "netstealth.core.interfaces.HumanBehaviorSimulator.human_like_typing",
    "نيتستيلث_كور_ينتيرفاسيس_هومان_بيهافيور_سيمولاتور_هومان_ليك_ماوس_موف": "netstealth.core.interfaces.HumanBehaviorSimulator.human_like_mouse_move",
    "نيتستيلث_كومبونينتس_بروسير_ستيلث_بروسير_ماناجير": "netstealth.components.browser.StealthBrowserManager",
    "نيتستيلث_كومبونينتس_بروسير_ستيلث_بروسير_ماناجير_انتظار_فور_يليمينت": "netstealth.components.browser.StealthBrowserManager.wait_for_element",
    "نيتستيلث_كومبونينتس_بروسير_ستيلث_بروسير_ماناجير_جلب_باج_تيتل": "netstealth.components.browser.StealthBrowserManager.get_page_title",
    "نيتستيلث_كومبونينتس_بروسير_ستيلث_بروسير_ماناجير_جلب_ستاتوس": "netstealth.components.browser.StealthBrowserManager.get_status",
    "نيتستيلث_كومبونينتس_بروسير_ستيلث_بروسير_ماناجير_جلب_كورينت_ورل": "netstealth.components.browser.StealthBrowserManager.get_current_url",
    "نيتستيلث_كومبونينتس_بروسير_ستيلث_بروسير_ماناجير_جلب_كونسول_لوجس": "netstealth.components.browser.StealthBrowserManager.get_console_logs",
    "نيتستيلث_كومبونينتس_بروسير_ستيلث_بروسير_ماناجير_خذ_سكرينشوت": "netstealth.components.browser.StealthBrowserManager.take_screenshot",
    "نيتستيلث_كومبونينتس_بروسير_ستيلث_بروسير_ماناجير_كلينوب": "netstealth.components.browser.StealthBrowserManager.cleanup",
    "نيتستيلث_كومبونينتس_بروسير_ستيلث_بروسير_ماناجير_نافيجات": "netstealth.components.browser.StealthBrowserManager.navigate",
    "نيتستيلث_كومبونينتس_بروسير_ستيلث_بروسير_ماناجير_هل_رونينج": "netstealth.components.browser.StealthBrowserManager.is_running",
    "نيتستيلث_كومبونينتس_بروسير_ستيلث_بروسير_ماناجير_يكسيكوت_سكريبت": "netstealth.components.browser.StealthBrowserManager.execute_script",
    "نيتستيلث_كومبونينتس_بروسير_ستيلث_بروسير_ماناجير_ينيتياليز": "netstealth.components.browser.StealthBrowserManager.initialize",
    "نيتستيلث_وتيلس_كسول_يمبورتس_بروسير_ديبيندينسيس": "netstealth.utils.lazy_imports.BrowserDependencies",
    "نيتستيلث_وتيلس_كسول_يمبورتس_بروكسي_ديبيندينسيس": "netstealth.utils.lazy_imports.ProxyDependencies",
    "نيتستيلث_وتيلس_كسول_يمبورتس_برينت_ديبيندينسي_ستاتوس": "netstealth.utils.lazy_imports.print_dependency_status",
    "نيتستيلث_وتيلس_كسول_يمبورتس_تشيك_وبتيونال_ديبيندينسيس": "netstealth.utils.lazy_imports.check_optional_dependencies",
    "نيتستيلث_وتيلس_كسول_يمبورتس_جلب_ميسينج_ديبيندينسيس": "netstealth.utils.lazy_imports.get_missing_dependencies",
    "نيتستيلث_وتيلس_كسول_يمبورتس_فينجيربرينت_ديبيندينسيس": "netstealth.utils.lazy_imports.FingerprintDependencies",
    "نيتستيلث_وتيلس_كسول_يمبورتس_كسول_يمبورت_بروسير_ديبس": "netstealth.utils.lazy_imports.lazy_import_browser_deps",
    "نيتستيلث_وتيلس_كسول_يمبورتس_كسول_يمبورت_بروكسي_ديبس": "netstealth.utils.lazy_imports.lazy_import_proxy_deps",
    "نيتستيلث_وتيلس_كسول_يمبورتس_كسول_يمبورت_خطأ": "netstealth.utils.lazy_imports.LazyImportError",
    "نيتستيلث_وتيلس_كسول_يمبورتس_كسول_يمبورت_فينجيربرينت_ديبس": "netstealth.utils.lazy_imports.lazy_import_fingerprint_deps",
}

NETSTEALTH_CONSTS = {
    "نيتستيلث_افتراضي_USER_AGENT": "netstealth.DEFAULT_USER_AGENT",
    "نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_AUTH_FLOW_فيليد": "netstealth.core.exceptions.ErrorCodes.AUTH_FLOW_FAILED",
    "نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_DNS_ريسولوتيون_فيليد": "netstealth.core.exceptions.ErrorCodes.DNS_RESOLUTION_FAILED",
    "نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_HTTP_ERROR": "netstealth.core.exceptions.ErrorCodes.HTTP_ERROR",
    "نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_PROXY_AUTH_فيليد": "netstealth.core.exceptions.ErrorCodes.PROXY_AUTH_FAILED",
    "نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_PROXY_ستارتوب_فيليد": "netstealth.core.exceptions.ErrorCodes.PROXY_STARTUP_FAILED",
    "نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_PROXY_كونيكتيون_فيليد": "netstealth.core.exceptions.ErrorCodes.PROXY_CONNECTION_FAILED",
    "نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_TOKEN_منتهي": "netstealth.core.exceptions.ErrorCodes.TOKEN_EXPIRED",
    "نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_بروسير_ستارتوب_فيليد": "netstealth.core.exceptions.ErrorCodes.BROWSER_STARTUP_FAILED",
    "نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_بروسير_نافيجاتيون_فيليد": "netstealth.core.exceptions.ErrorCodes.BROWSER_NAVIGATION_FAILED",
    "نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_سكريبت_يكسيكوتيون_فيليد": "netstealth.core.exceptions.ErrorCodes.SCRIPT_EXECUTION_FAILED",
    "نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_سيرتيفيكات_ERROR": "netstealth.core.exceptions.ErrorCodes.CERTIFICATE_ERROR",
    "نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_كونيكتيون_مهلة": "netstealth.core.exceptions.ErrorCodes.CONNECTION_TIMEOUT",
    "نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_ميسينج_إعداد": "netstealth.core.exceptions.ErrorCodes.MISSING_CONFIG",
    "نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_يليمينت_NOT_FOUND": "netstealth.core.exceptions.ErrorCodes.ELEMENT_NOT_FOUND",
    "نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_ينفاليد_إعداد": "netstealth.core.exceptions.ErrorCodes.INVALID_CONFIG",
    "نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_ينفاليد_كريدينتيالس": "netstealth.core.exceptions.ErrorCodes.INVALID_CREDENTIALS",
    "نيتستيلث_كور_يكسيبتيونس_خطأ_كوديس_ينكومباتيبل_إعداد": "netstealth.core.exceptions.ErrorCodes.INCOMPATIBLE_CONFIG",
}

IMPORT_MODULES = ['netstealth', 'netstealth.components.browser', 'netstealth.core.exceptions', 'netstealth.core.interfaces', 'netstealth.core.session', 'netstealth.utils.lazy_imports']
IMPORT_CHECK = r"(?<![\w.])(?:netstealth)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NETSTEALTH_HELP = [
    "# netstealth - مكتبة netstealth للغة APL",
]

_NETSTEALTH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _netstealth_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NETSTEALTH_CONSTS:
        return NETSTEALTH_CONSTS[word]
    if word in NETSTEALTH_FUNCS:
        return NETSTEALTH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NETSTEALTH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NETSTEALTH_TOKEN.sub(_netstealth_replace, text)
