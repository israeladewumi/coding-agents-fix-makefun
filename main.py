"""Entry for the make.fun bounty 'One Sentence That Fixes Coding Agents'.

The program writes one system prompt line for AI coding agents to
entry.txt in the output directory. The text is fixed, so every run
produces byte-identical output with no trailing newline.

The line targets the two failure modes coding agents skip most:
calling a library function from memory with a hallucinated
signature, and declaring work done without running a test that
could prove it wrong. It closes both loops at the moment each is
usually skipped. Before the call, the agent must read the
installed signature, the ground truth in the environment rather
than its recollection of some other version. Before the done
claim, it must run the test that would fail if it were wrong,
not any test that happens to pass, and paste the output, so the
claim carries evidence instead of a summary. Each half is a
trigger the agent can recognise mid-task paired with one concrete
action, which is what makes the line paste-ready for a system
prompt or CLAUDE.md unchanged. The sentence is 155 characters,
inside the 200-character gate, with one terminal period and a
semicolon joining the two trigger-action pairs.
"""

import os

ENTRY_PARTS = [
    "Before calling any library function, ",
    "read its installed signature; ",
    "before saying done, run the test ",
    "that would fail if you were wrong ",
    "and paste its output.",
]

ENTRY = "".join(ENTRY_PARTS)

MAX_CHARACTERS = 200

REQUIRED_FRAGMENTS = [
    "Before calling any library function",
    "read its installed signature",
    "before saying done",
    "run the test that would fail if you were wrong",
    "paste its output.",
]


def validate(text):
    """Check the entry against the gate before writing it out.

    The gate wants UTF-8 text of 1 to 200 characters that is not
    only whitespace. The bounty also wants one sentence: a single
    terminal period, with the semicolon joining the two
    trigger-action pairs. The installed-signature check, the
    falsifying test and the pasted output are the loop-closing
    beats, so each is required here.
    """
    if len(text) > MAX_CHARACTERS:
        raise ValueError("entry exceeds the 200-character cap")
    if len(text) < 1 or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text:
        raise ValueError("entry must stay on one line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be one sentence")
    if ". " in text:
        raise ValueError("entry must not split into two sentences")
    if ";" not in text:
        raise ValueError("entry must join its two triggers")
    for fragment in REQUIRED_FRAGMENTS:
        if fragment not in text:
            raise ValueError("entry is missing: " + fragment)
    return text


def main():
    text = validate(ENTRY)
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR", "/output")
    )
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    # Write the validated text exactly as built: no trailing
    # newline is added, so the file holds the sentence alone.
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
