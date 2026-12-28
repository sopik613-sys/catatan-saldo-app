import re
import sys
from pathlib import Path

gp = Path(sys.argv[1])
run_no = sys.argv[2]
txt = gp.read_text(encoding="utf-8")

txt = re.sub(r"versionCode\s+\d+", f"versionCode {run_no}", txt, count=1)

signing_block = (
    "    signingConfigs {\n"
    "        release {\n"
    '            storeFile file("warungku-release.jks")\n'
    '            storePassword System.getenv("KEYSTORE_PASSWORD")\n'
    '            keyAlias System.getenv("KEY_ALIAS")\n'
    '            keyPassword System.getenv("KEY_PASSWORD")\n'
    "        }\n"
    "    }\n"
)

if "signingConfigs {" not in txt and "signingConfigs{" not in txt:
    txt = re.sub(r"(android\s*\{\s*\n)", r"\1" + signing_block, txt, count=1)

if "buildTypes" in txt and "signingConfig signingConfigs.release" not in txt:
    txt = re.sub(
        r"(release\s*\{\s*\n)",
        r"\1                signingConfig signingConfigs.release\n",
        txt,
        count=1,
    )

gp.write_text(txt, encoding="utf-8")
