"""Re-export Coqui Synthesizer compatible with coqui-tts (IDIAP fork).

The previous copy of TTS.utils.synthesizer targeted an older Coqui layout
(TTS.tts.utils.synthesis helpers that no longer exist in current packages).
"""
from TTS.utils.synthesizer import Synthesizer

__all__ = ["Synthesizer"]
