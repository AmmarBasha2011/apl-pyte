Last updated: 2026-12-04

# مكتبة pyte للغة APL

مكتبة pyte للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyte`.

## التثبيت

```
عمار مكتبة تحميل pyte
```

أو من داخل مشروعك:

```apl
استورد pyte
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyte`، فلازم تكون متسطبة:

```
pip install pyte
```

## الكلمات اللي بتضيفها

**149 عنصراً عربياً** (الدوال: 76، الثوابت: 73).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيت_ديس` | `pyte.dis` | دالة |
| `بيت_ستريمس_بيت_تدفق` | `pyte.streams.ByteStream` | دالة |
| `بيت_ستريمس_بيت_تدفق_سيليكت_وثير_تشارسيت` | `pyte.streams.ByteStream.select_other_charset` | دالة |
| `بيت_ستريمس_بيت_تدفق_فيد` | `pyte.streams.ByteStream.feed` | دالة |
| `بيت_ستريمس_تدفق` | `pyte.streams.Stream` | دالة |
| `بيت_ستريمس_تدفق_اتاتش` | `pyte.streams.Stream.attach` | دالة |
| `بيت_ستريمس_تدفق_ديتاتش` | `pyte.streams.Stream.detach` | دالة |
| `بيت_ستريمس_تدفق_سيليكت_وثير_تشارسيت` | `pyte.streams.Stream.select_other_charset` | دالة |
| `بيت_ستريمس_تدفق_فيد` | `pyte.streams.Stream.feed` | دالة |
| `بيت_سكرينس_حرف` | `pyte.screens.Char` | دالة |
| `بيت_سكرينس_ديبوج_سكرين` | `pyte.screens.DebugScreen` | دالة |
| `بيت_سكرينس_ديبوج_سكرين_فقط_غلاف` | `pyte.screens.DebugScreen.only_wrapper` | دالة |
| `بيت_سكرينس_ديبوج_يفينت` | `pyte.screens.DebugEvent` | دالة |
| `بيت_سكرينس_ديبوج_يفينت_فروم_نص` | `pyte.screens.DebugEvent.from_string` | دالة |
| `بيت_سكرينس_ديف_سكرين` | `pyte.screens.DiffScreen` | دالة |
| `بيت_سكرينس_سافيبوينت` | `pyte.screens.Savepoint` | دالة |
| `بيت_سكرينس_ستاتيك_افتراضي_قاموس` | `pyte.screens.StaticDefaultDict` | دالة |
| `بيت_سكرينس_سكرين` | `pyte.screens.Screen` | دالة |
| `بيت_سكرينس_سكرين_أدرج_أسطر` | `pyte.screens.Screen.insert_lines` | دالة |
| `بيت_سكرينس_سكرين_أدرج_تشاراكتيرس` | `pyte.screens.Screen.insert_characters` | دالة |
| `بيت_سكرينس_سكرين_احذف_أسطر` | `pyte.screens.Screen.delete_lines` | دالة |
| `بيت_سكرينس_سكرين_احذف_تشاراكتيرس` | `pyte.screens.Screen.delete_characters` | دالة |
| `بيت_سكرينس_سكرين_اعكس_فهرس` | `pyte.screens.Screen.reverse_index` | دالة |
| `بيت_سكرينس_سكرين_اكتب_بروسيس_ينبوت` | `pyte.screens.Screen.write_process_input` | دالة |
| `بيت_سكرينس_سكرين_اليجنمينت_ديسبلي` | `pyte.screens.Screen.alignment_display` | دالة |
| `بيت_سكرينس_سكرين_امسح_تاب_إيقاف` | `pyte.screens.Screen.clear_tab_stop` | دالة |
| `بيت_سكرينس_سكرين_باكسباك` | `pyte.screens.Screen.backspace` | دالة |
| `بيت_سكرينس_سكرين_بيل` | `pyte.screens.Screen.bell` | دالة |
| `بيت_سكرينس_سكرين_تاب` | `pyte.screens.Screen.tab` | دالة |
| `بيت_سكرينس_سكرين_دراو` | `pyte.screens.Screen.draw` | دالة |
| `بيت_سكرينس_سكرين_ديبوج` | `pyte.screens.Screen.debug` | دالة |
| `بيت_سكرينس_سكرين_ديفين_تشارسيت` | `pyte.screens.Screen.define_charset` | دالة |
| `بيت_سكرينس_سكرين_ريبورت_ديفيك_اتريبوتيس` | `pyte.screens.Screen.report_device_attributes` | دالة |
| `بيت_سكرينس_سكرين_ريبورت_ديفيك_ستاتوس` | `pyte.screens.Screen.report_device_status` | دالة |
| `بيت_سكرينس_سكرين_ريستور_كورسور` | `pyte.screens.Screen.restore_cursor` | دالة |
| `بيت_سكرينس_سكرين_ريسيت` | `pyte.screens.Screen.reset` | دالة |
| `بيت_سكرينس_سكرين_ريسيت_نمط` | `pyte.screens.Screen.reset_mode` | دالة |
| `بيت_سكرينس_سكرين_ريسيز` | `pyte.screens.Screen.resize` | دالة |
| `بيت_سكرينس_سكرين_ساف_كورسور` | `pyte.screens.Screen.save_cursor` | دالة |
| `بيت_سكرينس_سكرين_سيليكت_جرافيك_رينديتيون` | `pyte.screens.Screen.select_graphic_rendition` | دالة |
| `بيت_سكرينس_سكرين_شيفت_اوت` | `pyte.screens.Screen.shift_out` | دالة |
| `بيت_سكرينس_سكرين_شيفت_ين` | `pyte.screens.Screen.shift_in` | دالة |
| `بيت_سكرينس_سكرين_ضبط_تاب_إيقاف` | `pyte.screens.Screen.set_tab_stop` | دالة |
| `بيت_سكرينس_سكرين_ضبط_تيتل` | `pyte.screens.Screen.set_title` | دالة |
| `بيت_سكرينس_سكرين_ضبط_مارجينس` | `pyte.screens.Screen.set_margins` | دالة |
| `بيت_سكرينس_سكرين_ضبط_نمط` | `pyte.screens.Screen.set_mode` | دالة |
| `بيت_سكرينس_سكرين_ضبط_يكون_اسم` | `pyte.screens.Screen.set_icon_name` | دالة |
| `بيت_سكرينس_سكرين_فهرس` | `pyte.screens.Screen.index` | دالة |
| `بيت_سكرينس_سكرين_كارياج_ريتورن` | `pyte.screens.Screen.carriage_return` | دالة |
| `بيت_سكرينس_سكرين_كورسور_إلى_سطر` | `pyte.screens.Screen.cursor_to_line` | دالة |
| `بيت_سكرينس_سكرين_كورسور_إلى_كولومن` | `pyte.screens.Screen.cursor_to_column` | دالة |
| `بيت_سكرينس_سكرين_كورسور_باك` | `pyte.screens.Screen.cursor_back` | دالة |
| `بيت_سكرينس_سكرين_كورسور_بوسيتيون` | `pyte.screens.Screen.cursor_position` | دالة |
| `بيت_سكرينس_سكرين_كورسور_دون` | `pyte.screens.Screen.cursor_down` | دالة |
| `بيت_سكرينس_سكرين_كورسور_دون_1` | `pyte.screens.Screen.cursor_down1` | دالة |
| `بيت_سكرينس_سكرين_كورسور_فوروارد` | `pyte.screens.Screen.cursor_forward` | دالة |
| `بيت_سكرينس_سكرين_كورسور_وب` | `pyte.screens.Screen.cursor_up` | دالة |
| `بيت_سكرينس_سكرين_كورسور_وب_1` | `pyte.screens.Screen.cursor_up1` | دالة |
| `بيت_سكرينس_سكرين_لينيفيد` | `pyte.screens.Screen.linefeed` | دالة |
| `بيت_سكرينس_سكرين_يراس_تشاراكتيرس` | `pyte.screens.Screen.erase_characters` | دالة |
| `بيت_سكرينس_سكرين_يراس_ين_ديسبلي` | `pyte.screens.Screen.erase_in_display` | دالة |
| `بيت_سكرينس_سكرين_يراس_ين_سطر` | `pyte.screens.Screen.erase_in_line` | دالة |
| `بيت_سكرينس_سكرين_ينسور_فباوندس` | `pyte.screens.Screen.ensure_vbounds` | دالة |
| `بيت_سكرينس_سكرين_ينسور_هباوندس` | `pyte.screens.Screen.ensure_hbounds` | دالة |
| `بيت_سكرينس_كورسور` | `pyte.screens.Cursor` | دالة |
| `بيت_سكرينس_مارجينس` | `pyte.screens.Margins` | دالة |
| `بيت_سكرينس_هيستوري` | `pyte.screens.History` | دالة |
| `بيت_سكرينس_هيستوري_سكرين` | `pyte.screens.HistoryScreen` | دالة |
| `بيت_سكرينس_هيستوري_سكرين_اعكس_فهرس` | `pyte.screens.HistoryScreen.reverse_index` | دالة |
| `بيت_سكرينس_هيستوري_سكرين_التالي_باج` | `pyte.screens.HistoryScreen.next_page` | دالة |
| `بيت_سكرينس_هيستوري_سكرين_بريف_باج` | `pyte.screens.HistoryScreen.prev_page` | دالة |
| `بيت_سكرينس_هيستوري_سكرين_بعد_يفينت` | `pyte.screens.HistoryScreen.after_event` | دالة |
| `بيت_سكرينس_هيستوري_سكرين_ريسيت` | `pyte.screens.HistoryScreen.reset` | دالة |
| `بيت_سكرينس_هيستوري_سكرين_فهرس` | `pyte.screens.HistoryScreen.index` | دالة |
| `بيت_سكرينس_هيستوري_سكرين_قبل_يفينت` | `pyte.screens.HistoryScreen.before_event` | دالة |
| `بيت_سكرينس_هيستوري_سكرين_يراس_ين_ديسبلي` | `pyte.screens.HistoryScreen.erase_in_display` | دالة |
| `بيت_تشارسيتس_IBMPC_MAP` | `pyte.charsets.IBMPC_MAP` | ثابت |
| `بيت_تشارسيتس_LAT1_MAP` | `pyte.charsets.LAT1_MAP` | ثابت |
| `بيت_تشارسيتس_VAX42_MAP` | `pyte.charsets.VAX42_MAP` | ثابت |
| `بيت_تشارسيتس_VT100_MAP` | `pyte.charsets.VT100_MAP` | ثابت |
| `بيت_جرافيكس_BG_256` | `pyte.graphics.BG_256` | ثابت |
| `بيت_جرافيكس_FG_256` | `pyte.graphics.FG_256` | ثابت |
| `بيت_ستريمس_TYPE_تشيكينج` | `pyte.streams.TYPE_CHECKING` | ثابت |
| `بيت_كونترول_BEL` | `pyte.control.BEL` | ثابت |
| `بيت_كونترول_BS` | `pyte.control.BS` | ثابت |
| `بيت_كونترول_CAN` | `pyte.control.CAN` | ثابت |
| `بيت_كونترول_CR` | `pyte.control.CR` | ثابت |
| `بيت_كونترول_CSI` | `pyte.control.CSI` | ثابت |
| `بيت_كونترول_CSI_C0` | `pyte.control.CSI_C0` | ثابت |
| `بيت_كونترول_CSI_C1` | `pyte.control.CSI_C1` | ثابت |
| `بيت_كونترول_DEL` | `pyte.control.DEL` | ثابت |
| `بيت_كونترول_ESC` | `pyte.control.ESC` | ثابت |
| `بيت_كونترول_FF` | `pyte.control.FF` | ثابت |
| `بيت_كونترول_HT` | `pyte.control.HT` | ثابت |
| `بيت_كونترول_LF` | `pyte.control.LF` | ثابت |
| `بيت_كونترول_NUL` | `pyte.control.NUL` | ثابت |
| `بيت_كونترول_OSC` | `pyte.control.OSC` | ثابت |
| `بيت_كونترول_OSC_C0` | `pyte.control.OSC_C0` | ثابت |
| `بيت_كونترول_OSC_C1` | `pyte.control.OSC_C1` | ثابت |
| `بيت_كونترول_SI` | `pyte.control.SI` | ثابت |
| `بيت_كونترول_SO` | `pyte.control.SO` | ثابت |
| `بيت_كونترول_SP` | `pyte.control.SP` | ثابت |
| `بيت_كونترول_ST` | `pyte.control.ST` | ثابت |
| `بيت_كونترول_ST_C0` | `pyte.control.ST_C0` | ثابت |
| `بيت_كونترول_ST_C1` | `pyte.control.ST_C1` | ثابت |
| `بيت_كونترول_SUB` | `pyte.control.SUB` | ثابت |
| `بيت_كونترول_VT` | `pyte.control.VT` | ثابت |
| `بيت_موديس_DECOM` | `pyte.modes.DECOM` | ثابت |
| `بيت_موديس_IRM` | `pyte.modes.IRM` | ثابت |
| `بيت_موديس_LNM` | `pyte.modes.LNM` | ثابت |
| `بيت_موديس_ديكاوم` | `pyte.modes.DECAWM` | ثابت |
| `بيت_موديس_ديكتسيم` | `pyte.modes.DECTCEM` | ثابت |
| `بيت_موديس_ديكسكنم` | `pyte.modes.DECSCNM` | ثابت |
| `بيت_موديس_ديكولم` | `pyte.modes.DECCOLM` | ثابت |
| `بيت_يسكاب_CHA` | `pyte.escape.CHA` | ثابت |
| `بيت_يسكاب_CNL` | `pyte.escape.CNL` | ثابت |
| `بيت_يسكاب_CPL` | `pyte.escape.CPL` | ثابت |
| `بيت_يسكاب_CUB` | `pyte.escape.CUB` | ثابت |
| `بيت_يسكاب_CUD` | `pyte.escape.CUD` | ثابت |
| `بيت_يسكاب_CUF` | `pyte.escape.CUF` | ثابت |
| `بيت_يسكاب_CUP` | `pyte.escape.CUP` | ثابت |
| `بيت_يسكاب_CUU` | `pyte.escape.CUU` | ثابت |
| `بيت_يسكاب_DA` | `pyte.escape.DA` | ثابت |
| `بيت_يسكاب_DCH` | `pyte.escape.DCH` | ثابت |
| `بيت_يسكاب_DECRC` | `pyte.escape.DECRC` | ثابت |
| `بيت_يسكاب_DECSC` | `pyte.escape.DECSC` | ثابت |
| `بيت_يسكاب_DL` | `pyte.escape.DL` | ثابت |
| `بيت_يسكاب_DSR` | `pyte.escape.DSR` | ثابت |
| `بيت_يسكاب_ECH` | `pyte.escape.ECH` | ثابت |
| `بيت_يسكاب_ED` | `pyte.escape.ED` | ثابت |
| `بيت_يسكاب_EL` | `pyte.escape.EL` | ثابت |
| `بيت_يسكاب_HPA` | `pyte.escape.HPA` | ثابت |
| `بيت_يسكاب_HPR` | `pyte.escape.HPR` | ثابت |
| `بيت_يسكاب_HTS` | `pyte.escape.HTS` | ثابت |
| `بيت_يسكاب_HVP` | `pyte.escape.HVP` | ثابت |
| `بيت_يسكاب_ICH` | `pyte.escape.ICH` | ثابت |
| `بيت_يسكاب_IL` | `pyte.escape.IL` | ثابت |
| `بيت_يسكاب_IND` | `pyte.escape.IND` | ثابت |
| `بيت_يسكاب_NEL` | `pyte.escape.NEL` | ثابت |
| `بيت_يسكاب_RI` | `pyte.escape.RI` | ثابت |
| `بيت_يسكاب_RIS` | `pyte.escape.RIS` | ثابت |
| `بيت_يسكاب_RM` | `pyte.escape.RM` | ثابت |
| `بيت_يسكاب_SGR` | `pyte.escape.SGR` | ثابت |
| `بيت_يسكاب_SM` | `pyte.escape.SM` | ثابت |
| `بيت_يسكاب_TBC` | `pyte.escape.TBC` | ثابت |
| `بيت_يسكاب_VPA` | `pyte.escape.VPA` | ثابت |
| `بيت_يسكاب_VPR` | `pyte.escape.VPR` | ثابت |
| `بيت_يسكاب_ديكالن` | `pyte.escape.DECALN` | ثابت |
| `بيت_يسكاب_ديكستبم` | `pyte.escape.DECSTBM` | ثابت |
