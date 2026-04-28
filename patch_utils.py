import sys

with open("src/user/apps/openh264/common/src/utils.cpp", "r") as f:
    content = f.read()

content = content.replace("WelsStrcat (pTraceTag, MAX_LOG_SIZE, kpFmt);", "strcat(pTraceTag, kpFmt);")

with open("src/user/apps/openh264/common/src/utils.cpp", "w") as f:
    f.write(content)
