default _in_lang_menu = False
label splashscreen:
    scene black_bar
    if persistent.lang is None:
        $ _in_lang_menu = True
        menu lang:
            "选择你的语言/選擇你的語言/言語を選択します"
            "简体中文/簡體中文/簡体中文":
                $ persistent.lang = "sc"
                $ _in_lang_menu = False
            "繁体中文/繁體中文/繁体中文":
                $ persistent.lang = "tc"
                $ _in_lang_menu = False
            "日语/日語/日本語":
                $ persistent.lang = "jp"
                $ _in_lang_menu = False
    scene brandlogo
    with Dissolve(1.00)
    play sound "audio/voice/all_000002.ogg"
    pause 1.0
    if persistent.lang == "sc":
            scene title_art_sc_log
            with Dissolve(1.00)
            pause 5
    elif persistent.lang == "tc":
            scene title_art_tc_log
            with Dissolve(1.00)
            pause 5
    else:
            scene title_art_jp_log
            with Dissolve(1.00)
            pause 5
return