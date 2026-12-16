import time
import datetime
dat = time.time()
date = datetime.datetime.now()
str = date.strftime("%b %d %Y")
print(
    f"Seconds since January 1, 1970: {dat:,.4f} "
    f"or {dat:.2e} in scientific notation"
)
print(f"{str}")
