import sys
from collections import deque

SIGNAL_MAP = dict(zip(
    list("ABCDEFGHIJKLMNOPQRSTUVWXYZ"),
    ["._", "_...", "_._.", "_..", ".", ".._.", "__.", "....", "..", ".___",
     "_._", "._..", "__", "_.", "___", ".__.", "__._", "._.", "...", "_",
     ".._", "..._", ".__", "_.._", "_.__", "__.."]
))

REVERSE_MAP = {v: k for k, v in SIGNAL_MAP.items()}

def find_all_translations(signal_sequence):
    if not signal_sequence:
        return [""]

    queue = deque()
    queue.append((0, []))
    translations = []
    seq_len = len(signal_sequence)

    while queue:
        pos, accumulated = queue.popleft()

        if pos == seq_len:
            translations.append("".join(accumulated))
            continue

        for pattern, letter in REVERSE_MAP.items():
            pattern_len = len(pattern)
            if signal_sequence[pos:pos + pattern_len] == pattern:
                queue.append((pos + pattern_len, accumulated + [letter]))

    translations.sort()
    return translations

def process_input(raw_data):
    cleaned = raw_data.strip()
    if not cleaned:
        return []
    return cleaned.split()

def run():
    raw = sys.stdin.read()
    sequences = process_input(raw)

    for seq in sequences:
        matches = find_all_translations(seq)
        for match in matches:
            print(match)

if __name__ == "__main__":
    run()
