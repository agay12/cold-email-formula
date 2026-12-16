"""make.fun entry: the reusable cold email formula, written to /output/entry.txt."""
import os

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(OUT, exist_ok=True)
ENTRY_TEXT = (
    "SUBJECT LINE VARIANTS\n"
    "- {{First name}} - quick idea for {{Company}}'s {{goal}}\n"
    "- {{Company}} + {{product}}: 15 minutes, 3 ideas?\n"
    "- the {{metric}} gap I saw at {{Company}}\n"
    "\n"
    "THE EMAIL\n"
    "Hi {{First name}} -\n"
    "Saw {{specific trigger: their post / launch / funding news}} - {{one line "
    "showing you get their world}}. Teams like {{peer company}} used {{product}} "
    "to {{outcome + number}} in {{timeframe}}.\n"
    "If {{their pain point}} is on your plate this quarter: {{product}} does "
    "{{one-line benefit}} - no rip-and-replace, it plugs into {{what they already "
    "use}}.\n"
    "Worth 15 minutes {{day}}? I'll bring 3 concrete ideas for {{Company}}, no "
    "deck, no pitch.\n"
    "- {{Your name}}\n"
    "\n"
    "FOLLOW-UP (DAY 4)\n"
    "Hi {{First name}} - floating this back up. If timing's off, name a date and "
    "I'll vanish till then; the 3 ideas for {{Company}} are yours whenever.\n"
)
with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY_TEXT)
print("wrote entry.txt:", len(ENTRY_TEXT), "chars")
