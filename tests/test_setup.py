from unittest import mock


def test_setup(gpio, spidev):
    import st7036

    lcd = st7036.st7036(register_select_pin=25)

    assert lcd.spi.opened == (0, 0)
    assert lcd.rows == 3
    assert lcd.columns == 16
    assert lcd.row_offsets == [0x00, 0x10, 0x20]
    assert lcd.reset_pin is None
    assert gpio.get_pin.call_count == 1
    assert lcd.register_select_pin[1] == 25


def test_setup_with_reset_pin(gpio, spidev):
    import st7036

    lcd = st7036.st7036(register_select_pin=25, reset_pin=12)

    assert lcd.reset_pin[1] == 12
    assert gpio.get_pin.call_count == 2


def test_setup_accepts_lines_offset_tuple(gpio, spidev):
    import st7036

    lines = mock.MagicMock()
    lcd = st7036.st7036(register_select_pin=(lines, 3))

    assert lcd.register_select_pin == (lines, 3)
    gpio.get_pin.assert_not_called()


def test_row_offsets(gpio, spidev):
    import st7036

    assert st7036.st7036(register_select_pin=25, rows=1).row_offsets == [0x00]
    assert st7036.st7036(register_select_pin=25, rows=2).row_offsets == [0x00, 0x40]
