"""Print Biscuit's one-line excuse.
Save a copy when the output directory is writable."""

entry = "Mark, Biscuit's been on both shoes since 8:14. You texted 'bring her.' She's read it over my shoulder. Now she's waiting for a chair."
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
