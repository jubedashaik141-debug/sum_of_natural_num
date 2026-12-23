import re
text="order #4521 shipped, order #78 pending, order #903 don"
order= re.findall(r"order #\d",text)
print(order)
