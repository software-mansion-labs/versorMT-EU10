"""
versorMT-EU10: translation between any two of 10 European languages.

    from versormt_eu10 import Translator

    translator = Translator.from_pretrained()
    translator.translate("Where is the train station?", src="en", tgt="pl")
"""

from importlib.metadata import PackageNotFoundError, version

from versormt_eu10.translator import Translator

try:
    __version__ = version("versormt-eu10")
except PackageNotFoundError:  # running from a source tree that isn't installed
    __version__ = "unknown"

__all__ = ["Translator", "__version__"]
