from __future__ import annotations

from collections.abc import Callable
from typing import TYPE_CHECKING, Any

from .. import config, logger
from ..utils.hashing import get_hash_from_play_call

__all__ = ["handle_caching_play"]

if TYPE_CHECKING:
    from manim.renderer.opengl_renderer import OpenGLRenderer
    from manim.scene.scene import Scene


def handle_caching_play(func: Callable[..., None]) -> Callable[..., None]:
    """Decorator that returns a wrapped version of func that will compute
    the hash of the play invocation.

    The returned function will act according to the computed hash: either skip
    the animation because it's already cached, or let the invoked function
    play normally.

    Parameters
    ----------
    func
        The play like function that has to be written to the video file stream.
        Take the same parameters as `scene.play`.
    """
    pass
