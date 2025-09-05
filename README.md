# TeamSync Android Deployment Package

This package contains all the necessary files to build the TeamSync Android APK using Buildozer on a Linux system.

## Files Included:
- main.py: Main entry point
- team_sync_app.py: Main application code
- login_system.py: Login system implementation
- credentials.json: Google Sheets API credentials (keep secure!)
- buildozer.spec: Buildozer configuration
- requirements.txt: Python dependencies
- asset/: Application assets (icons, etc.)

## Building the APK on Linux:

1. Install Buildozer:
   ```bash
   pip install buildozer
   ```

2. Install system dependencies (Ubuntu/Debian):
   ```bash
   sudo apt update
   sudo apt install -y build-essential git python3 python3-dev
   ```

3. Navigate to this directory:
   ```bash
   cd teamsync_android_deployment
   ```

4. Build the APK:
   ```bash
   buildozer android debug
   ```

## Notes:
- The credentials.json file contains sensitive information. Keep it secure and never commit it to version control.
- The first build will take a long time as it downloads the Android SDK/NDK.
- The built APK will be located in the bin/ directory after successful compilation.
- Make sure you have at least 4GB of free disk space for the build process.
- For troubleshooting, check the buildozer.log file that will be created during the build process.

## Requirements:
- Linux system (Ubuntu/Debian recommended)
- Python 3.7-3.11 (newer versions may not be supported by Buildozer)
- At least 4GB free disk space
- Internet connection for downloading dependencies
