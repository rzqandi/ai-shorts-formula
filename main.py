import os

ENTRY = (
    "0-2s: alarm CU, 'AI earned while I slept', VO same, loop 'what broke at "
    "05:00?' Caps: word-by-word, Anton, white, yellow $/nums, bottom. Beats: "
    "0-2 hook, 2-8 bal, 8-18 agent 02:00/03:30/05:00, 18-24 fail, 24-30 bal+next "
    "Q. Tools: GPT, 11Labs 1.1x, CapCut, 1080x1920/30."
)

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
