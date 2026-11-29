"""Draw a one-page newspaper front page for 29 November 2026.

The picture is built entirely in memory with Pillow and saved as a PNG.
Nothing here reads the network, the clock, or any random source, so the
same command always writes the same bytes to the same path.

Layout, top to bottom:
  * a large title, then a black date band carrying the masthead date
  * a one-line standfirst under a double rule
  * a left-hand news grid with seven stories (Spain leads, largest)
  * a right-hand "In brief" strip with three short items
  * a footer line naming the edition and the rendering method
"""

import argparse
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
MARGIN = 30
RIGHT = PAGE - MARGIN
CONTENT_W = RIGHT - MARGIN

PAPER = (251, 246, 233)
INK = (17, 17, 17)
FAINT = (90, 84, 70)
RED = (166, 30, 30)
BLUE = (29, 78, 122)
RULE = (60, 58, 52)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
SERIF_BOLD = FONT_DIR / "DejaVuSerif-Bold.ttf"
SERIF = FONT_DIR / "DejaVuSerif.ttf"
SANS_BOLD = FONT_DIR / "DejaVuSans-Bold.ttf"
SANS = FONT_DIR / "DejaVuSans.ttf"


def load_font(path, size):
    """Return a TrueType font, or Pillow's built-in bitmap font."""
    try:
        return ImageFont.truetype(str(path), size)
    except Exception:
        return ImageFont.load_default()


def wrap(draw, text, font, max_width):
    """Split text into lines that fit max_width, word by word."""
    lines = []
    for paragraph in text.split("\n"):
        current = ""
        for word in paragraph.split():
            trial = (current + " " + word).strip()
            if draw.textlength(trial, font=font) <= max_width or not current:
                current = trial
            else:
                lines.append(current)
                current = word
        if current:
            lines.append(current)
    return lines


def draw_wrapped(draw, x, y, text, font, max_width, leading, fill=INK):
    """Draw wrapped text starting at (x, y); return the y below it."""
    for line in wrap(draw, text, font, max_width):
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def draw_rule(draw, x, y, width, weight=2, fill=RULE):
    draw.rectangle([x, y, x + width - 1, y + weight - 1], fill=fill)
    return y + weight


def draw_story(draw, box, kicker, headline, body, accent=RED,
                head_size=20, body_size=15):
    """Draw one bordered news block inside box (x, y, w, h)."""
    x, y, w, h = box
    draw.rectangle([x, y, x + w - 1, y + h - 1], outline=INK, width=2)
    draw.rectangle([x, y, x + w - 1, y + 5], fill=accent)
    pad = 14
    inner_x = x + pad
    inner_w = w - 2 * pad
    cursor = y + 14
    kick_font = load_font(SANS_BOLD, 13)
    draw.text((inner_x, cursor), kicker.upper(), font=kick_font, fill=accent)
    cursor += 20
    head_font = load_font(SERIF_BOLD, head_size)
    cursor = draw_wrapped(draw, inner_x, cursor, headline, head_font,
                          inner_w, head_size + 4)
    cursor += 6
    draw_rule(draw, inner_x, cursor, inner_w, weight=1)
    cursor += 8
    body_font = load_font(SERIF, body_size)
    draw_wrapped(draw, inner_x, cursor, body, body_font, inner_w,
                 body_size + 3)


def draw_lead(draw, box, kicker, headline, body):
    """Draw the lead story: same frame, but a bigger headline and deck."""
    x, y, w, h = box
    draw.rectangle([x, y, x + w - 1, y + h - 1], outline=INK, width=3)
    draw.rectangle([x, y, x + w - 1, y + 7], fill=RED)
    pad = 18
    inner_x = x + pad
    inner_w = w - 2 * pad
    cursor = y + 20
    kick_font = load_font(SANS_BOLD, 15)
    draw.text((inner_x, cursor), kicker.upper(), font=kick_font, fill=RED)
    cursor += 24
    head_font = load_font(SERIF_BOLD, 34)
    cursor = draw_wrapped(draw, inner_x, cursor, headline, head_font,
                          inner_w, 38)
    cursor += 8
    draw_rule(draw, inner_x, cursor, inner_w, weight=2)
    cursor += 10
    body_font = load_font(SERIF, 17)
    draw_wrapped(draw, inner_x, cursor, body, body_font, inner_w, 21)


def draw_brief(draw, x, y, width, number, headline, body):
    """Draw one short item in the side strip; return the y below it."""
    num_font = load_font(SANS_BOLD, 13)
    draw.text((x, y), number, font=num_font, fill=BLUE)
    head_font = load_font(SERIF_BOLD, 20)
    y = draw_wrapped(draw, x, y + 20, headline, head_font, width, 24)
    y += 4
    body_font = load_font(SERIF, 16)
    y = draw_wrapped(draw, x, y, body, body_font, width, 21, fill=FAINT)
    return y + 10


def build_page():
    """Compose the whole front page and return the Pillow image."""
    img = Image.new("RGB", (PAGE, PAGE), PAPER)
    draw = ImageDraw.Draw(img)

    # Outer frame.
    draw.rectangle([10, 10, PAGE - 11, PAGE - 11], outline=INK, width=3)
    draw.rectangle([16, 16, PAGE - 17, PAGE - 17], outline=RULE, width=1)

    # Title.
    title_font = load_font(SERIF_BOLD, 56)
    title = "THE WORLD IN ONE PAGE"
    title_w = draw.textlength(title, font=title_font)
    draw.text(((PAGE - title_w) / 2, 34), title, font=title_font, fill=INK)

    # Masthead date band: the date is the most prominent line on the page.
    draw.rectangle([MARGIN, 108, RIGHT - 1, 151], fill=INK)
    date_font = load_font(SANS_BOLD, 29)
    date_text = "SUNDAY 29 NOVEMBER 2026"
    date_w = draw.textlength(date_text, font=date_font)
    draw.text(((PAGE - date_w) / 2, 114), date_text, font=date_font,
              fill=PAPER)

    # Standfirst.
    stand_font = load_font(SERIF, 17)
    stand = ("Spain votes, Taiwan decides \u2014 the day's news, "
             "folded into a single sheet.")
    stand_w = draw.textlength(stand, font=stand_font)
    draw.text(((PAGE - stand_w) / 2, 162), stand, font=stand_font, fill=FAINT)

    draw_rule(draw, MARGIN, 192, CONTENT_W, weight=2)
    draw_rule(draw, MARGIN, 197, CONTENT_W, weight=1)

    # News grid geometry.
    left_x = MARGIN
    left_w = 660
    side_x = left_x + left_w + 16
    side_w = RIGHT - side_x
    top = 208

    lead_box = (left_x, top, left_w, 188)
    draw_lead(
        draw, lead_box,
        "Lead story \u00b7 Spain",
        "Spain goes to the polls in a general election",
        "Voters across Spain choose a new parliament today, in a vote "
        "that will settle who governs and how the country faces its "
        "next years.")

    row2_y = top + 200
    row2_h = 156
    half_w = (left_w - 12) // 2
    draw_story(
        draw, (left_x, row2_y, half_w, row2_h),
        "Taiwan",
        "Taiwan votes in local elections",
        "Voters pick mayors and councillors across the island, a "
        "mid-term test before the next national race.",
        accent=BLUE)
    draw_story(
        draw, (left_x + half_w + 12, row2_y, half_w, row2_h),
        "Ukraine",
        "Ukraine says it sank the Merkury",
        "Kyiv claims its forces sank the ship Merkury off Benghazi, "
        "in the latest strike on shipping tied to the war.",
        accent=BLUE)

    row3_y = row2_y + row2_h + 12
    row3_h = 156
    draw_story(
        draw, (left_x, row3_y, half_w, row3_h),
        "Iran \u00b7 United States",
        "Iran\u2013US tensions over Hormuz",
        "Tehran and Washington trade warnings over Starlink access "
        "and passage through the Strait of Hormuz.",
        accent=RED)
    draw_story(
        draw, (left_x + half_w + 12, row3_y, half_w, row3_h),
        "United Kingdom",
        "Cyberattack hits the DWP",
        "The Department for Work and Pensions deals with a "
        "cyberattack, working to protect its services.",
        accent=RED)

    row4_y = row3_y + row3_h + 12
    row4_h = 156
    draw_story(
        draw, (left_x, row4_y, half_w, row4_h),
        "Myanmar",
        "Airstrikes reported in Myanmar",
        "Fresh airstrikes are reported in Myanmar, adding to the "
        "strain on civilians caught in the conflict.",
        accent=BLUE)
    draw_story(
        draw, (left_x + half_w + 12, row4_y, half_w, row4_h),
        "Earthquakes",
        "Kamchatka and California shaken",
        "Earthquakes strike Kamchatka and California on the same "
        "day, sending residents outdoors as officials check damage.",
        accent=BLUE)

    # Side strip: three short items.
    side_bottom = row4_y + row4_h
    draw.rectangle([side_x, top, side_x + side_w - 1, side_bottom - 1],
                   outline=INK, width=2)
    draw.rectangle([side_x, top, side_x + side_w - 1, top + 5], fill=BLUE)
    strip_font = load_font(SANS_BOLD, 16)
    draw.text((side_x + 14, top + 18), "IN BRIEF", font=strip_font, fill=BLUE)
    draw_rule(draw, side_x + 14, top + 46, side_w - 28, weight=1)
    cursor = top + 58
    cursor = draw_brief(
        draw, side_x + 14, cursor, side_w - 28,
        "01 \u00b7 GAZA",
        "MSF in Gaza",
        "Doctors Without Borders keeps working in Gaza, where "
        "clinics face shortages and staff treat the wounded.")
    draw_rule(draw, side_x + 14, cursor, side_w - 28, weight=1)
    cursor += 22
    cursor = draw_brief(
        draw, side_x + 14, cursor, side_w - 28,
        "02 \u00b7 TECHNOLOGY",
        "OpenAI sues Apple",
        "OpenAI takes Apple to court, opening a new front in the "
        "fight over AI, app stores and who controls the phone.")
    draw_rule(draw, side_x + 14, cursor, side_w - 28, weight=1)
    cursor += 22
    draw_brief(
        draw, side_x + 14, cursor, side_w - 28,
        "03 \u00b7 NEW YORK",
        "Macy's 100th Thanksgiving Parade",
        "Macy's marks a century of its Thanksgiving Parade, with "
        "balloons, bands and crowds lining the New York route.")

    # Footer.
    foot_y = side_bottom + 14
    draw_rule(draw, MARGIN, foot_y, CONTENT_W, weight=2)
    draw_rule(draw, MARGIN, foot_y + 5, CONTENT_W, weight=1)
    foot_font = load_font(SERIF, 16)
    foot_small = load_font(SANS, 14)
    foot1 = "The World in One Page \u2014 29 November 2026"
    foot_w = draw.textlength(foot1, font=foot_font)
    draw.text(((PAGE - foot_w) / 2, foot_y + 16), foot1, font=foot_font,
              fill=INK)
    foot2 = ("One page \u00b7 seven stories \u00b7 three briefs \u00b7 "
             "drawn in a single deterministic pass with Pillow.")
    foot2_w = draw.textlength(foot2, font=foot_small)
    draw.text(((PAGE - foot2_w) / 2, foot_y + 42), foot2, font=foot_small,
              fill=FAINT)
    foot3 = "No live data was fetched while drawing this page."
    foot3_w = draw.textlength(foot3, font=foot_small)
    draw.text(((PAGE - foot3_w) / 2, foot_y + 64), foot3, font=foot_small,
              fill=FAINT)

    return img


def main():
    parser = argparse.ArgumentParser(
        description="Render the 29 November 2026 front page.")
    parser.add_argument("--output", default=None,
                        help="where to write the PNG")
    args = parser.parse_args()

    if args.output:
        out_path = Path(args.output)
    else:
        output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
        if output_dir:
            out_path = Path(output_dir) / "entry.png"
        else:
            repo_root = Path(__file__).resolve().parent.parent
            out_path = repo_root / "assets" / "entry.png"

    out_path.parent.mkdir(parents=True, exist_ok=True)
    image = build_page()
    image.save(out_path, format="PNG")
    size = os.path.getsize(out_path)
    print(f"Wrote {out_path} ({image.size[0]}x{image.size[1]}, "
          f"{size} bytes)")


if __name__ == "__main__":
    main()
