import re
line="2026-11-10 14:22:09 ERROR DISK USAGE ABOVE 90% ON/dev/sdal"
pattern=r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) (\w+) (.+)"
match=re.match(pattern,line)
if match:
    print("group1:",match.group(1))
    print("group2:",match.group(2))
    print("group3:",match.group(3))
