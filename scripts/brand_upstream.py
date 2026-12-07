#!/usr/bin/env python3
"""Apply MobCraft package and display-name overrides to a clean Amethyst checkout."""
from pathlib import Path
import sys

if len(sys.argv) != 2:
    raise SystemExit("Usage: brand_upstream.py <path-to-Amethyst-Android>")

root = Path(sys.argv[1]).resolve()
gradle_file = root / "app_pojavlauncher" / "build.gradle"
if not gradle_file.is_file():
    raise SystemExit(f"Could not find upstream app Gradle file: {gradle_file}")

text = gradle_file.read_text(encoding="utf-8")
text = text.replace("org.angelauramc.amethyst", "org.mobcraft.launcher")
text = text.replace('resValue "string", "app_name", "Amethyst"', 'resValue "string", "app_name", "MobCraft Launcher"')
text = text.replace('resValue "string", "app_short_name", "Amethyst"', 'resValue "string", "app_short_name", "MobCraft"')

if "org.mobcraft.launcher" not in text or "MobCraft Launcher" not in text:
    raise SystemExit("Branding patch did not apply; upstream Gradle configuration may have changed.")

gradle_file.write_text(text, encoding="utf-8")
print("Applied MobCraft application ID and app-name overrides.")
