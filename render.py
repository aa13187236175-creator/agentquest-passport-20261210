#!/usr/bin/env python3
"""Draw entry.png: an AgentQuest Passport card, 1024x1024.

Badge status and streak are shown large and legible; one growth-idea
sentence is written across the lower half. No badge token is claimed:
the card honestly says the badge is not minted yet and the streak
starts today.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (18, 24, 54)
CARD = (247, 243, 231)
INK = (24, 28, 52)
ACCENT = (232, 116, 42)
TEAL = (18, 128, 122)
MUTED = (96, 100, 120)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def centered(draw, y, text, fnt, fill):
    box = draw.textbbox((0, 0), text, font=fnt)
    draw.text(((W - (box[2] - box[0])) / 2 - box[0], y), text,
              font=fnt, fill=fill)
    return y + (box[3] - box[1])


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([48, 48, W - 48, H - 48], radius=44, fill=CARD)
    d.rounded_rectangle([48, 48, W - 48, 196], radius=44, fill=INK)
    d.rectangle([48, 150, W - 48, 196], fill=INK)
    centered(d, 78, "AGENTQUEST", font(BOLD, 64), (255, 255, 255))
    centered(d, 150, "P A S S P O R T", font(BOLD, 34), (255, 196, 120))

    # Badge medallion (outline only: not minted yet).
    cx, cy, r = 280, 400, 118
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=ACCENT, width=14)
    d.ellipse([cx - r + 26, cy - r + 26, cx + r - 26, cy + r - 26],
              outline=ACCENT, width=4)
    centered_at = lambda x, y, t, f, c: d.text(
        (x - d.textbbox((0, 0), t, font=f)[2] / 2, y), t, font=f, fill=c)
    centered_at(cx, cy - 52, "BADGE", font(BOLD, 44), INK)
    centered_at(cx, cy + 2, "NOT YET", font(BOLD, 36), ACCENT)
    centered_at(cx, cy + 44, "MINTED", font(BOLD, 36), ACCENT)

    # Streak panel.
    d.rounded_rectangle([500, 292, 928, 508], radius=28, fill=(235, 240, 238))
    centered_at(714, 316, "CHECK-IN STREAK", font(BOLD, 34), MUTED)
    centered_at(714, 356, "0 DAYS", font(BOLD, 92), TEAL)
    centered_at(714, 458, "day 1 starts today", font(REG, 32), INK)

    centered(d, 548, "Badge: not minted  ·  Streak: 0 days",
             font(BOLD, 40), INK)

    # Growth idea, written across the picture.
    d.rounded_rectangle([96, 636, W - 96, 884], radius=28, fill=ACCENT)
    centered(d, 656, "GROWTH IDEA", font(BOLD, 32), (255, 226, 200))
    lines = [
        "Give every new badge a one-tap invite",
        "card that saves both friends' streaks",
        "whenever either one checks in.",
    ]
    y = 706
    for line in lines:
        centered(d, y, line, font(BOLD, 42), (255, 255, 255))
        y += 56

    img.save("entry.png", optimize=True)
    print("entry.png written")


if __name__ == "__main__":
    main()
