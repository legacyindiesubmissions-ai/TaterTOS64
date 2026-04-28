#!/bin/bash
sed -i '34i\
// Thread-local storage shim for stb_image\
extern "C" void *__emutls_get_address(void *arg) {\
    return (void *)0;\
}\
' src/user/apps/tatersurf.c
