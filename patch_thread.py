import sys

with open("src/user/apps/openh264/wels_thread_stubs.cpp", "r") as f:
    content = f.read()

content = content.replace("return (WELS_THREAD_HANDLE)0;", "pthread_t dummy;\n    memset(&dummy, 0, sizeof(dummy));\n    return dummy;")

with open("src/user/apps/openh264/wels_thread_stubs.cpp", "w") as f:
    f.write(content)
