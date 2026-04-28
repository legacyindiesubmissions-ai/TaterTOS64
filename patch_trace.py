import sys

with open("src/user/apps/openh264/common/src/welsCodecTrace.cpp", "r") as f:
    content = f.read()

stub = """
#include "welsCodecTrace.h"

extern "C" {
void WelsLog(TagLogContext *ctx, int level, const char *fmt, ...) {
    // stubbed entirely
}
}
"""

with open("src/user/apps/openh264/common/src/welsCodecTrace.cpp", "w") as f:
    f.write(stub)
