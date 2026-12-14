# Development-only runtime smoke test.
#
# BGI_SMOKE_LABEL=<label>   jump straight to that label on start
# BGI_SMOKE_SECONDS=<n>     quit after n seconds (default 40)
# BGI_SMOKE_CHOICE=<n>      pick the n-th menu option automatically (default 0)
# BGI_SMOKE_NOMOVIE=0       let movies play for real (default: skip them)
#
# The trace file lists file:line samples so a crash or stall can be located.

init python:
    import os as _smoke_os

    def _smoke_label():
        return _smoke_os.environ.get("BGI_SMOKE_LABEL")

    def _smoke_seconds():
        try:
            return float(_smoke_os.environ.get("BGI_SMOKE_SECONDS", "40"))
        except ValueError:
            return 40.0

    def _smoke_choice():
        try:
            return int(_smoke_os.environ.get("BGI_SMOKE_CHOICE", "0"))
        except ValueError:
            return 0

    def _smoke_trace():
        try:
            fn, ln = renpy.get_filename_line()
        except Exception:
            return
        path = os.path.join(config.basedir, "_smoke_trace.txt")
        # 顺便记下日志条数：这是在"真实脚本自动播放"的场景里采样，
        # 用来确认 config.history_length 打开后 add_history 真的在记账。
        try:
            _n = len(renpy.store._history_list)
            _h = bool(renpy.store._history)
        except Exception:
            _n, _h = -1, None
        with open(path, "a", encoding="utf-8") as f:
            f.write("%s:%s entries=%d _history=%r\n" % (fn, ln, _n, _h))

    if _smoke_label():
        persistent._smoke_started = False
        if _smoke_os.environ.get("BGI_SMOKE_NOMOVIE", "1") != "0":
            # never block on movies during a timed smoke run
            renpy.movie_cutscene = lambda *a, **kw: None

        def _smoke_menu(choices, *args, **kwargs):
            idx = _smoke_choice()
            usable = [c for c in choices if c[2] is not None]
            if not usable:
                return None
            if idx >= len(usable):
                idx = len(usable) - 1
            return usable[idx][2]

        renpy.exports.menu = _smoke_menu

        # fast skipping runs thousands of statements per frame; the loop
        # guard would abort the run, so disable it while smoking.
        import renpy.execution as _smoke_exec
        _smoke_exec.check_infinite_loop = lambda: None

screen smoke_overlay():
    zorder 999
    timer 0.25 repeat True action Function(_smoke_trace)
    timer _smoke_seconds() action Function(renpy.quit)

label smoke_start:
    $ config.skipping = "fast"
    $ preferences.skip_unseen = True
    $ preferences.skip_after_choices = True
    $ persistent._smoke_started = True
    $ persistent.steam_full = (_smoke_os.environ.get("BGI_SMOKE_ALLAGES", "0") != "1")
    $ persistent.bgi_flags = {}
    $ persistent.cg_unlocked = []
    $ persistent.bgm_unlocked = []
    show screen smoke_overlay
    if _smoke_os.environ.get("BGI_SMOKE_CONFIRM"):
        $ config.skipping = None
        show screen confirm(message=U("reset_confirm"), yes_action=NullAction(), no_action=NullAction())
        $ renpy.pause(0.3)
        $ renpy.screenshot(os.path.join(config.basedir, "_uiprobe", "confirm.png"))
        $ renpy.quit()
    $ renpy.jump(_smoke_label())
    return