import sys
import time
from setuptools import setup
from setuptools.command.build import build

class local_build(build):
    def run(self) -> None:
        print("pkg2 build start", file=sys.stderr)
        time.sleep(120)
        print("pkg2 build end", file=sys.stderr)

setup(
    name="pkg2",
    cmdclass={
        "build": local_build,
    },
)
