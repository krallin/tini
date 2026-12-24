#!/usr/bin/env python3
import ctypes
import os
import sys

PR_GET_DUMPABLE = 3


def main():
    child = ctypes.CDLL(None).prctl(PR_GET_DUMPABLE, 0, 0, 0, 0)

    # This always succeeds with CAP_SYS_PTRACE, so don't run this test with it.
    try:
        with open("/proc/{0}/environ".format(os.getppid()), "rb") as f:
            f.read()
        parent = 1
    except PermissionError:
        parent = 0

    print("child={0} parent={1}".format(child, parent))
    sys.exit(7)


if __name__ == "__main__":
    main()
