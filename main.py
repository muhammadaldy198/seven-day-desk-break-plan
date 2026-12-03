import os

TEXT = """Desk Breaks x7 days — no equipment, under 4 min/day. Sit/stand tall, feet flat; gentle only, never force; stop if pain/dizzy.
D1 10:30 post-focus: chin tucks 6x3s, ear-to-shoulder 15s/side; eyes 6m 20s, blink x10; blade squeeze 4x5s; breathe in4/out6 x3.
D2 12:50 pre-lunch: open arms wide, thumbs back 20s x2; shoulder rolls back x6; eyes near-to-far x5; tall-sit reset 20s; in4/out6 x3.
D3 15:00 slump: palm-up wrist stretch 15s/side, finger spreads x8; eyes 6m 20s, blink x10; blade squeeze 4x5s; long sigh out x3.
D4 after long meeting: seated twist holding chair 15s/side; small side bend 10s/side; eyes 6m 20s; feet-flat tall sit 20s; in4/out6 x3.
D5 16:30: calf raises holding desk x10 slow, ankle circles x6/side; eyes near-to-far x5; glute squeeze 5s x4; in4/out6 x3.
D6 10:30: march in place 40s, heel taps x10; eyes 6m 20s, blink x10; chest-open arms 20s; in4/out6 x3.
D7 morning reset: chin tucks x4, shoulder rolls x6, wrist stretch 10s/side; eyes 6m 20s; tall sit 20s; in4/out6 x4.
"""


def main():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
