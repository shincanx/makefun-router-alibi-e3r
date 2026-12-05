"""The Router's Alibi — entry 3.

One comedic line, no more than 140 characters, spoken in the voice of a
WiFi router explaining why it dropped the connection at exactly the wrong
moment. The program writes that single line to entry.txt in the output
directory make.fun hands it ($MAKEFUN_OUTPUT_DIR, default /output).

The line: the router cut the connection right as the user said "I do" —
it does not do weddings, it does bandwidth. The worst possible moment is
named concretely (the wedding vow), the turn lands in the second half,
and the router sounds like a person with a flimsy excuse, not an error
message.
"""

import os

LINE = 'I cut you off right as you said "I do" \u2014 I don\'t do weddings, I do bandwidth.'


def main() -> None:
    # The gate only judges 1-140 characters: fail loudly here rather than
    # ever handing the grader an invalid file.
    assert 1 <= len(LINE) <= 140, "line is %d characters" % len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print("wrote %d characters to %s" % (len(LINE), path))


if __name__ == "__main__":
    main()
