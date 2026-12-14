from .mod01_linux import MODULE as MOD01
from .mod02_networking import MODULE as MOD02
from .mod03_git import MODULE as MOD03
from .mod04_docker import MODULE as MOD04
from .mod05_cicd import MODULE as MOD05
from .mod06_iac import MODULE as MOD06
from .mod07_k8s import MODULE as MOD07
from .mod08_monitoring import MODULE as MOD08

MODULES = [MOD01, MOD02, MOD03, MOD04, MOD05, MOD06, MOD07, MOD08]

LESSON_INDEX = {}
for mod in MODULES:
    for lesson in mod["lessons"]:
        LESSON_INDEX[lesson["slug"]] = (mod, lesson)

