"""
Setup script for building OGG to MP3 Converter as a macOS application using py2app.

To build the application:
    python setup.py py2app

This will create a standalone .app bundle in the dist/ directory.
"""

from setuptools import setup

APP = ['main.py']
DATA_FILES = []
OPTIONS = {
    'argv_emulation': True,
    'packages': ['tkinter'],
    'plist': {
        'CFBundleName': 'OGG to MP3 Converter',
        'CFBundleDisplayName': 'OGG to MP3 Converter',
        'CFBundleGetInfoString': 'OGGファイルをMP3に変換するアプリケーション',
        'CFBundleIdentifier': 'com.oggmp3converter.app',
        'CFBundleVersion': '1.0.0',
        'CFBundleShortVersionString': '1.0.0',
        'NSHumanReadableCopyright': 'Copyright © 2025',
        'NSHighResolutionCapable': True,
    }
}

setup(
    name='OGG to MP3 Converter',
    app=APP,
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
    version='1.0.0',
    description='Convert OGG audio files to MP3 format',
    author='Your Name',
    python_requires='>=3.8',
)
