[app]

# (str) Title of your application
title = TeamSync Login

# (str) Package name
package.name = teamsync

# (str) Package domain (needed for android/ios packaging)
package.domain = org.teamsync

# (str) Source directory where the main.py file is located
source.dir = .

# (list) Source files to include (let) pattern matches
source.include_exts = py,png,jpg,kv,atlas,json

# (list) List of inclusions using pattern matching
source.include_patterns = *

# (list) Source files to exclude (let) pattern matches
#source.exclude_exts = spec

# (list) List of exclusions using pattern matching
#source.exclude_patterns = license,images/*/*.jpg

# (str) Application versioning (method 1)
version = 1.0

# (list) Application requirements
requirements = python3,kivy,gspread,google-auth,google-auth-oauthlib,requests # <-- बदला हुआ: पुरानी लाइब्रेरी हटाई गई

# (str) Presplash of the application
#presplash.filename = %(source.dir)s/data/presplash.png

# (str) Icon of the application
icon.filename = %(source.dir)s/asset/app_icon.png

# (str) Supported orientation (one of landscape, sensorLandscape, portrait or all)
orientation = portrait

# (list) List of service to declare
#services = NAME:ENTRYPOINT_TO_PY,NAME2:ENTRYPOINT2_TO_PY

#
# OSX Specific
#

# change the major version of python used by the app
osx.python_version = 3

# Kivy version to use
osx.kivy_version = 2.3.1

#
# Android specific
#

# (bool) Indicate if the application should be fullscreen or not
fullscreen = 0

# (list) Permissions
android.permissions = INTERNET, WRITE_EXTERNAL_STORAGE

# (int) Target Android API, should be as high as possible.
android.api = 34 # <-- बदला हुआ: अनकम्मेंट और अपडेट किया गया

# (int) Minimum API your APK will support.
android.minapi = 21 # <-- बदला हुआ: अनकम्मेंट किया गया

# (int) Android SDK version to use
#android.sdk = 20

# (str) Android NDK version to use
#android.ndk = 19b

# (int) Android NDK API to use.
android.ndk_api = 21 # <-- बदला हुआ: अनकम्मेंट किया गया

# (bool) Use --private data storage (True) or --dir public storage (False)
#android.private_storage = True

# (str) Android NDK directory (if empty, it will be automatically downloaded.)
#android.ndk_path =

# (str) Android SDK directory (if empty, it will be automatically downloaded.)
#android.sdk_path =

# (str) ANT directory (if empty, it will be automatically downloaded.)
#android.ant_path =

# (bool) If True, then skip trying to compile the python-for-android recipe
# for e.g. SDL2. If False, the recipe will be compiled.
# android.skip_python_recipe_compilation = False

# (str) Android entrypoint, default is ok for Kivy-based app
#android.entrypoint = org.kivy.android.PythonActivity

# (str) Android app theme, default is ok for Kivy-based app
# android.apptheme = "@android:style/Theme.NoTitleBar"

# (bool) Indicate whether the screen should stay on
# Prevent the device from sleeping while running the application
#android.wakelock = False
