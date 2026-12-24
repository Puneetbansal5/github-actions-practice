import sys

status = "broken"
if status != "OK":
    print("Check failed!")
    sys.exit(1)

print("Check passed!")
