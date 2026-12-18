import os
from pathlib import Path

PROTECTED_ROOTS = (
    Path(r"D:\SICKnasty Suite"),
    Path(r"D:\xEdit 4.1.5q"),
    Path(r"F:\Claude\backup\Private Account Files"),
    Path(r"D:\Claude\_lightbox"),
)


def get_blender_exe() -> Path:
    value = os.environ.get("LIBNASTY_BLENDER_EXE", "").strip()
    if value:
        return Path(value)
    return Path(r"C:\Program Files\Blender Foundation\Blender\blender.exe")


def get_asset_staging_dir() -> Path:
    value = os.environ.get("LIBNASTY_ASSET_STAGING", "").strip()
    if value:
        return Path(value)
    return Path(r"F:\Claude\Claude outputs")


def is_protected_path(target: Path) -> bool:
    resolved = target.resolve()
    for root in PROTECTED_ROOTS:
        try:
            resolved.relative_to(root.resolve())
            return True
        except ValueError:
            continue
    return False


def resolve_config() -> dict[str, str]:
    return {
        "author": "kcissicknasty",
        "suite": "SICKnasty Suite",
        "blender_exe": str(get_blender_exe()),
        "asset_staging": str(get_asset_staging_dir()),
    }
