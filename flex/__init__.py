"""
Flex
"""

# Standard libraries
from importlib.metadata import version

__version__ = version("flex")
VERSION = __version__

from flex.core import load  # NOQA
