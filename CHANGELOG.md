2.0.0
-----

* Repackaged to pyproject.toml/hatch, library/ flattened to repo root
* Migrated from RPi.GPIO to gpiod/gpiodevice for Pi 5 and Bookworm+ support
* `register_select_pin`/`reset_pin` now also accept a `(LineRequest, offset)` tuple
* Dropped the module-level `__main__` demo, now `examples/test.py`
* Python 3.9 or later

1.4.4
-----

* Bugfix: Set cursor position after creating char

1.4.3
-----

* Added __version__
* Initial commit to Raspbian apt repository

1.4.2
-----

* Added necessary delay to home/clear to avoid the following commands being dropped

1.4.1
-----

* Added LICENSE.txt
* Removed interpreter declaration

1.4.0
-----

* Moved to Stable status
* Added reset_pin support for Display-o-Tron HAT

1.3.1
-----

* Fractional additional delay to prevent weirdness on Pi 2

1.3.0
-----

* Python 3 fix

1.2.0
-----

* Added "home" to reset cursor position
* Call "home" after "clear"

1.1.0
-----

* Animation/custom char support

1.0.0
-----

* Initial release

