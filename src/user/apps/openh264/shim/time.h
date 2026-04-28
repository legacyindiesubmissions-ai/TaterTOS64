#pragma once
#ifndef _SHIM_TIME_H
#define _SHIM_TIME_H

#include "../../../libc/libc.h"

#ifdef __cplusplus
extern "C" {
#endif

struct timeval {
    long tv_sec;
    long tv_usec;
};
int gettimeofday(struct timeval *tv, void *tz);

#ifdef __cplusplus
}
#endif

#endif
