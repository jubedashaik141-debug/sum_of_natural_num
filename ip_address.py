import re
ip_pattern=re.compile(r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}")
log_lines["Request from 1.23.344.2","Blocked 1.2.34.5", "ok 124.42.343"]
for line in log_lines:
    match=ip_pattern.search(line)
    if match:
        print(match.group())           
                    

                      
