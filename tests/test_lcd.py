import pytest


def test_set_contrast_type(gpio, spidev):
    import st7036

    lcd = st7036.st7036(register_select_pin=25)

    with pytest.raises(TypeError):
        lcd.set_contrast("40")


def test_set_contrast_range(gpio, spidev):
    import st7036

    lcd = st7036.st7036(register_select_pin=25)

    with pytest.raises(ValueError):
        lcd.set_contrast(0x40)

    with pytest.raises(ValueError):
        lcd.set_contrast(-1)


def test_set_cursor_position_range(gpio, spidev):
    import st7036

    lcd = st7036.st7036(register_select_pin=25, rows=3, columns=16)

    with pytest.raises(ValueError):
        lcd.set_cursor_position(0, 3)

    with pytest.raises(ValueError):
        lcd.set_cursor_position(16, 0)


def test_set_cursor_position(gpio, spidev):
    import st7036

    lcd = st7036.st7036(register_select_pin=25)
    lcd.spi.written.clear()
    lcd.set_cursor_position(5, 2)

    assert lcd.spi.written[-1] == 0b10000000 | (0x20 + 5)


def test_write(gpio, spidev):
    import st7036

    lcd = st7036.st7036(register_select_pin=25)
    lcd.spi.written.clear()
    lcd.write("Hi")

    assert lcd.spi.written == [ord("H"), ord("i")]


def test_create_animation_position(gpio, spidev):
    import st7036

    lcd = st7036.st7036(register_select_pin=25)

    with pytest.raises(ValueError):
        lcd.create_animation(8, [[0] * 8], 1)


def test_create_animation_map(gpio, spidev):
    import st7036

    lcd = st7036.st7036(register_select_pin=25)

    with pytest.raises(ValueError):
        lcd.create_animation(0, "not a list", 1)

    with pytest.raises(ValueError):
        lcd.create_animation(0, [[0] * 4], 1)


def test_create_animation(gpio, spidev):
    import st7036

    lcd = st7036.st7036(register_select_pin=25)
    frames = [[i] * 8 for i in range(4)]
    lcd.create_animation(0, frames, 4)

    assert lcd.animations[0] == [frames, 4]


def test_reset(gpio, spidev):
    import st7036

    lcd = st7036.st7036(register_select_pin=25, reset_pin=12)
    lines, _ = lcd.reset_pin
    lines.set_value.reset_mock()
    lcd.reset()

    assert lines.set_value.call_count == 2


def test_reset_without_pin(gpio, spidev):
    import st7036

    lcd = st7036.st7036(register_select_pin=25)
    lcd.reset()
