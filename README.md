# ST7036

[![Build Status](https://img.shields.io/github/actions/workflow/status/pimoroni/st7036/test.yml?branch=master)](https://github.com/pimoroni/st7036/actions/workflows/test.yml)
[![Coverage Status](https://coveralls.io/repos/github/pimoroni/st7036/badge.svg?branch=master)](https://coveralls.io/github/pimoroni/st7036?branch=master)
[![PyPi Package](https://img.shields.io/pypi/v/st7036.svg)](https://pypi.python.org/pypi/st7036)
[![Python Versions](https://img.shields.io/pypi/pyversions/st7036.svg)](https://pypi.python.org/pypi/st7036)

Driver for ST7036-based character LCD displays, as used on the Display-o-Tron 3000 and Display-o-Tron HAT.

# Pre-requisites

You must enable:

* spi: `sudo raspi-config nonint do_spi 0`

You can optionally run `sudo raspi-config` or the graphical Raspberry Pi Configuration UI to enable interfaces.

# Installing

Stable library from PyPi:

* Just run `python3 -m pip install st7036`

In most cases you'll need to run this in a virtual Python environment.

Latest/development library from GitHub:

* `git clone https://github.com/pimoroni/st7036`
* `cd st7036`
* `./install.sh --unstable`

# Usage

```python
import st7036

lcd = st7036.st7036(register_select_pin=25, rows=3, columns=16)
lcd.set_contrast(40)
lcd.clear()
lcd.write("Hello World")
```

`register_select_pin` and `reset_pin` accept either a BCM pin number or a `(gpiod.LineRequest, offset)` tuple, so a caller that already owns a line request can pass it straight in.
