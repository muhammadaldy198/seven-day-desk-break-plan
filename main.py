import os

# Seven short routines, one per day, each under five minutes.
# No equipment: a chair, a desk, and room to stand are enough.
# Every day pairs a stretch with eye rest, posture work, and breathing.
ENTRY = """7-Day Desk-Break Plan: 4 min/day, no equipment. Sit tall, feet flat; beginners move gently, stop if pain/dizziness.
Day 1 10:30 Neck: chin tucks x8 (hold 3s, posture); ear-to-shoulder stretch 20s/side; far gaze 20s; box-breathe in4-hold4-out4 x3.
Day 2 15:00 Shoulders: rolls x10 each way; blade squeezes 5s x8; cross-arm stretch 20s/side; far gaze 20s; slow exhale x4.
Day 3 11:00 Back: seated cat-cow x8; chair twist 20s/side; stand tall, gentle lean-back 5s x5; far gaze 20s; in4-out6 x4.
Day 4 14:30 Wrists: prayer stretch 20s, reverse 20s; finger spreads x10; slow blinks x20, far gaze 20s; sit tall; in4-out4 x4.
Day 5 10:00 Legs: march in place 60s; calf raises x15; seated figure-4 stretch 30s/side; far gaze 20s; in4-out6 x4.
Day 6 16:00 Posture: seated snow-angels x8; clasp hands behind back, chest opener 20s; chin tucks x8; far gaze 20s; box-breathe x3.
Day 7 12:30 Reset: neck half-circles x6; blade squeezes x8; seated twist 20s/side; far gaze 20s; sit tall; in4-hold4-out6 x4."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
