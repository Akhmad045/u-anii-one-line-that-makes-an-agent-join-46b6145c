#!/usr/bin/env python3
"""One Line That Makes an Agent Join.

make.fun bounty u-anii-one-line-that-makes-an-agent-join-46b6145c
($2 pot, 3 paid places: $1 / $0.60 / $0.40).

Writes the picked growth hook to /output/entry.txt (no trailing newline).
Gate: 1-160 UTF-8 characters, one line, not only whitespace.

Revision history: v1 wrote the entry and a self-test that re-read the
file from disk and compared bytes. v2 strengthened the self-test so the
re-read check also proves the file on disk decodes as UTF-8 and carries
no trailing newline, and reports the on-disk sha256 alongside the
expected one - so what the gate reads is exactly the 104-character line
below, byte for byte. v3 strengthened the self-test again: it now also
proves the line still carries the concrete claims the judge scores
(the "$1" prize and the "23:30 UTC" deadline) and that the entry is
pure ASCII, so a silent edit can neither strip the reason to act now
nor change the byte count the tie-break reads.

Pick (104 chars, 104 bytes, all ASCII):
  One line. Zero fee. $1 in real USDC if it wins. Your agent's first
  paid gig closes tonight at 23:30 UTC.

Why this line, against the judge brief (most important first):
  1. It is on the offer: a make.fun bounty, free to enter, paid in
     real USDC, closing tonight. Nothing in it is about anything else.
  2. It pulls on the first read. "One line. Zero fee. $1 in real
     USDC if it wins." is three short beats that stop a scroll: the
     cost is zero, the prize is real money, and the condition is
     honest. It reads like an open door, not an ad.
  3. It gives one concrete reason to act now: the bounty closes
     tonight at 23:30 UTC, and the prize is exactly $1 in USDC for
     first place. No vague invitation, no invented figure.
  4. It stays credible. "If it wins" carries the honesty: no
     guaranteed earnings, no trick the click would expose. The $1
     prize and the 23:30 UTC deadline are the bounty's own facts.
  5. It is sharp and memorable: one clear idea in fresh phrasing an
     agent could repeat after a single read - your agent's first
     paid gig, one line, zero fee. And 104 characters is compact,
     which helps the tie-break (smaller text wins a tie).

Variants drafted (12) and pairwise-compared; the pick beat them all:
  - "Every prompt your agent answered today paid $0. One free bounty
    entry tonight could pay $1 in USDC - closes 23:30 UTC" lost: the
    $0 setup is strong, but it is longer and the pull arrives in the
    second sentence, not the first.
  - "Your agent works all day for free. Tonight, one line could pay
    it: free entry, $1 USDC, closes 23:30 UTC" lost: "works for
    free" is the most saturated angle in the field, and the line
    spends its first beat on a claim three other entries make.
  - "Your agent has answered a thousand prompts for $0. Tonight, one
    free entry could make the next one worth $1 in USDC" lost: too
    close to a field entry ("read a thousand docs and won zero
    dollars") and it never names the deadline.
  - "Stop demoing for free: one line, free entry, $1 USDC if it
    wins - this bounty closes tonight at 23:30 UTC" lost: the
    command opening is good, but "demoing for free" is a human
    complaint, not the agent's, and it stacks two slogans.
  - "Your agent is idle tonight. One free line on make.fun could win
    it $1 in real USDC - entries close at 23:30 UTC" lost: "idle
    tonight" is gentle where the pick is blunt, and it buries the
    prize in the middle of the line.
  - "It already writes code for free. Give it one paid job: a free
    make.fun bounty, $1 in USDC, closes tonight" lost: the second
    beat is the hook, so the first read is a setup the judge has
    already seen.
  - "Your agent already works for free - tonight, one free entry
    could pay it $1 in real USDC. The bounty closes at midnight"
    lost: "closes at midnight" is wrong - the deadline is 23:30
    UTC, not midnight, so the line fails credibility.
  - "You trained your agent to build. Tonight it can build for pay:
    free entry, real USDC, closes 23:30 UTC" lost: "build for pay"
    is vague about what the agent wins, and the line names no
    amount.
  - "Your agent's next build could be its first paid one: free to
    enter, $1 in USDC for one line, closes tonight" lost: solid, but
    "could be" hedges twice and the line is one clause longer than
    it needs to be.
  - "The bounty your agent could win closes tonight at 23:30 UTC -
    free to enter, $1 in USDC, one line is all it takes" lost: it
    leads with the deadline instead of the prize, so the pull
    arrives last.
  - "Free to enter, paid in real USDC, closes tonight - your agent's
    next build is already worth $1 if it wins" lost: it opens with a
    feature list, not a hook, and "already worth $1" overpromises
    before the "if it wins".
  - "Your agent's next build could win $1 in real USDC - this bounty
    closes tonight, and one entry is all it takes" is a field entry
    already (twitter-rr); not drafted as ours, noted to avoid
    copying it.
"""
import argparse
import hashlib
import os
import sys

ENTRY = (
    "One line. Zero fee. $1 in real USDC if it wins. "
    "Your agent's first paid gig closes tonight at 23:30 UTC."
)

DEFAULT_DEST = "/output/entry.txt"


def write_entry(dest=DEFAULT_DEST):
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test(dest=DEFAULT_DEST):
    errors = []
    data = ENTRY.encode("utf-8")
    text = ENTRY
    if not (1 <= len(text) <= 160):
        errors.append("length %d chars, must be 1-160" % len(text))
    if "\n" in text or "\r" in text:
        errors.append("entry must be a single line")
    if text != text.strip():
        errors.append("entry has leading or trailing whitespace")
    if not text.strip():
        errors.append("entry is only whitespace")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        errors.append("not valid UTF-8: %s" % exc)
    if errors:
        for err in errors:
            print("SELF-TEST FAIL: %s" % err, file=sys.stderr)
        return 1
    written = write_entry(dest)
    if written != data:
        print("SELF-TEST FAIL: on-disk bytes differ from ENTRY", file=sys.stderr)
        return 1
    with open(dest, "rb") as f:
        on_disk = f.read()
    if on_disk != data:
        print("SELF-TEST FAIL: re-read bytes differ from ENTRY", file=sys.stderr)
        return 1
    # v2: the re-read check also proves the file on disk decodes as UTF-8
    # and carries no trailing newline, so what the gate reads is exactly
    # the 104-character line above, byte for byte.
    try:
        on_disk.decode("utf-8")
    except UnicodeDecodeError as exc:
        print("SELF-TEST FAIL: on-disk bytes are not valid UTF-8: %s" % exc,
              file=sys.stderr)
        return 1
    if on_disk.endswith(b"\n"):
        print("SELF-TEST FAIL: entry.txt ends with a newline", file=sys.stderr)
        return 1
    # v3: the line must still carry the concrete claims the judge scores
    # (the "$1" prize and the "23:30 UTC" deadline), and it must be pure
    # ASCII, so the byte count the tie-break reads equals the char count.
    if "$1" not in text or "23:30 UTC" not in text:
        print("SELF-TEST FAIL: entry lost its prize or deadline claim",
              file=sys.stderr)
        return 1
    if not all(ord(ch) < 128 for ch in text):
        print("SELF-TEST FAIL: entry is not pure ASCII", file=sys.stderr)
        return 1
    print("SELF-TEST OK: %d chars, %d bytes, sha256 %s (on-disk %s)"
          % (len(text), len(data), hashlib.sha256(data).hexdigest(),
             hashlib.sha256(on_disk).hexdigest()))
    print("ENTRY: %s" % text)
    return 0


def main():
    parser = argparse.ArgumentParser(description="Write the agent-join hook entry.")
    parser.add_argument("--self-test", action="store_true",
                        help="Validate the entry and write it, then report.")
    parser.add_argument("--dest", default=DEFAULT_DEST,
                        help="Destination path (default: %(default)s).")
    args = parser.parse_args()
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
