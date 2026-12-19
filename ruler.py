#!/usr/bin/python3
import math
import sys

import cairo
import gi

gi.require_version("Gtk", "3.0")
gi.require_version("Gdk", "3.0")
from gi.repository import Gdk, Gtk

BAR = 48
HANDLE = 68


def input_region(width, height):
    region = cairo.Region(cairo.RectangleInt(0, 0, width, BAR))
    region.union(cairo.RectangleInt(0, BAR, BAR, height - BAR))
    return region


def draw_arm(ctx, length, vertical=False):
    def label(text, center, baseline):
        ctx.save()
        ctx.translate(center, baseline)
        if vertical:
            ctx.scale(-1, 1)
        ctx.move_to(-ctx.text_extents(text).x_advance / 2, 0)
        ctx.show_text(text)
        ctx.restore()

    # Both arms use the inner corner as (0, 0), with ticks pointing inward.
    ctx.set_source_rgb(0.08, 0.12, 0.18)
    ctx.rectangle(0, -BAR, length, BAR)
    ctx.fill()
    ctx.set_source_rgb(0.92, 0.95, 1)
    ctx.set_font_size(12)
    for pos in range(0, length, 5):
        major = pos % 50 == 0
        if major and pos + 20 < length - HANDLE:
            label(str(pos), pos, -28)
        size = 20 if major else 13 if pos % 10 == 0 else 7
        ctx.rectangle(pos, -size, 1, size)
    ctx.fill()

    ctx.set_source_rgb(1, 0.72, 0.27)
    ctx.rectangle(length - HANDLE, -BAR, HANDLE, 25)
    ctx.rectangle(length - 1, -BAR, 1, BAR)
    ctx.fill()
    ctx.set_source_rgb(0.08, 0.12, 0.18)
    ctx.set_font_size(14)
    label(f"{length} px", length - HANDLE / 2, -31)


def paint(ctx, width, height):
    ctx.set_operator(cairo.OPERATOR_CLEAR)
    ctx.paint()
    ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.select_font_face("Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_source_rgb(0.16, 0.22, 0.30)
    ctx.rectangle(0, 0, BAR, BAR)
    ctx.fill()
    ctx.set_source_rgb(1, 1, 1)
    ctx.set_line_width(2)
    ctx.move_to(18, 18)
    ctx.line_to(30, 30)
    ctx.move_to(18, 30)
    ctx.line_to(30, 18)
    ctx.stroke()

    ctx.translate(BAR, BAR)
    draw_arm(ctx, width - BAR)
    ctx.rotate(math.pi / 2)
    ctx.scale(1, -1)
    draw_arm(ctx, height - BAR, vertical=True)


class Ruler(Gtk.Window):
    def __init__(self):
        super().__init__(title="Pixel Ruler")
        self.set_icon_name("pixel-ruler")
        self.set_decorated(False)
        self.set_keep_above(True)
        self.set_app_paintable(True)
        self.set_visual(self.get_screen().get_rgba_visual())
        self.set_default_size(BAR + 600, BAR + 400)
        self.set_size_request(BAR + 100, BAR + 100)
        self.add_events(Gdk.EventMask.BUTTON_PRESS_MASK | Gdk.EventMask.POINTER_MOTION_MASK)
        self.connect("destroy", Gtk.main_quit)
        self.connect("key-press-event", self.key_press)
        self.connect("button-press-event", self.press)
        self.connect("motion-notify-event", self.motion)
        self.connect("size-allocate", self.resize_region)
        self.connect("draw", self.draw_ruler)

    def resize_region(self, widget, allocation):
        self.input_shape_combine_region(input_region(allocation.width, allocation.height))

    def draw_ruler(self, widget, ctx):
        paint(ctx, *self.get_size())
        return True

    def action(self, event):
        width, height = self.get_size()
        if event.x < BAR and event.y < BAR:
            return "pointer"
        if event.x >= width - HANDLE:
            return "e-resize"
        if event.y >= height - HANDLE:
            return "s-resize"
        return "move"

    def motion(self, widget, event):
        cursor = Gdk.Cursor.new_from_name(self.get_display(), self.action(event))
        self.get_window().set_cursor(cursor)

    def press(self, widget, event):
        if event.button != 1 or event.type != Gdk.EventType.BUTTON_PRESS:
            return
        action = self.action(event)
        args = (event.button, int(event.x_root), int(event.y_root), event.time)
        if action == "pointer":
            self.close()
        elif action == "move":
            self.begin_move_drag(*args)
        else:
            edge = Gdk.WindowEdge.EAST if action == "e-resize" else Gdk.WindowEdge.SOUTH
            self.begin_resize_drag(edge, *args)

    def key_press(self, widget, event):
        if event.keyval == Gdk.KEY_Escape:
            self.close()


if __name__ == "__main__":
    if not Gtk.init_check()[0]:
        sys.exit("Pixel Ruler needs access to a desktop display.")
    try:
        gi.require_foreign("cairo")
    except ImportError:
        sys.exit("Install the GTK Cairo bridge with sudo apt install python3-gi-cairo")
    Ruler().show_all()
    Gtk.main()
