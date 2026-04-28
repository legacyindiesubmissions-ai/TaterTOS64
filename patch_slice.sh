#!/bin/bash
sed -i 's/PRId64/"d"/g' src/user/apps/openh264/decoder/core/src/decode_slice.cpp
