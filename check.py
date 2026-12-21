"""Run with Python 3.11+ from the repository root."""
from pathlib import Path
import re, struct, tomllib
theme = tomllib.loads(Path('colors.toml').read_text())
shell = tomllib.loads(Path('shell.toml').read_text())
assert theme['mode'] in ['dark','light']
assert shell['hyprland']['active-border'] == theme['accent']
for key in ('background','foreground','accent','red','green','blue','yellow','muted','selection'):
    assert re.fullmatch('#[0-9a-fA-F]{6}',theme[key]), key
files = sorted(Path('backgrounds').glob('*.png'))
assert len(files)==14
for f in files:
    with f.open('rb') as image:
        header=image.read(24)
    assert header[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',header[16:])==(1920,1080), f
print(theme['mode'], len(files), 'Full HD wallpapers')
