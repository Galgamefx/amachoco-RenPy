define config.name = "巧可甜恋"
define config.version = "1.0"
define config.screen_width = 1280
define config.screen_height = 720
define config.window = "auto"
define config.save_directory = "Amachoco"
define config.default_fullscreen = False
define config.developer = True

default persistent.lang = None

define config.main_menu_music = "audio/bgm/BGM003.ogg"

define config.has_sound = True
define config.has_music = True
define config.has_voice = True
define config.rollback_enabled = True

# BACK LOG 的数据源。Ren'Py 默认是 None（完全不记录历史），原版游戏的
# 日志窗口可以往上翻很多条，所以这里必须打开；没有这一行 screen history
# 拿到的 _history_list 永远为空，界面就是一张空底图。
define config.history_length = 128

## This section contains information about how to build your project into
## distribution files.
init python:

    ## The name that's used for directories and archive files. For example, if
    ## this is 'mygame-1.0', the windows distribution will be in the
    ## directory 'mygame-1.0-win', in the 'mygame-1.0-win.zip' file.
    build.directory_name = "Amachoco-1.0"

    ## The name that's uses for executables - the program that users will run
    ## to start the game. For example, if this is 'mygame', then on Windows,
    ## users can click 'mygame.exe' to start the game.
    build.executable_name = "Amachoco"

    ## If True, Ren'Py will include update information into packages. This
    ## allows the updater to run.
    build.include_update = False

    ## File patterns:
    ##
    ## The following functions take file patterns. File patterns are case-
    ## insensitive, and matched against the path relative to the base
    ## directory, with and without a leading /. If multiple patterns match,
    ## the first is used.
    ##
    ##
    ## In a pattern:
    ##
    ## /
    ##     Is the directory separator.
    ## *
    ##     Matches all characters, except the directory separator.
    ## **
    ##     Matches all characters, including the directory separator.
    ##
    ## For example:
    ##
    ## *.txt
    ##     Matches txt files in the base directory.
    ## game/**.ogg
    ##     Matches ogg files in the game directory or any of its subdirectories.
    ## **.psd
    ##    Matches psd files anywhere in the project.

    ## Classify files as None to exclude them from the built distributions.

    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/**.rpy', None)
    build.classify('**.rpy', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)

    ## To archive files, classify them as 'archive'.

    # build.classify('game/**.png', 'archive')
    # build.classify('game/**.jpg', 'archive')

    ## Files matching documentation patterns are duplicated in a mac app
    ## build, so they appear in both the app and the zip file.

    build.documentation('*.html')
    build.documentation('*.txt')
    
    build.archive("scripts", "all")
    build.archive("images", "all")
    build.archive("audio", "all")
    build.archive("hv", "all")
    build.archive("ui", "all")
    build.archive("movies", "all")

    # 将脚本放入scripts归档。
    build.classify("game/**.rpyc", "scripts")
    build.classify("game/scripts/**.rpyc", "scripts")
    build.classify("game/fonts/**.ttc", "scripts")
    build.classify("game/**.json", "scripts")
    build.classify("game/audio/**.ogg", "audio")
    build.classify("game/images/**.png", "images")
    build.classify("game/hv/**.png", "hv")
    build.classify("game/ui/**.png", "ui")
    build.classify("game/movies/**.webm", "movies")

    build.documentation("*.json")