#!/usr/bin/env python3

import sys
import os

def ico_checker(input_path):

    contents = None
    with open(input_path, mode="rb") as f:
        contents = f.read()

    if len(contents) < 6:
        return False

    if contents[0] == 0x00 and contents[1] == 0x00 and contents[2] == 0x01 and contents[3] == 0x00:
        return True

    return False

if __name__ == "__main__":

    if len(sys.argv) < 2:
        print("Missing input param")
        sys.exit(2)

    if not ico_checker(sys.argv[1]):
        print("ICO not detected")
        sys.exit(1)
    print("ICO detected")
