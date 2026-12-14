#!/usr/bin/env python3

import sys

def downcase_it(text):
    return text.lower()

count = len(sys.argv) - 1
if count == 0:
    print("none")
else:
    for par in sys.argv[1:]:
        print(downcase_it(par))
