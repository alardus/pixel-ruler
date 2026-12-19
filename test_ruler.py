import cairo

from ruler import BAR, input_region, paint


def test_ruler():
    width, height = BAR + 603, BAR + 407
    region = input_region(width, height)
    surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, width, height)
    paint(cairo.Context(surface), width, height)
    data = surface.get_data()

    def pixel(x, y):
        offset = y * surface.get_stride() + x * 4
        return bytes(data[offset:offset + 4])

    assert not region.contains_point(BAR, BAR)
    assert pixel(BAR, BAR) == bytes(4)
    for x, y in [(width - 1, BAR - 1), (BAR - 1, height - 1)]:
        assert region.contains_point(x, y)
        assert pixel(x, y) != bytes(4)
    for pos in range(0, 400, 50):
        assert pixel(BAR + pos, BAR - 18) == pixel(BAR - 18, BAR + pos)
        assert pixel(BAR + pos, BAR - 18) != pixel(BAR + pos + 1, BAR - 18)


if __name__ == "__main__":
    test_ruler()
