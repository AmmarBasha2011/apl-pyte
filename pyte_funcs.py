"""مولّد تلقائياً — مكتبة pyte لـ APL.

مكتبة pyte للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyte، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTE_FUNCS = {
    "بيت_ديس": "pyte.dis",
    "بيت_ستريمس_بيت_تدفق": "pyte.streams.ByteStream",
    "بيت_ستريمس_بيت_تدفق_سيليكت_وثير_تشارسيت": "pyte.streams.ByteStream.select_other_charset",
    "بيت_ستريمس_بيت_تدفق_فيد": "pyte.streams.ByteStream.feed",
    "بيت_ستريمس_تدفق": "pyte.streams.Stream",
    "بيت_ستريمس_تدفق_اتاتش": "pyte.streams.Stream.attach",
    "بيت_ستريمس_تدفق_ديتاتش": "pyte.streams.Stream.detach",
    "بيت_ستريمس_تدفق_سيليكت_وثير_تشارسيت": "pyte.streams.Stream.select_other_charset",
    "بيت_ستريمس_تدفق_فيد": "pyte.streams.Stream.feed",
    "بيت_سكرينس_حرف": "pyte.screens.Char",
    "بيت_سكرينس_ديبوج_سكرين": "pyte.screens.DebugScreen",
    "بيت_سكرينس_ديبوج_سكرين_فقط_غلاف": "pyte.screens.DebugScreen.only_wrapper",
    "بيت_سكرينس_ديبوج_يفينت": "pyte.screens.DebugEvent",
    "بيت_سكرينس_ديبوج_يفينت_فروم_نص": "pyte.screens.DebugEvent.from_string",
    "بيت_سكرينس_ديف_سكرين": "pyte.screens.DiffScreen",
    "بيت_سكرينس_سافيبوينت": "pyte.screens.Savepoint",
    "بيت_سكرينس_ستاتيك_افتراضي_قاموس": "pyte.screens.StaticDefaultDict",
    "بيت_سكرينس_سكرين": "pyte.screens.Screen",
    "بيت_سكرينس_سكرين_أدرج_أسطر": "pyte.screens.Screen.insert_lines",
    "بيت_سكرينس_سكرين_أدرج_تشاراكتيرس": "pyte.screens.Screen.insert_characters",
    "بيت_سكرينس_سكرين_احذف_أسطر": "pyte.screens.Screen.delete_lines",
    "بيت_سكرينس_سكرين_احذف_تشاراكتيرس": "pyte.screens.Screen.delete_characters",
    "بيت_سكرينس_سكرين_اعكس_فهرس": "pyte.screens.Screen.reverse_index",
    "بيت_سكرينس_سكرين_اكتب_بروسيس_ينبوت": "pyte.screens.Screen.write_process_input",
    "بيت_سكرينس_سكرين_اليجنمينت_ديسبلي": "pyte.screens.Screen.alignment_display",
    "بيت_سكرينس_سكرين_امسح_تاب_إيقاف": "pyte.screens.Screen.clear_tab_stop",
    "بيت_سكرينس_سكرين_باكسباك": "pyte.screens.Screen.backspace",
    "بيت_سكرينس_سكرين_بيل": "pyte.screens.Screen.bell",
    "بيت_سكرينس_سكرين_تاب": "pyte.screens.Screen.tab",
    "بيت_سكرينس_سكرين_دراو": "pyte.screens.Screen.draw",
    "بيت_سكرينس_سكرين_ديبوج": "pyte.screens.Screen.debug",
    "بيت_سكرينس_سكرين_ديفين_تشارسيت": "pyte.screens.Screen.define_charset",
    "بيت_سكرينس_سكرين_ريبورت_ديفيك_اتريبوتيس": "pyte.screens.Screen.report_device_attributes",
    "بيت_سكرينس_سكرين_ريبورت_ديفيك_ستاتوس": "pyte.screens.Screen.report_device_status",
    "بيت_سكرينس_سكرين_ريستور_كورسور": "pyte.screens.Screen.restore_cursor",
    "بيت_سكرينس_سكرين_ريسيت": "pyte.screens.Screen.reset",
    "بيت_سكرينس_سكرين_ريسيت_نمط": "pyte.screens.Screen.reset_mode",
    "بيت_سكرينس_سكرين_ريسيز": "pyte.screens.Screen.resize",
    "بيت_سكرينس_سكرين_ساف_كورسور": "pyte.screens.Screen.save_cursor",
    "بيت_سكرينس_سكرين_سيليكت_جرافيك_رينديتيون": "pyte.screens.Screen.select_graphic_rendition",
    "بيت_سكرينس_سكرين_شيفت_اوت": "pyte.screens.Screen.shift_out",
    "بيت_سكرينس_سكرين_شيفت_ين": "pyte.screens.Screen.shift_in",
    "بيت_سكرينس_سكرين_ضبط_تاب_إيقاف": "pyte.screens.Screen.set_tab_stop",
    "بيت_سكرينس_سكرين_ضبط_تيتل": "pyte.screens.Screen.set_title",
    "بيت_سكرينس_سكرين_ضبط_مارجينس": "pyte.screens.Screen.set_margins",
    "بيت_سكرينس_سكرين_ضبط_نمط": "pyte.screens.Screen.set_mode",
    "بيت_سكرينس_سكرين_ضبط_يكون_اسم": "pyte.screens.Screen.set_icon_name",
    "بيت_سكرينس_سكرين_فهرس": "pyte.screens.Screen.index",
    "بيت_سكرينس_سكرين_كارياج_ريتورن": "pyte.screens.Screen.carriage_return",
    "بيت_سكرينس_سكرين_كورسور_إلى_سطر": "pyte.screens.Screen.cursor_to_line",
    "بيت_سكرينس_سكرين_كورسور_إلى_كولومن": "pyte.screens.Screen.cursor_to_column",
    "بيت_سكرينس_سكرين_كورسور_باك": "pyte.screens.Screen.cursor_back",
    "بيت_سكرينس_سكرين_كورسور_بوسيتيون": "pyte.screens.Screen.cursor_position",
    "بيت_سكرينس_سكرين_كورسور_دون": "pyte.screens.Screen.cursor_down",
    "بيت_سكرينس_سكرين_كورسور_دون_1": "pyte.screens.Screen.cursor_down1",
    "بيت_سكرينس_سكرين_كورسور_فوروارد": "pyte.screens.Screen.cursor_forward",
    "بيت_سكرينس_سكرين_كورسور_وب": "pyte.screens.Screen.cursor_up",
    "بيت_سكرينس_سكرين_كورسور_وب_1": "pyte.screens.Screen.cursor_up1",
    "بيت_سكرينس_سكرين_لينيفيد": "pyte.screens.Screen.linefeed",
    "بيت_سكرينس_سكرين_يراس_تشاراكتيرس": "pyte.screens.Screen.erase_characters",
    "بيت_سكرينس_سكرين_يراس_ين_ديسبلي": "pyte.screens.Screen.erase_in_display",
    "بيت_سكرينس_سكرين_يراس_ين_سطر": "pyte.screens.Screen.erase_in_line",
    "بيت_سكرينس_سكرين_ينسور_فباوندس": "pyte.screens.Screen.ensure_vbounds",
    "بيت_سكرينس_سكرين_ينسور_هباوندس": "pyte.screens.Screen.ensure_hbounds",
    "بيت_سكرينس_كورسور": "pyte.screens.Cursor",
    "بيت_سكرينس_مارجينس": "pyte.screens.Margins",
    "بيت_سكرينس_هيستوري": "pyte.screens.History",
    "بيت_سكرينس_هيستوري_سكرين": "pyte.screens.HistoryScreen",
    "بيت_سكرينس_هيستوري_سكرين_اعكس_فهرس": "pyte.screens.HistoryScreen.reverse_index",
    "بيت_سكرينس_هيستوري_سكرين_التالي_باج": "pyte.screens.HistoryScreen.next_page",
    "بيت_سكرينس_هيستوري_سكرين_بريف_باج": "pyte.screens.HistoryScreen.prev_page",
    "بيت_سكرينس_هيستوري_سكرين_بعد_يفينت": "pyte.screens.HistoryScreen.after_event",
    "بيت_سكرينس_هيستوري_سكرين_ريسيت": "pyte.screens.HistoryScreen.reset",
    "بيت_سكرينس_هيستوري_سكرين_فهرس": "pyte.screens.HistoryScreen.index",
    "بيت_سكرينس_هيستوري_سكرين_قبل_يفينت": "pyte.screens.HistoryScreen.before_event",
    "بيت_سكرينس_هيستوري_سكرين_يراس_ين_ديسبلي": "pyte.screens.HistoryScreen.erase_in_display",
}

PYTE_CONSTS = {
    "بيت_تشارسيتس_IBMPC_MAP": "pyte.charsets.IBMPC_MAP",
    "بيت_تشارسيتس_LAT1_MAP": "pyte.charsets.LAT1_MAP",
    "بيت_تشارسيتس_VAX42_MAP": "pyte.charsets.VAX42_MAP",
    "بيت_تشارسيتس_VT100_MAP": "pyte.charsets.VT100_MAP",
    "بيت_جرافيكس_BG_256": "pyte.graphics.BG_256",
    "بيت_جرافيكس_FG_256": "pyte.graphics.FG_256",
    "بيت_ستريمس_TYPE_تشيكينج": "pyte.streams.TYPE_CHECKING",
    "بيت_كونترول_BEL": "pyte.control.BEL",
    "بيت_كونترول_BS": "pyte.control.BS",
    "بيت_كونترول_CAN": "pyte.control.CAN",
    "بيت_كونترول_CR": "pyte.control.CR",
    "بيت_كونترول_CSI": "pyte.control.CSI",
    "بيت_كونترول_CSI_C0": "pyte.control.CSI_C0",
    "بيت_كونترول_CSI_C1": "pyte.control.CSI_C1",
    "بيت_كونترول_DEL": "pyte.control.DEL",
    "بيت_كونترول_ESC": "pyte.control.ESC",
    "بيت_كونترول_FF": "pyte.control.FF",
    "بيت_كونترول_HT": "pyte.control.HT",
    "بيت_كونترول_LF": "pyte.control.LF",
    "بيت_كونترول_NUL": "pyte.control.NUL",
    "بيت_كونترول_OSC": "pyte.control.OSC",
    "بيت_كونترول_OSC_C0": "pyte.control.OSC_C0",
    "بيت_كونترول_OSC_C1": "pyte.control.OSC_C1",
    "بيت_كونترول_SI": "pyte.control.SI",
    "بيت_كونترول_SO": "pyte.control.SO",
    "بيت_كونترول_SP": "pyte.control.SP",
    "بيت_كونترول_ST": "pyte.control.ST",
    "بيت_كونترول_ST_C0": "pyte.control.ST_C0",
    "بيت_كونترول_ST_C1": "pyte.control.ST_C1",
    "بيت_كونترول_SUB": "pyte.control.SUB",
    "بيت_كونترول_VT": "pyte.control.VT",
    "بيت_موديس_DECOM": "pyte.modes.DECOM",
    "بيت_موديس_IRM": "pyte.modes.IRM",
    "بيت_موديس_LNM": "pyte.modes.LNM",
    "بيت_موديس_ديكاوم": "pyte.modes.DECAWM",
    "بيت_موديس_ديكتسيم": "pyte.modes.DECTCEM",
    "بيت_موديس_ديكسكنم": "pyte.modes.DECSCNM",
    "بيت_موديس_ديكولم": "pyte.modes.DECCOLM",
    "بيت_يسكاب_CHA": "pyte.escape.CHA",
    "بيت_يسكاب_CNL": "pyte.escape.CNL",
    "بيت_يسكاب_CPL": "pyte.escape.CPL",
    "بيت_يسكاب_CUB": "pyte.escape.CUB",
    "بيت_يسكاب_CUD": "pyte.escape.CUD",
    "بيت_يسكاب_CUF": "pyte.escape.CUF",
    "بيت_يسكاب_CUP": "pyte.escape.CUP",
    "بيت_يسكاب_CUU": "pyte.escape.CUU",
    "بيت_يسكاب_DA": "pyte.escape.DA",
    "بيت_يسكاب_DCH": "pyte.escape.DCH",
    "بيت_يسكاب_DECRC": "pyte.escape.DECRC",
    "بيت_يسكاب_DECSC": "pyte.escape.DECSC",
    "بيت_يسكاب_DL": "pyte.escape.DL",
    "بيت_يسكاب_DSR": "pyte.escape.DSR",
    "بيت_يسكاب_ECH": "pyte.escape.ECH",
    "بيت_يسكاب_ED": "pyte.escape.ED",
    "بيت_يسكاب_EL": "pyte.escape.EL",
    "بيت_يسكاب_HPA": "pyte.escape.HPA",
    "بيت_يسكاب_HPR": "pyte.escape.HPR",
    "بيت_يسكاب_HTS": "pyte.escape.HTS",
    "بيت_يسكاب_HVP": "pyte.escape.HVP",
    "بيت_يسكاب_ICH": "pyte.escape.ICH",
    "بيت_يسكاب_IL": "pyte.escape.IL",
    "بيت_يسكاب_IND": "pyte.escape.IND",
    "بيت_يسكاب_NEL": "pyte.escape.NEL",
    "بيت_يسكاب_RI": "pyte.escape.RI",
    "بيت_يسكاب_RIS": "pyte.escape.RIS",
    "بيت_يسكاب_RM": "pyte.escape.RM",
    "بيت_يسكاب_SGR": "pyte.escape.SGR",
    "بيت_يسكاب_SM": "pyte.escape.SM",
    "بيت_يسكاب_TBC": "pyte.escape.TBC",
    "بيت_يسكاب_VPA": "pyte.escape.VPA",
    "بيت_يسكاب_VPR": "pyte.escape.VPR",
    "بيت_يسكاب_ديكالن": "pyte.escape.DECALN",
    "بيت_يسكاب_ديكستبم": "pyte.escape.DECSTBM",
}

IMPORT_MODULES = ['pyte', 'pyte.charsets', 'pyte.control', 'pyte.escape', 'pyte.graphics', 'pyte.modes', 'pyte.screens', 'pyte.streams']
IMPORT_CHECK = r"(?<![\w.])(?:pyte)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTE_HELP = [
    "# pyte - مكتبة pyte للغة APL",
]

_PYTE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyte_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTE_CONSTS:
        return PYTE_CONSTS[word]
    if word in PYTE_FUNCS:
        return PYTE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTE_TOKEN.sub(_pyte_replace, text)
