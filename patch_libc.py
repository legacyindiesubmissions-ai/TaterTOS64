import sys

with open("src/user/libc/libc.h", "r") as f:
    lines = f.readlines()

new_lines = []
in_extern = False

def insert_extern_c():
    return "#if defined(__cplusplus)\nextern \"C\" {\n#endif\n"

def insert_close_extern_c():
    return "#if defined(__cplusplus)\n}\n#endif\n"

for i, line in enumerate(lines):
    if line.startswith("size_t strlen") and not in_extern:
        new_lines.append(insert_extern_c())
        in_extern = True

    if "operator==" in line and in_extern:
        new_lines.append(insert_close_extern_c())
        in_extern = False

    new_lines.append(line)

if in_extern:
    new_lines.append(insert_close_extern_c())

with open("src/user/libc/libc.h", "w") as f:
    f.writelines(new_lines)
