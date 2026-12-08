"""مولّد تلقائياً — مكتبة iflow_mcp_apvlv_davinci_resolve_mcp لـ APL.

مكتبة resolve_mcp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية resolve_mcp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IFLOW_MCP_APVLV_DAVINCI_RESOLVE_MCP_FUNCS = {
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API": "resolve_mcp.resolve_api.ResolveAPI",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_أضف_سوب_فولدير": "resolve_mcp.resolve_api.ResolveAPI.add_sub_folder",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_أضف_عناصر_إلى_ميديا_بول": "resolve_mcp.resolve_api.ResolveAPI.add_items_to_media_pool",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_ألحق_إلى_تيميلين": "resolve_mcp.resolve_api.ResolveAPI.append_to_timeline",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_إنشاء_بروجيكت": "resolve_mcp.resolve_api.ResolveAPI.create_project",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_إنشاء_تيميلين": "resolve_mcp.resolve_api.ResolveAPI.create_timeline",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_إنشاء_تيميلين_فروم_كليبس": "resolve_mcp.resolve_api.ResolveAPI.create_timeline_from_clips",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_إنشاء_فوسيون_نود": "resolve_mcp.resolve_api.ResolveAPI.create_fusion_node",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_افتح_باج": "resolve_mcp.resolve_api.ResolveAPI.open_page",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_جلب_بروجيكت_اسم": "resolve_mcp.resolve_api.ResolveAPI.get_project_name",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_جلب_بروجيكت_ماناجير": "resolve_mcp.resolve_api.ResolveAPI.get_project_manager",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_جلب_تيميلين_حسب_فهرس": "resolve_mcp.resolve_api.ResolveAPI.get_timeline_by_index",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_جلب_تيميلين_عدد": "resolve_mcp.resolve_api.ResolveAPI.get_timeline_count",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_جلب_روت_فولدير": "resolve_mcp.resolve_api.ResolveAPI.get_root_folder",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_جلب_سوب_فولديرس": "resolve_mcp.resolve_api.ResolveAPI.get_sub_folders",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_جلب_فوسيون": "resolve_mcp.resolve_api.ResolveAPI.get_fusion",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_جلب_فولدير_اسم": "resolve_mcp.resolve_api.ResolveAPI.get_folder_name",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_جلب_فولدير_سوب_فولديرس": "resolve_mcp.resolve_api.ResolveAPI.get_folder_sub_folders",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_جلب_فولدير_كليبس": "resolve_mcp.resolve_api.ResolveAPI.get_folder_clips",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_جلب_فيليس": "resolve_mcp.resolve_api.ResolveAPI.get_files",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_جلب_كورينت_بروجيكت": "resolve_mcp.resolve_api.ResolveAPI.get_current_project",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_جلب_كورينت_تيميلين": "resolve_mcp.resolve_api.ResolveAPI.get_current_timeline",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_جلب_كورينت_فولدير": "resolve_mcp.resolve_api.ResolveAPI.get_current_folder",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_جلب_كورينت_كومب": "resolve_mcp.resolve_api.ResolveAPI.get_current_comp",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_جلب_ماونتيد_فولوميس": "resolve_mcp.resolve_api.ResolveAPI.get_mounted_volumes",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_جلب_ميديا_بول": "resolve_mcp.resolve_api.ResolveAPI.get_media_pool",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_جلب_ميديا_ستوراج": "resolve_mcp.resolve_api.ResolveAPI.get_media_storage",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_حمّل_بروجيكت": "resolve_mcp.resolve_api.ResolveAPI.load_project",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_ساف_بروجيكت": "resolve_mcp.resolve_api.ResolveAPI.save_project",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_ضبط_كورينت_تيميلين": "resolve_mcp.resolve_api.ResolveAPI.set_current_timeline",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_هل_كونيكتيد": "resolve_mcp.resolve_api.ResolveAPI.is_connected",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_يكسيكوت_لوا": "resolve_mcp.resolve_api.ResolveAPI.execute_lua",
    "ريسولف_مكب_ريسولف_ابي_ريسولف_API_يمبورت_تيميلين_فروم_ملف": "resolve_mcp.resolve_api.ResolveAPI.import_timeline_from_file",
}

IFLOW_MCP_APVLV_DAVINCI_RESOLVE_MCP_CONSTS = {
}

IMPORT_MODULES = ['resolve_mcp', 'resolve_mcp.resolve_api']
IMPORT_CHECK = r"(?<![\w.])(?:resolve_mcp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IFLOW_MCP_APVLV_DAVINCI_RESOLVE_MCP_HELP = [
    "# iflow_mcp_apvlv_davinci_resolve_mcp - مكتبة resolve_mcp للغة APL",
]

_IFLOW_MCP_APVLV_DAVINCI_RESOLVE_MCP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _iflow_mcp_apvlv_davinci_resolve_mcp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IFLOW_MCP_APVLV_DAVINCI_RESOLVE_MCP_CONSTS:
        return IFLOW_MCP_APVLV_DAVINCI_RESOLVE_MCP_CONSTS[word]
    if word in IFLOW_MCP_APVLV_DAVINCI_RESOLVE_MCP_FUNCS:
        return IFLOW_MCP_APVLV_DAVINCI_RESOLVE_MCP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IFLOW_MCP_APVLV_DAVINCI_RESOLVE_MCP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IFLOW_MCP_APVLV_DAVINCI_RESOLVE_MCP_TOKEN.sub(_iflow_mcp_apvlv_davinci_resolve_mcp_replace, text)
