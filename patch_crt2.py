import sys

with open("src/user/apps/openh264/common/src/crt_util_safe_x.cpp", "r") as f:
    content = f.read()

content = content.replace("void WelsGetTimeOfDay(SWelsTime *pTp)", "int32_t WelsGetTimeOfDay(SWelsTime *pTp)")
content = content.replace("int32_t WelsGetTimeOfDay(SWelsTime *pTp) {\n}", "int32_t WelsGetTimeOfDay(SWelsTime *pTp) {\n    return 0;\n}")

with open("src/user/apps/openh264/common/src/crt_util_safe_x.cpp", "w") as f:
    f.write(content)
