try:
    from importlib.metadata import version, PackageNotFoundError
except ImportError:  # Python < 3.8
    __version__ = "local"
else:
    try:
        __version__ = version("slurmzy")
    except PackageNotFoundError:
        __version__ = "local"

from . import sbatch
from . import job_stats
from . import ext

__all__ = [
    "sbatch",
    "job_stats",
    "ext",
]

