#pragma once
#ifndef _SHIM_STRING_H
#define _SHIM_STRING_H

#include "../../../libc/libc.h"

// Just macro to avoid linkage issues
#define memset __builtin_memset
#define memcpy __builtin_memcpy
#define memmove __builtin_memmove
#define memcmp __builtin_memcmp
#define strlen __builtin_strlen
#define strcpy __builtin_strcpy
#define strncpy __builtin_strncpy
#define strcmp __builtin_strcmp
#define strncmp __builtin_strncmp
#define strcat __builtin_strcat
#define strncat __builtin_strncat
#define strchr __builtin_strchr
#define strrchr __builtin_strrchr
#define strstr __builtin_strstr
#define strdup __builtin_strdup

#endif
