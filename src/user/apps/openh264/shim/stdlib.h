#pragma once
#ifndef _SHIM_STDLIB_H
#define _SHIM_STDLIB_H

#include "../../../libc/libc.h"

#define malloc __builtin_malloc
#define calloc __builtin_calloc
#define realloc __builtin_realloc
#define free __builtin_free
#define abs __builtin_abs
#define labs __builtin_labs
#define llabs __builtin_llabs
#define abort __builtin_abort

#endif
