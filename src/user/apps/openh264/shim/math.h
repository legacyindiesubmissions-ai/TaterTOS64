#pragma once
#ifndef _SHIM_MATH_H
#define _SHIM_MATH_H

#include "../../../libc/libc.h"

// Do not redeclare functions with C linkage because libc.h declares them with C++ linkage

#define log __builtin_log
#define ceil __builtin_ceil
#define abs __builtin_abs

#endif
