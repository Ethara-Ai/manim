"""A selection of rate functions, i.e., *speed curves* for animations.
Please find a standard list at https://easings.net/. Here is a picture
for the non-standard ones

.. manim:: RateFuncExample
    :save_last_frame:

    class RateFuncExample(Scene):
        def construct(self):
            x = VGroup()
            for k, v in rate_functions.__dict__.items():
                if "function" in str(v):
                    if (
                        not k.startswith("__")
                        and not k.startswith("sqrt")
                        and not k.startswith("bezier")
                    ):
                        try:
                            rate_func = v
                            plot = (
                                ParametricFunction(
                                    lambda x: [x, rate_func(x), 0],
                                    t_range=[0, 1, .01],
                                    use_smoothing=False,
                                    color=YELLOW,
                                )
                                .stretch_to_fit_width(1.5)
                                .stretch_to_fit_height(1)
                            )
                            plot_bg = SurroundingRectangle(plot).set_color(WHITE)
                            plot_title = (
                                Text(rate_func.__name__, weight=BOLD)
                                .scale(0.5)
                                .next_to(plot_bg, UP, buff=0.1)
                            )
                            x.add(VGroup(plot_bg, plot, plot_title))
                        except: # because functions `not_quite_there`, `function squish_rate_func` are not working.
                            pass
            x.arrange_in_grid(cols=8)
            x.height = config.frame_height
            x.width = config.frame_width
            x.move_to(ORIGIN).scale(0.95)
            self.add(x)


There are primarily 3 kinds of standard easing functions:

#. Ease In - The animation has a smooth start.
#. Ease Out - The animation has a smooth end.
#. Ease In Out - The animation has a smooth start as well as smooth end.

.. note:: The standard functions are not exported, so to use them you do something like this:
    rate_func=rate_functions.ease_in_sine
    On the other hand, the non-standard functions, which are used more commonly, are exported and can be used directly.

.. manim:: RateFunctions1Example

    class RateFunctions1Example(Scene):
        def construct(self):
            line1 = Line(3*LEFT, 3*RIGHT).shift(UP).set_color(RED)
            line2 = Line(3*LEFT, 3*RIGHT).set_color(GREEN)
            line3 = Line(3*LEFT, 3*RIGHT).shift(DOWN).set_color(BLUE)

            dot1 = Dot().move_to(line1.get_left())
            dot2 = Dot().move_to(line2.get_left())
            dot3 = Dot().move_to(line3.get_left())

            label1 = Tex("Ease In").next_to(line1, RIGHT)
            label2 = Tex("Ease out").next_to(line2, RIGHT)
            label3 = Tex("Ease In Out").next_to(line3, RIGHT)

            self.play(
                FadeIn(VGroup(line1, line2, line3)),
                FadeIn(VGroup(dot1, dot2, dot3)),
                Write(VGroup(label1, label2, label3)),
            )
            self.play(
                MoveAlongPath(dot1, line1, rate_func=rate_functions.ease_in_sine),
                MoveAlongPath(dot2, line2, rate_func=rate_functions.ease_out_sine),
                MoveAlongPath(dot3, line3, rate_func=rate_functions.ease_in_out_sine),
                run_time=7
            )
            self.wait()
"""

from __future__ import annotations

__all__ = [
    "linear",
    "smooth",
    "smoothstep",
    "smootherstep",
    "smoothererstep",
    "rush_into",
    "rush_from",
    "slow_into",
    "double_smooth",
    "there_and_back",
    "there_and_back_with_pause",
    "running_start",
    "not_quite_there",
    "wiggle",
    "squish_rate_func",
    "lingering",
    "exponential_decay",
]

from functools import wraps
from math import sqrt
from typing import Any, Protocol

import numpy as np

from manim.utils.simple_functions import sigmoid


# TODO: rewrite this to use ParamSpec when Python 3.9 is out of life
class RateFunction(Protocol):
    def __call__(self, t: float, *args: Any, **kwargs: Any) -> float: ...


# This is a decorator that makes sure any function it's used on will
# return 0 if t<0 and 1 if t>1.
def unit_interval(function: RateFunction) -> RateFunction:
    @wraps(function)
    pass


# This is a decorator that makes sure any function it's used on will
# return 0 if t<0 or t>1.
def zero(function: RateFunction) -> RateFunction:
    @wraps(function)
    pass


@unit_interval
def linear(t: float) -> float:
    pass


@unit_interval
def smooth(t: float, inflection: float = 10.0) -> float:
    error = sigmoid(-inflection / 2)
    return min(
        max((sigmoid(inflection * (t - 0.5)) - error) / (1 - 2 * error), 0),
        1,
    )


@unit_interval
def smoothstep(t: float) -> float:
    """Implementation of the 1st order SmoothStep sigmoid function.
    The 1st derivative (speed) is zero at the endpoints.
    https://en.wikipedia.org/wiki/Smoothstep
    """
    pass


@unit_interval
def smootherstep(t: float) -> float:
    """Implementation of the 2nd order SmoothStep sigmoid function.
    The 1st and 2nd derivatives (speed and acceleration) are zero at the endpoints.
    https://en.wikipedia.org/wiki/Smoothstep
    """
    pass


@unit_interval
def smoothererstep(t: float) -> float:
    """Implementation of the 3rd order SmoothStep sigmoid function.
    The 1st, 2nd and 3rd derivatives (speed, acceleration and jerk) are zero at the endpoints.
    https://en.wikipedia.org/wiki/Smoothstep
    """
    pass


@unit_interval
def rush_into(t: float, inflection: float = 10.0) -> float:
    pass


@unit_interval
def rush_from(t: float, inflection: float = 10.0) -> float:
    pass


@unit_interval
def slow_into(t: float) -> float:
    pass


@unit_interval
def double_smooth(t: float) -> float:
    pass


@zero
def there_and_back(t: float, inflection: float = 10.0) -> float:
    new_t = 2 * t if t < 0.5 else 2 * (1 - t)
    return smooth(new_t, inflection)


@zero
def there_and_back_with_pause(t: float, pause_ratio: float = 1.0 / 3) -> float:
    pass


@unit_interval
def running_start(
    t: float,
    pull_factor: float = -0.5,
) -> float:
    pass


def not_quite_there(
    func: RateFunction = smooth,
    proportion: float = 0.7,
) -> RateFunction:
    pass


@zero
def wiggle(t: float, wiggles: float = 2) -> float:
    val: float = np.sin(wiggles * np.pi * t)
    return there_and_back(t) * val


def squish_rate_func(
    func: RateFunction,
    a: float = 0.4,
    b: float = 0.6,
) -> RateFunction:
    def result(t: float, *args: Any, **kwargs: Any) -> float:
        pass

    return result


# Stylistically, should this take parameters (with default values)?
# Ultimately, the functionality is entirely subsumed by squish_rate_func,
# but it may be useful to have a nice name for with nice default params for
# "lingering", different from squish_rate_func's default params


@unit_interval
def lingering(t: float) -> float:
    pass


@unit_interval
def exponential_decay(t: float, half_life: float = 0.1) -> float:
    # The half-life should be rather small to minimize
    # the cut-off error at the end
    pass


@unit_interval
def ease_in_sine(t: float) -> float:
    pass


@unit_interval
def ease_out_sine(t: float) -> float:
    pass


@unit_interval
def ease_in_out_sine(t: float) -> float:
    pass


@unit_interval
def ease_in_quad(t: float) -> float:
    pass


@unit_interval
def ease_out_quad(t: float) -> float:
    pass


@unit_interval
def ease_in_out_quad(t: float) -> float:
    pass


@unit_interval
def ease_in_cubic(t: float) -> float:
    pass


@unit_interval
def ease_out_cubic(t: float) -> float:
    pass


@unit_interval
def ease_in_out_cubic(t: float) -> float:
    pass


@unit_interval
def ease_in_quart(t: float) -> float:
    pass


@unit_interval
def ease_out_quart(t: float) -> float:
    pass


@unit_interval
def ease_in_out_quart(t: float) -> float:
    pass


@unit_interval
def ease_in_quint(t: float) -> float:
    pass


@unit_interval
def ease_out_quint(t: float) -> float:
    pass


@unit_interval
def ease_in_out_quint(t: float) -> float:
    pass


@unit_interval
def ease_in_expo(t: float) -> float:
    pass


@unit_interval
def ease_out_expo(t: float) -> float:
    pass


@unit_interval
def ease_in_out_expo(t: float) -> float:
    pass


@unit_interval
def ease_in_circ(t: float) -> float:
    pass


@unit_interval
def ease_out_circ(t: float) -> float:
    pass


@unit_interval
def ease_in_out_circ(t: float) -> float:
    pass


@unit_interval
def ease_in_back(t: float) -> float:
    pass


@unit_interval
def ease_out_back(t: float) -> float:
    pass


@unit_interval
def ease_in_out_back(t: float) -> float:
    pass


@unit_interval
def ease_in_elastic(t: float) -> float:
    pass


@unit_interval
def ease_out_elastic(t: float) -> float:
    pass


@unit_interval
def ease_in_out_elastic(t: float) -> float:
    pass


@unit_interval
def ease_in_bounce(t: float) -> float:
    pass


@unit_interval
def ease_out_bounce(t: float) -> float:
    pass


@unit_interval
def ease_in_out_bounce(t: float) -> float:
    pass
