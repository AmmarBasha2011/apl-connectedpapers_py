"""مولّد تلقائياً — مكتبة connectedpapers_py لـ APL.

مكتبة connectedpapers للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية connectedpapers، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONNECTEDPAPERS_PY_FUNCS = {
    "كونيكتيدبابيرس_جراف_أساس_بابير": "connectedpapers.graph.BasePaper",
    "كونيكتيدبابيرس_جراف_بابير": "connectedpapers.graph.Paper",
    "كونيكتيدبابيرس_جراف_بابير_اوثور": "connectedpapers.graph.PaperAuthor",
    "كونيكتيدبابيرس_جراف_جراف": "connectedpapers.graph.Graph",
    "كونيكتيدبابيرس_جراف_كومون_اوثور": "connectedpapers.graph.CommonAuthor",
    "كونيكتيدبابيرس_جراف_كومون_ريفيرينك": "connectedpapers.graph.CommonReference",
    "كونيكتيدبابيرس_جراف_كومون_سيتاتيون": "connectedpapers.graph.CommonCitation",
    "كونيكتيدبابيرس_جراف_يكستيرنال_I_دس": "connectedpapers.graph.ExternalIDs",
    "كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_جراف_ريسبونس": "connectedpapers.connected_papers_client.GraphResponse",
    "كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_جراف_ريسبونس_ستاتوسيس": "connectedpapers.connected_papers_client.GraphResponseStatuses",
    "كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_كونيكتيد_بابيرس_كلينت": "connectedpapers.connected_papers_client.ConnectedPapersClient",
    "كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_كونيكتيد_بابيرس_كلينت_جلب_جراف_اسينك": "connectedpapers.connected_papers_client.ConnectedPapersClient.get_graph_async",
    "كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_كونيكتيد_بابيرس_كلينت_جلب_جراف_اسينك_مكرر": "connectedpapers.connected_papers_client.ConnectedPapersClient.get_graph_async_iterator",
    "كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_كونيكتيد_بابيرس_كلينت_جلب_جراف_تزامن": "connectedpapers.connected_papers_client.ConnectedPapersClient.get_graph_sync",
    "كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_كونيكتيد_بابيرس_كلينت_جلب_ريمينينج_وساجيس_اسينك": "connectedpapers.connected_papers_client.ConnectedPapersClient.get_remaining_usages_async",
    "كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_كونيكتيد_بابيرس_كلينت_جلب_ريمينينج_وساجيس_تزامن": "connectedpapers.connected_papers_client.ConnectedPapersClient.get_remaining_usages_sync",
    "كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_كونيكتيد_بابيرس_كلينت_جلب_فري_اكسيس_بابيرس_اسينك": "connectedpapers.connected_papers_client.ConnectedPapersClient.get_free_access_papers_async",
    "كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_كونيكتيد_بابيرس_كلينت_جلب_فري_اكسيس_بابيرس_تزامن": "connectedpapers.connected_papers_client.ConnectedPapersClient.get_free_access_papers_sync",
    "كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_كونيكتيد_بابيرس_كلينت_نيست_اسينسيو": "connectedpapers.connected_papers_client.ConnectedPapersClient.nest_asyncio",
}

CONNECTEDPAPERS_PY_CONSTS = {
    "كونيكتيدبابيرس_كونستس_TEST_TOKEN": "connectedpapers.consts.TEST_TOKEN",
    "كونيكتيدبابيرس_كونستس_اكسيس_TOKEN": "connectedpapers.consts.ACCESS_TOKEN",
    "كونيكتيدبابيرس_كونستس_كونيكتيد_بابيرس_REST_API": "connectedpapers.consts.CONNECTED_PAPERS_REST_API",
    "كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_SLEEP_TIME_AFTER_ERROR": "connectedpapers.connected_papers_client.SLEEP_TIME_AFTER_ERROR",
    "كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_SLEEP_TIME_بيتوين_تشيكس": "connectedpapers.connected_papers_client.SLEEP_TIME_BETWEEN_CHECKS",
    "كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_اكسيس_TOKEN": "connectedpapers.connected_papers_client.ACCESS_TOKEN",
    "كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_كونيكتيد_بابيرس_REST_API": "connectedpapers.connected_papers_client.CONNECTED_PAPERS_REST_API",
}

IMPORT_MODULES = ['connectedpapers', 'connectedpapers.connected_papers_client', 'connectedpapers.consts', 'connectedpapers.graph']
IMPORT_CHECK = r"(?<![\w.])(?:connectedpapers)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONNECTEDPAPERS_PY_HELP = [
    "# connectedpapers_py - مكتبة connectedpapers للغة APL",
]

_CONNECTEDPAPERS_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _connectedpapers_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONNECTEDPAPERS_PY_CONSTS:
        return CONNECTEDPAPERS_PY_CONSTS[word]
    if word in CONNECTEDPAPERS_PY_FUNCS:
        return CONNECTEDPAPERS_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONNECTEDPAPERS_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONNECTEDPAPERS_PY_TOKEN.sub(_connectedpapers_py_replace, text)
