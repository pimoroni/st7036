import sys
from unittest import mock

import pytest


class MockSpiDev:
    def __init__(self):
        self.max_speed_hz = 0
        self.opened = None
        self.written = []

    def open(self, port, chip_select):
        self.opened = (port, chip_select)

    def xfer(self, data):
        self.written.extend(data)
        return [0] * len(data)


@pytest.fixture(scope="function", autouse=True)
def cleanup():
    yield
    sys.modules.pop("st7036", None)


@pytest.fixture(scope="function")
def spidev():
    module = mock.MagicMock()
    module.SpiDev.side_effect = MockSpiDev
    sys.modules["spidev"] = module
    yield module
    del sys.modules["spidev"]


@pytest.fixture(scope="function")
def gpio():
    """Mock the libgpiod stack used for the register-select and reset pins."""
    gpiodevice = mock.MagicMock()
    gpiodevice.get_pin.side_effect = lambda pin, label, settings: (mock.MagicMock(), pin)
    sys.modules["gpiod"] = mock.MagicMock()
    sys.modules["gpiod.line"] = mock.MagicMock()
    sys.modules["gpiodevice"] = gpiodevice
    yield gpiodevice
    for name in ("gpiod", "gpiod.line", "gpiodevice"):
        sys.modules.pop(name, None)
