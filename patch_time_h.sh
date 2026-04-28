#!/bin/bash
cat << 'APP' > src/user/apps/openh264/shim/time.h
#ifndef _SHIM_TIME_H_2
#define _SHIM_TIME_H_2
#include <stdint.h>
#include <stddef.h>

#ifndef _TIMEVAL_DEFINED
#define _TIMEVAL_DEFINED
struct timeval {
    long tv_sec;
    long tv_usec;
};
#endif

extern "C" int gettimeofday(struct timeval *tv, void *tz);

#ifndef _TM_DEFINED
#define _TM_DEFINED
struct tm {
    int tm_sec;
    int tm_min;
    int tm_hour;
    int tm_mday;
    int tm_mon;
    int tm_year;
    int tm_wday;
    int tm_yday;
    int tm_isdst;
    long tm_gmtoff;
    const char *tm_zone;
};
#endif

typedef size_t time_t;

extern "C" {
struct tm *localtime(const time_t *timep);
size_t strftime(char *s, size_t max, const char *format, const struct tm *tm);
}
#endif
APP
