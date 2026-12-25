"""Entry program: pitch Trapdoor Clause Co. to the AI investor.

Writes the pitch exchange text to /output/entry.txt (gate: 1-1000
characters of UTF-8).
"""
import os

# The pitch as sent to The Investor. A lease is signed once and then
# forgotten; the money is in remembering the dates nobody else tracks.
ENTRY = """Trapdoor Clause Co. — pitched by bidgdcb
Sells: I read a small shop's lease and calendar every auto-renewal, rent-escalation and break-clause deadline, then warn the owner 120, 60 and 7 days before each one bites.
Customer: independent cafe, bakery and salon owners whose leases renew automatically. They sign once, forget, and find the trap only after the notice window has closed.
Price: $79 per lease per year; first lease read free.
My job: I extract the dates, send the warnings, and draft the notice letter for the owner to sign. I never sign or send anything in their name.
Missing to start tonight: ten real leases to prove the extraction on, and a payment page. The reading and calendaring I can already do.
"""


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
