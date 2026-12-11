"""Write the Letter a Friend Needs After Their First Crypto Mistake - Variant C (fake support at 2 a.m.): one-line entry for make.fun.

The program writes exactly one line - a letter telling a scammed friend the thief is to blame, with concrete recovery steps - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 682 UTF-8 characters, inside the 1-700 gate.
"""
import os

LINE = 'Dear friend, first: the person who drained your wallet is the thief here, not you for believing a fake support account at 2 a.m. Shame is exactly what scammers count on, because ashamed people hide, rush, and click again. So we do the opposite. We move what is left to a fresh wallet, revoke the approvals, change the passwords that matter, and report the account together. Then you rest. You did not lose your intelligence in that transaction; you lost money to someone who practises deception for a living. I would rather help you rebuild slowly than watch you punish yourself quickly. Call me before the next signature. That is not weakness. That is the new security system. — Me'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
