# Full-game entry point (mirrors the original _start.bss).
label start:
    if _smoke_label():
        jump smoke_start
    scene black
    with fade
    jump ac_00common
