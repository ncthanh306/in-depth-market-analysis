from pathlib import Path
import ast
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]

# Python launcher must parse.
ast.parse((root / 'windows' / 'main.py').read_text(encoding='utf-8'))

# Android manifest must be well-formed XML.
ET.parse(root / 'android' / 'app' / 'src' / 'main' / 'AndroidManifest.xml')

# The same chart UI must be bundled for Android and desktop builds.
web = (root / 'index.html').read_bytes()
android_web = (root / 'android' / 'app' / 'src' / 'main' / 'assets' / 'index.html').read_bytes()
assert web == android_web, 'Android bundled HTML differs from desktop HTML'

# Check the requested TradingView widget and app identity are present.
html = web.decode('utf-8')
assert 'embed-widget-advanced-chart.js' in html
assert 'PHÂN TÍCH THỊ TRƯỜNG' in html

print('PASS: Python syntax, Android manifest XML, bundled HTML consistency, TradingView widget marker.')
