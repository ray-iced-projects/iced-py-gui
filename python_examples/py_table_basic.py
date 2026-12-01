#!/usr/bin/env python3
"""
Table demo
"""

from icedpygui import (
    add_pick_list,
    add_sash_style,
    add_table_basic,
    add_text_format,
    add_text,
    Color,
    Column,
    Container,
    ContainerStyleStd,
    add_container_style,
    Row,
    start_session,
    update_widget,
    window_theme_names,
    Window,
    WindowParam,
    )


column_widths = [100.0] * 4
width = sum(column_widths)

header = ["zero", "one", "two", "three"]

# The table basic only takes a str value but
# these can easily be converted
# using something like the to_str() below.
body = [
    [0.0, 1.0, 2.0, 3.0],
    [0.0, 2.0, 4.0, 6.0],
    [0.0, 3.0, 6.0, 9.0],
    [0.0, 4.0, 8.0, 12.0],
    [0.0, 5.0, 10.0, 15.0],
    [0.0, 6.0, 12.0, 18.0],
    [0.0, 7.0, 14.0, 21.0],
    [0.0, 8.0, 16.0, 24.0],
    [0.0, 9.0, 18.0, 27.0],
    [0.0, 10.0, 20.0, 30.0],
    [0.0, 11.0, 22.0, 33.0],
]
footer = ["f", "f", "f", "f"]


def to_str(data: list[list[float]]) -> list[list[str]]:
    """Convert float data to str"""
    return [[str(cell) for cell in row] for row in data]

# fill has to be true if any alignment is used
text_format = add_text_format(align_center=True, fill=True, size=14.0)

tbl_comment_text = add_text_format(align_center_left=True, width=width)

def on_theme_select(_pl_id: int, theme: str):
    """Changes the window theme"""
    update_widget(wnd_id, WindowParam.Theme, theme)


# Add the window
with Window(
        title="Table Basic Demo",
        size=(1000, 600),
        center=True) as wnd_id:

    with Column(fill=True, padding=[20.0]):
        add_pick_list(
            options=window_theme_names(),
            placeholder="Select a Theme",
            on_select=on_theme_select)

        # Add the container for centering the table
        with Container(fill=True, align_center=True):
            with Row(spacing=50.0):
                with Column():
                    add_text(content=("The basic table is added with some minimal "
                                      "or common settings."),
                             format_id=tbl_comment_text)

                    add_table_basic(
                        header=header,
                        header_text_format_id=text_format,
                        body=to_str(body),
                        body_row_highlight=True,
                        body_text_format_id=text_format,
                        footer=footer,
                        footer_text_format_id=text_format,
                        column_widths=column_widths,
                        scrollable_height=250.0,
                        )

                with Column():
                    add_text(content=("The basic table is added with some "
                                      "over the top styling.:)\n"
                                      "NOTE: Custom colors don't adhere to theme changes,"
                                      "so some components might not be visible if light "
                                      "themes are chosen.  You could use your own theme "
                                      "based colors."),
                             format_id=tbl_comment_text)

                    sash_style_id = add_sash_style(bkg_color=Color.YELLOW)

                    body_style_id = add_container_style(bkg_color=Color.DARK_BLUE,
                                                        border_color=Color.LIGHT_BLUE,
                                                        border_width=1.0)

                    footer_style_id = add_container_style(bkg_color=Color.DARK_GREEN)

                    add_table_basic(
                        header=header,
                        header_text_format_id=text_format,
                        header_container_style_std=ContainerStyleStd.Primary,
                        header_sash_style_id=sash_style_id,
                        body=to_str(body),
                        body_text_format_id=text_format,
                        body_sash_style_id=sash_style_id,
                        body_container_style_id=body_style_id,
                        footer=footer,
                        footer_text_format_id=text_format,
                        footer_sash_style_id=sash_style_id,
                        footer_container_style_id=footer_style_id,
                        column_widths=column_widths,
                        scrollable_height=250.0,
                        )


# Required to be the last widget sent to Iced,  If you start the program
# and nothing happens, it might mean you forgot to add this command.
start_session()
