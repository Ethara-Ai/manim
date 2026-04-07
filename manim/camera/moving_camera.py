"""Defines the MovingCamera class, a camera that can pan and zoom through a scene.

.. SEEALSO::

    :mod:`.moving_camera_scene`
"""

from __future__ import annotations

__all__ = ["MovingCamera"]

from collections.abc import Iterable
from typing import Any, Literal, overload

from cairo import Context

from manim.typing import PixelArray, Point3D, Point3DLike

from .. import config
from ..camera.camera import Camera
from ..constants import DOWN, LEFT, RIGHT, UP
from ..mobject.frame import ScreenRectangle
from ..mobject.mobject import Mobject, _AnimationBuilder
from ..utils.color import WHITE, ManimColor


class MovingCamera(Camera):
    """A camera that follows and matches the size and position of its 'frame', a Rectangle (or similar Mobject).

    The frame defines the region of space the camera displays and can move or resize dynamically.

    .. SEEALSO::

        :class:`.MovingCameraScene`
    """

    def __init__(
        self,
        frame: Mobject | None = None,
        fixed_dimension: int = 0,  # width
        default_frame_stroke_color: ManimColor = WHITE,
        default_frame_stroke_width: int = 0,
        **kwargs: Any,
    ):
        """Frame is a Mobject, (should almost certainly be a rectangle)
        determining which region of space the camera displays
        """
        self.fixed_dimension = fixed_dimension
        self.default_frame_stroke_color = default_frame_stroke_color
        self.default_frame_stroke_width = default_frame_stroke_width
        if frame is None:
            frame = ScreenRectangle(height=config["frame_height"])
            frame.set_stroke(
                self.default_frame_stroke_color,
                self.default_frame_stroke_width,
            )
        self.frame = frame
        super().__init__(**kwargs)

    # TODO, make these work for a rotated frame
    @property
    def frame_height(self) -> float:
        """Returns the height of the frame.

        Returns
        -------
        float
            The height of the frame.
        """
        pass

    @frame_height.setter
    def frame_height(self, frame_height: float) -> None:
        """Sets the height of the frame in MUnits.

        Parameters
        ----------
        frame_height
            The new frame_height.
        """
        pass

    @property
    def frame_width(self) -> float:
        """Returns the width of the frame

        Returns
        -------
        float
            The width of the frame.
        """
        pass

    @frame_width.setter
    def frame_width(self, frame_width: float) -> None:
        """Sets the width of the frame in MUnits.

        Parameters
        ----------
        frame_width
            The new frame_width.
        """
        pass

    @property
    def frame_center(self) -> Point3D:
        """Returns the centerpoint of the frame in cartesian coordinates.

        Returns
        -------
        np.array
            The cartesian coordinates of the center of the frame.
        """
        pass

    @frame_center.setter
    def frame_center(self, frame_center: Point3DLike | Mobject) -> None:
        """Sets the centerpoint of the frame.

        Parameters
        ----------
        frame_center
            The point to which the frame must be moved.
            If is of type mobject, the frame will be moved to
            the center of that mobject.
        """
        pass

    def capture_mobjects(self, mobjects: Iterable[Mobject], **kwargs: Any) -> None:
        # self.reset_frame_center()
        # self.realign_frame_shape()
        super().capture_mobjects(mobjects, **kwargs)

    def get_cached_cairo_context(self, pixel_array: PixelArray) -> None:
        """Since the frame can be moving around, the cairo
        context used for updating should be regenerated
        at each frame.  So no caching.
        """
        pass

    def cache_cairo_context(self, pixel_array: PixelArray, ctx: Context) -> None:
        """Since the frame can be moving around, the cairo
        context used for updating should be regenerated
        at each frame.  So no caching.
        """
        pass

    # def reset_frame_center(self):
    #     self.frame_center = self.frame.get_center()

    # def realign_frame_shape(self):
    #     height, width = self.frame_shape
    #     if self.fixed_dimension == 0:
    #         self.frame_shape = (height, self.frame.width
    #     else:
    #         self.frame_shape = (self.frame.height, width)
    #     self.resize_frame_shape(fixed_dimension=self.fixed_dimension)

    def get_mobjects_indicating_movement(self) -> list[Mobject]:
        """Returns all mobjects whose movement implies that the camera
        should think of all other mobjects on the screen as moving

        Returns
        -------
        list[Mobject]
        """
        return [self.frame]

    @overload
    def auto_zoom(
        self,
        mobjects: Iterable[Mobject],
        margin: float,
        only_mobjects_in_frame: bool,
        animate: Literal[False],
    ) -> Mobject: ...

    @overload
    def auto_zoom(
        self,
        mobjects: Iterable[Mobject],
        margin: float,
        only_mobjects_in_frame: bool,
        animate: Literal[True],
    ) -> _AnimationBuilder: ...

    def auto_zoom(
        self,
        mobjects: Iterable[Mobject],
        margin: float = 0,
        only_mobjects_in_frame: bool = False,
        animate: bool = True,
    ) -> _AnimationBuilder | Mobject:
        """Zooms on to a given array of mobjects (or a singular mobject)
        and automatically resizes to frame all the mobjects.

        .. NOTE::

            This method only works when 2D-objects in the XY-plane are considered, it
            will not work correctly when the camera has been rotated.

        Parameters
        ----------
        mobjects
            The mobject or array of mobjects that the camera will focus on.

        margin
            The width of the margin that is added to the frame (optional, 0 by default).

        only_mobjects_in_frame
            If set to ``True``, only allows focusing on mobjects that are already in frame.

        animate
            If set to ``False``, applies the changes instead of returning the corresponding animation

        Returns
        -------
        Union[_AnimationBuilder, ScreenRectangle]
            _AnimationBuilder that zooms the camera view to a given list of mobjects
            or ScreenRectangle with position and size updated to zoomed position.

        """
        pass

    def _get_bounding_box(
        self, mobjects: Iterable[Mobject], only_mobjects_in_frame: bool
    ) -> tuple[float, float, float, float]:
        pass
