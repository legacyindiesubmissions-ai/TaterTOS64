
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

int32_t WelsGetTimeOfDay(SWelsTime *pTp) {
    return 0;
}

int32_t WelsStrftime(char *pBuffer, int32_t iSize, const char *kpFormat, const SWelsTime *kpTp) {
    return 0;
}

uint16_t WelsGetSystemWord() {
    return 0;
}

}
