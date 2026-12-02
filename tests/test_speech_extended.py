import threading
from unittest.mock import MagicMock

import pytest

from kinito.speech import SpeechMixin


class SpeechStub(SpeechMixin):
    pass


@pytest.fixture
def speech():
    stub = SpeechStub()
    stub.talking = False
    stub._awaiting_response = False
    stub._bubble_close_timer = None
    stub.root = MagicMock()
    stub.root.after = MagicMock()
    stub.root.after_cancel = MagicMock()
    stub.play_mp3 = MagicMock()
    return stub


@pytest.mark.parametrize(
    "prompt,width",
    [
        ("", 15),
        ("What is your favorite color?", 22),
        ("x" * 120, 40),
    ],
)
def test_get_entry_char_width_bounds(speech, prompt, width):
    assert speech.get_entry_char_width(prompt) <= 40
    assert speech.get_entry_char_width(prompt) >= 15


def test_is_busy_with_speech_when_talking(speech):
    speech.talking = True
    assert speech._is_busy_with_speech() is True


def test_is_busy_when_awaiting_response(speech):
    speech._awaiting_response = True
    assert speech._is_busy_with_speech() is True


def test_load_available_voices_empty_without_balcon(speech):
    with pytest.MonkeyPatch.context() as mp:
        mp.setattr("kinito.speech.os.path.isfile", lambda p: False)
        voices = speech._load_available_voices()
    assert voices == set()


def test_cancel_bubble_close_timer(speech):
    speech._bubble_close_timer = 99
    speech._cancel_bubble_close_timer()
    speech.root.after_cancel.assert_called_once_with(99)
    assert speech._bubble_close_timer is None


@pytest.mark.parametrize("whisper", [True, False])
def test_poem_sprite_mode(speech, whisper):
    speech._speech_epoch = 0
    speech._speech_lock = threading.Lock()
    speech._run_tts = MagicMock(return_value=True)
    voices = speech.VOICE_WHISPER_CANDIDATES if whisper else speech.VOICE_NORMAL_CANDIDATES

    speech.speak("poem line", long_bubble=True, voice_candidates=voices)
    speech._speech_thread.join(timeout=2)

    assert not speech._speech_thread.is_alive()
    assert speech._talk_sprite_mode == ("standing" if whisper else "talking")


def test_speak_whisper_forwards_accompaniment(speech):
    speech._speech_epoch = 0
    speech._speech_lock = threading.Lock()
    speech._run_tts = MagicMock(return_value=True)

    speech.speak_whisper(
        "poem line",
        long_bubble=True,
        speech_accompaniment_path="music.mp3",
        speech_accompaniment_volume=0.4,
    )
    speech._speech_thread.join(timeout=2)

    assert not speech._speech_thread.is_alive()
