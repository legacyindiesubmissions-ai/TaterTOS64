import sys

with open("src/user/apps/openh264/common/src/crt_util_safe_x.cpp", "r") as f:
    content = f.read()

# Let's just stub the whole file entirely since it's just util functions
stubbed = """
#include <stdint.h>
#include <stdarg.h>

#include "crt_util_safe_x.h"

extern "C" {

int32_t WelsSnprintf(char *buffer, int32_t sizeOfBuffer, const char *format, ...) {
    return 0;
}

int32_t WelsVsnprintf(char *buffer, int32_t sizeOfBuffer, const char *format, va_list argptr) {
    return 0;
}

void WelsGetTimeOfDay(SWelsTime *pTp) {
}

int32_t WelsStrftime(char *pBuffer, int32_t iSize, const char *kpFormat, const SWelsTime *kpTp) {
    return 0;
}

uint16_t WelsGetSystemWord() {
    return 0;
}

}
"""

with open("src/user/apps/openh264/common/src/crt_util_safe_x.cpp", "w") as f:
    f.write(stubbed)
