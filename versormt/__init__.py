"""
versorMT: translation between any two of 10 European languages.

    from versormt import Translator

    translator = Translator.from_pretrained("versorMT-EU10")
    translator.translate("Where is the train station?", src="en", tgt="pl")
"""

from importlib.metadata import PackageNotFoundError, version

from versormt.translator import Translator

try:
    __version__ = version("versormt")
except PackageNotFoundError:  # running from a source tree that isn't installed
    __version__ = "unknown"

__all__ = ["Translator", "__version__"]
