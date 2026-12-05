"""Copy the pre-rendered front page to the grader output directory.

The entry is a single pre-rendered newspaper front page (entry.png,
1024x1024) summarising world news from Friday 4 December 2026. This
program only copies that image into the output directory; it performs
no network access and no rendering at grade time.
"""

import os
import shutil


def output_dir():
    """Resolve the output directory: MAKEFUN_OUTPUT_DIR, then /output,
    then the directory containing this script. A relative MAKEFUN_OUTPUT_DIR
    is resolved against the current working directory."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    dst_dir = output_dir()
    os.makedirs(dst_dir, exist_ok=True)
    dst = os.path.join(dst_dir, "entry.png")
    # When the output directory IS the script directory, source and
    # destination are the same file; copying would raise SameFileError.
    if os.path.abspath(src) == os.path.abspath(dst):
        return
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
