"""مولّد تلقائياً — مكتبة gemini_sre لـ APL.

مكتبة gemini_sre للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gemini_sre، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GEMINI_SRE_FUNCS = {
    "جيميني_سر_اسينك_كلينت_اسينك_جيميني_SRE_كلينت": "gemini_sre.async_client.AsyncGeminiSREClient",
    "جيميني_سر_اسينك_كلينت_اسينك_جيميني_SRE_كلينت_أغلق": "gemini_sre.async_client.AsyncGeminiSREClient.close",
    "جيميني_سر_بروكسيس_اسينك_تشاتس_اسينك_تشات_بروكسي": "gemini_sre.proxies.async_chats.AsyncChatProxy",
    "جيميني_سر_بروكسيس_اسينك_تشاتس_اسينك_تشات_بروكسي_جلب_هيستوري": "gemini_sre.proxies.async_chats.AsyncChatProxy.get_history",
    "جيميني_سر_بروكسيس_اسينك_تشاتس_اسينك_تشات_بروكسي_سيند_ميساج": "gemini_sre.proxies.async_chats.AsyncChatProxy.send_message",
    "جيميني_سر_بروكسيس_اسينك_تشاتس_اسينك_تشات_بروكسي_سيند_ميساج_تدفق": "gemini_sre.proxies.async_chats.AsyncChatProxy.send_message_stream",
    "جيميني_سر_بروكسيس_اسينك_تشاتس_اسينك_تشاتس_بروكسي": "gemini_sre.proxies.async_chats.AsyncChatsProxy",
    "جيميني_سر_بروكسيس_اسينك_تشاتس_اسينك_تشاتس_بروكسي_إنشاء": "gemini_sre.proxies.async_chats.AsyncChatsProxy.create",
    "جيميني_سر_بروكسيس_اسينك_تونينجس_اسينك_تونينجس_بروكسي": "gemini_sre.proxies.async_tunings.AsyncTuningsProxy",
    "جيميني_سر_بروكسيس_اسينك_تونينجس_اسينك_تونينجس_بروكسي_إنشاء": "gemini_sre.proxies.async_tunings.AsyncTuningsProxy.create",
    "جيميني_سر_بروكسيس_اسينك_تونينجس_اسينك_تونينجس_بروكسي_احذف": "gemini_sre.proxies.async_tunings.AsyncTuningsProxy.delete",
    "جيميني_سر_بروكسيس_اسينك_تونينجس_اسينك_تونينجس_بروكسي_جلب": "gemini_sre.proxies.async_tunings.AsyncTuningsProxy.get",
    "جيميني_سر_بروكسيس_اسينك_تونينجس_اسينك_تونينجس_بروكسي_قائمة": "gemini_sre.proxies.async_tunings.AsyncTuningsProxy.list",
    "جيميني_سر_بروكسيس_اسينك_فيليس_اسينك_فيليس_بروكسي": "gemini_sre.proxies.async_files.AsyncFilesProxy",
    "جيميني_سر_بروكسيس_اسينك_فيليس_اسينك_فيليس_بروكسي_احذف": "gemini_sre.proxies.async_files.AsyncFilesProxy.delete",
    "جيميني_سر_بروكسيس_اسينك_فيليس_اسينك_فيليس_بروكسي_جلب": "gemini_sre.proxies.async_files.AsyncFilesProxy.get",
    "جيميني_سر_بروكسيس_اسينك_فيليس_اسينك_فيليس_بروكسي_دونلود": "gemini_sre.proxies.async_files.AsyncFilesProxy.download",
    "جيميني_سر_بروكسيس_اسينك_فيليس_اسينك_فيليس_بروكسي_قائمة": "gemini_sre.proxies.async_files.AsyncFilesProxy.list",
    "جيميني_سر_بروكسيس_اسينك_فيليس_اسينك_فيليس_بروكسي_وبلود": "gemini_sre.proxies.async_files.AsyncFilesProxy.upload",
    "جيميني_سر_بروكسيس_اسينك_كاتشيس_اسينك_كاتشيس_بروكسي": "gemini_sre.proxies.async_caches.AsyncCachesProxy",
    "جيميني_سر_بروكسيس_اسينك_كاتشيس_اسينك_كاتشيس_بروكسي_إنشاء": "gemini_sre.proxies.async_caches.AsyncCachesProxy.create",
    "جيميني_سر_بروكسيس_اسينك_كاتشيس_اسينك_كاتشيس_بروكسي_احذف": "gemini_sre.proxies.async_caches.AsyncCachesProxy.delete",
    "جيميني_سر_بروكسيس_اسينك_كاتشيس_اسينك_كاتشيس_بروكسي_جلب": "gemini_sre.proxies.async_caches.AsyncCachesProxy.get",
    "جيميني_سر_بروكسيس_اسينك_كاتشيس_اسينك_كاتشيس_بروكسي_حدّث": "gemini_sre.proxies.async_caches.AsyncCachesProxy.update",
    "جيميني_سر_بروكسيس_اسينك_كاتشيس_اسينك_كاتشيس_بروكسي_قائمة": "gemini_sre.proxies.async_caches.AsyncCachesProxy.list",
    "جيميني_سر_بروكسيس_اسينك_موديلس_اسينك_موديلس_بروكسي": "gemini_sre.proxies.async_models.AsyncModelsProxy",
    "جيميني_سر_بروكسيس_اسينك_موديلس_اسينك_موديلس_بروكسي_جلب": "gemini_sre.proxies.async_models.AsyncModelsProxy.get",
    "جيميني_سر_بروكسيس_اسينك_موديلس_اسينك_موديلس_بروكسي_جينيرات_كونتينت": "gemini_sre.proxies.async_models.AsyncModelsProxy.generate_content",
    "جيميني_سر_بروكسيس_اسينك_موديلس_اسينك_موديلس_بروكسي_جينيرات_كونتينت_تدفق": "gemini_sre.proxies.async_models.AsyncModelsProxy.generate_content_stream",
    "جيميني_سر_بروكسيس_اسينك_موديلس_اسينك_موديلس_بروكسي_عدد_توكينس": "gemini_sre.proxies.async_models.AsyncModelsProxy.count_tokens",
    "جيميني_سر_بروكسيس_اسينك_موديلس_اسينك_موديلس_بروكسي_قائمة": "gemini_sre.proxies.async_models.AsyncModelsProxy.list",
    "جيميني_سر_بروكسيس_اسينك_موديلس_اسينك_موديلس_بروكسي_يمبيد_كونتينت": "gemini_sre.proxies.async_models.AsyncModelsProxy.embed_content",
    "جيميني_سر_بروكسيس_اسينك_وبيراتيونس_اسينك_وبيراتيونس_بروكسي": "gemini_sre.proxies.async_operations.AsyncOperationsProxy",
    "جيميني_سر_بروكسيس_اسينك_وبيراتيونس_اسينك_وبيراتيونس_بروكسي_احذف": "gemini_sre.proxies.async_operations.AsyncOperationsProxy.delete",
    "جيميني_سر_بروكسيس_اسينك_وبيراتيونس_اسينك_وبيراتيونس_بروكسي_جلب": "gemini_sre.proxies.async_operations.AsyncOperationsProxy.get",
    "جيميني_سر_بروكسيس_اسينك_وبيراتيونس_اسينك_وبيراتيونس_بروكسي_قائمة": "gemini_sre.proxies.async_operations.AsyncOperationsProxy.list",
    "جيميني_سر_بروكسيس_اسينك_وبيراتيونس_اسينك_وبيراتيونس_بروكسي_كانسيل": "gemini_sre.proxies.async_operations.AsyncOperationsProxy.cancel",
    "جيميني_سر_بروكسيس_تشاتس_تشات_بروكسي": "gemini_sre.proxies.chats.ChatProxy",
    "جيميني_سر_بروكسيس_تشاتس_تشات_بروكسي_جلب_هيستوري": "gemini_sre.proxies.chats.ChatProxy.get_history",
    "جيميني_سر_بروكسيس_تشاتس_تشات_بروكسي_سيند_ميساج": "gemini_sre.proxies.chats.ChatProxy.send_message",
    "جيميني_سر_بروكسيس_تشاتس_تشات_بروكسي_سيند_ميساج_تدفق": "gemini_sre.proxies.chats.ChatProxy.send_message_stream",
    "جيميني_سر_بروكسيس_تشاتس_تشاتس_بروكسي": "gemini_sre.proxies.chats.ChatsProxy",
    "جيميني_سر_بروكسيس_تشاتس_تشاتس_بروكسي_إنشاء": "gemini_sre.proxies.chats.ChatsProxy.create",
    "جيميني_سر_بروكسيس_تونينجس_تونينجس_بروكسي": "gemini_sre.proxies.tunings.TuningsProxy",
    "جيميني_سر_بروكسيس_فيليس_فيليس_بروكسي": "gemini_sre.proxies.files.FilesProxy",
    "جيميني_سر_بروكسيس_فيليس_فيليس_بروكسي_احذف": "gemini_sre.proxies.files.FilesProxy.delete",
    "جيميني_سر_بروكسيس_فيليس_فيليس_بروكسي_جلب": "gemini_sre.proxies.files.FilesProxy.get",
    "جيميني_سر_بروكسيس_فيليس_فيليس_بروكسي_قائمة": "gemini_sre.proxies.files.FilesProxy.list",
    "جيميني_سر_بروكسيس_فيليس_فيليس_بروكسي_وبلود": "gemini_sre.proxies.files.FilesProxy.upload",
    "جيميني_سر_بروكسيس_كاتشيس_كاتشيس_بروكسي": "gemini_sre.proxies.caches.CachesProxy",
    "جيميني_سر_بروكسيس_موديلس_موديلس_بروكسي": "gemini_sre.proxies.models.ModelsProxy",
    "جيميني_سر_بروكسيس_موديلس_موديلس_بروكسي_جلب": "gemini_sre.proxies.models.ModelsProxy.get",
    "جيميني_سر_بروكسيس_موديلس_موديلس_بروكسي_جينيرات_كونتينت": "gemini_sre.proxies.models.ModelsProxy.generate_content",
    "جيميني_سر_بروكسيس_موديلس_موديلس_بروكسي_جينيرات_كونتينت_تدفق": "gemini_sre.proxies.models.ModelsProxy.generate_content_stream",
    "جيميني_سر_بروكسيس_موديلس_موديلس_بروكسي_عدد_توكينس": "gemini_sre.proxies.models.ModelsProxy.count_tokens",
    "جيميني_سر_بروكسيس_موديلس_موديلس_بروكسي_قائمة": "gemini_sre.proxies.models.ModelsProxy.list",
    "جيميني_سر_بروكسيس_وبيراتيونس_وبيراتيونس_بروكسي": "gemini_sre.proxies.operations.OperationsProxy",
    "جيميني_سر_كلينت_جيميني_SRE_كلينت": "gemini_sre.client.GeminiSREClient",
    "جيميني_سر_كور_إعادة_محاولة_إعادة_محاولة_إعداد": "gemini_sre.core.retry.RetryConfig",
    "جيميني_سر_كور_إعادة_محاولة_إعادة_محاولة_إعداد_جلب_إعداد": "gemini_sre.core.retry.RetryConfig.get_config",
    "جيميني_سر_كور_تسجيل_ستروكتوريد_لوجير": "gemini_sre.core.logging.StructuredLogger",
    "جيميني_سر_كور_تسجيل_ستروكتوريد_لوجير_خطأ": "gemini_sre.core.logging.StructuredLogger.error",
    "جيميني_سر_كور_تسجيل_ستروكتوريد_لوجير_ديبوج": "gemini_sre.core.logging.StructuredLogger.debug",
    "جيميني_سر_كور_تسجيل_ستروكتوريد_لوجير_معلومات": "gemini_sre.core.logging.StructuredLogger.info",
    "جيميني_سر_كور_تسجيل_ستروكتوريد_لوجير_وارنينج": "gemini_sre.core.logging.StructuredLogger.warning",
    "جيميني_سر_كور_ديدوبليكاتيون_ديدوبليكاتيون_ذاكرة_مؤقتة": "gemini_sre.core.deduplication.DeduplicationCache",
    "جيميني_سر_كور_ديدوبليكاتيون_ديدوبليكاتيون_ذاكرة_مؤقتة_امسح": "gemini_sre.core.deduplication.DeduplicationCache.clear",
    "جيميني_سر_كور_ديدوبليكاتيون_ديدوبليكاتيون_ذاكرة_مؤقتة_جلب_إحصاءات": "gemini_sre.core.deduplication.DeduplicationCache.get_stats",
    "جيميني_سر_كور_ديدوبليكاتيون_ديدوبليكاتيون_ذاكرة_مؤقتة_جلب_ور_إنشاء": "gemini_sre.core.deduplication.DeduplicationCache.get_or_create",
    "جيميني_سر_كور_ديدوبليكاتيون_ديدوبليكاتيون_ذاكرة_مؤقتة_ينفاليدات": "gemini_sre.core.deduplication.DeduplicationCache.invalidate",
    "جيميني_سر_كور_ستريمينج_ستريمينج_هاندلير": "gemini_sre.core.streaming.StreamingHandler",
    "جيميني_سر_كور_سيركويت_بريكير_سيركويت_بريكير": "gemini_sre.core.circuit_breaker.CircuitBreaker",
    "جيميني_سر_كور_سيركويت_بريكير_سيركويت_بريكير_جلب_إحصاءات": "gemini_sre.core.circuit_breaker.CircuitBreaker.get_stats",
    "جيميني_سر_كور_سيركويت_بريكير_سيركويت_بريكير_جلب_افيلابل_ريجيونس": "gemini_sre.core.circuit_breaker.CircuitBreaker.get_available_regions",
    "جيميني_سر_كور_سيركويت_بريكير_سيركويت_بريكير_جلب_حالة": "gemini_sre.core.circuit_breaker.CircuitBreaker.get_state",
    "جيميني_سر_كور_سيركويت_بريكير_سيركويت_بريكير_ريكورد_سوكسيس": "gemini_sre.core.circuit_breaker.CircuitBreaker.record_success",
    "جيميني_سر_كور_سيركويت_بريكير_سيركويت_بريكير_ريكورد_فيلور": "gemini_sre.core.circuit_breaker.CircuitBreaker.record_failure",
    "جيميني_سر_كور_سيركويت_بريكير_سيركويت_بريكير_هل_افيلابل": "gemini_sre.core.circuit_breaker.CircuitBreaker.is_available",
    "جيميني_سر_كور_سيركويت_بريكير_سيركويت_حالة": "gemini_sre.core.circuit_breaker.CircuitState",
    "جيميني_سر_كور_مونيتورينج_مونيتورينج_كلينت": "gemini_sre.core.monitoring.MonitoringClient",
    "جيميني_سر_كور_مونيتورينج_مونيتورينج_كلينت_ريكورد_سوكسيس": "gemini_sre.core.monitoring.MonitoringClient.record_success",
    "جيميني_سر_كور_مونيتورينج_مونيتورينج_كلينت_ريكورد_فيلور": "gemini_sre.core.monitoring.MonitoringClient.record_failure",
}

GEMINI_SRE_CONSTS = {
}

IMPORT_MODULES = ['gemini_sre', 'gemini_sre.async_client', 'gemini_sre.client', 'gemini_sre.core.circuit_breaker', 'gemini_sre.core.deduplication', 'gemini_sre.core.logging', 'gemini_sre.core.monitoring', 'gemini_sre.core.retry', 'gemini_sre.core.streaming', 'gemini_sre.proxies.async_caches', 'gemini_sre.proxies.async_chats', 'gemini_sre.proxies.async_files', 'gemini_sre.proxies.async_models', 'gemini_sre.proxies.async_operations', 'gemini_sre.proxies.async_tunings', 'gemini_sre.proxies.caches', 'gemini_sre.proxies.chats', 'gemini_sre.proxies.files', 'gemini_sre.proxies.models', 'gemini_sre.proxies.operations', 'gemini_sre.proxies.tunings']
IMPORT_CHECK = r"(?<![\w.])(?:gemini_sre)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GEMINI_SRE_HELP = [
    "# gemini_sre - مكتبة gemini_sre للغة APL",
]

_GEMINI_SRE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gemini_sre_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GEMINI_SRE_CONSTS:
        return GEMINI_SRE_CONSTS[word]
    if word in GEMINI_SRE_FUNCS:
        return GEMINI_SRE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GEMINI_SRE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GEMINI_SRE_TOKEN.sub(_gemini_sre_replace, text)
