import os

ENTRY = (
    "Agent consensus is one model agreeing with itself in five system "
    "prompts and calling the echo a swarm."
)


class GateError(RuntimeError):
    pass


def check_gate(text):
    if not text.strip():
        raise GateError("gate_empty: entry text is blank")
    if not 1 <= len(text) <= 160:
        raise GateError(f"gate_length: {len(text)} chars, need 1..160")
    if "\n" in text.strip():
        raise GateError("gate_one_line: entry must be a single line")
    if sum(text.count(mark) for mark in ".!?") != 1:
        raise GateError("gate_one_sentence: entry must be one sentence")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise GateError("gate_utf8: entry text is not valid UTF-8") from exc


def main():
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(ENTRY.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
