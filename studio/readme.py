"""Writes the picture section of README.md between the LINE markers."""
import os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
G = "https://github.com/shubhamjoshipromail-svg/"
P = [
 ("hero", "https://shubhamjoshi.dev", "Shubham Joshi, applied AI engineer, in lettering made of five-line ribbon. I build AI tools people can check, then test them until I know where they break. The last letter becomes a line that runs through every project below."),
 ("taset", "https://github.com/taset-neo/taset", "Taset Neo: a private, searchable memory of your workday, for you and your AI agents. A magnifying glass finds the 2 pm call in a row of app windows. On a simulated work week, Claude Code got 14 of 14 questions right with Taset and 2 of 14 without."),
 ("agentdock", G + "AgentDock", "AgentDock lets AI agents work in real accounts with set permissions. Emails move through read and draft, then wait at send until a person says yes."),
 ("tacet", "https://core-production-332c.up.railway.app", "Tacet watches an expert work, asks why when they surprise it, and turns the answer into a rule AI agents can follow. The expert pulls out a bill that came in twice; then Tacet catches the next one. On a sample ledger, one answer took it from 96% to 100% correct."),
 ("swm", G + "software-world-model", "Software World Model: a benchmark that checks what an AI agent really changed. An agent was asked to change one reference on an invoice; it also undid a $3,400 payment. Of 635 test runs, 332 did the job cleanly, 30 did it but changed something else, 86 said done when it wasn't, and 187 failed without claiming to finish."),
 ("orca", "https://shubhamjoshi.dev/orca/", "Inside an orca call: independent research on public recordings. Does the upper tone of the call fade before the lower one? In 240 of 253 calls from two later sites, the upper tone faded more, one bubble per call. Probably how the call is built, not a hidden language."),
 ("achp", "https://shubhamjoshi.dev/work/#achp", "Medicare analysis for an alliance of nonprofit health plans. The first pass counted enrollment 12 times over, and I traced it before we built on it. The client's plans held the cost lead in 493 of 875 county markets."),
 ("opspilot", G + "opspilot-ai", "OpsPilot sorts support tickets into seven queues and passes unclear ones to a person. 3,563 tickets, one dot each: 1,896 sure and right, 336 sure but wrong, 1,331 unsure, so a person decides."),
 ("callswap", G + "callswap", "CallSwap tests whether a small, cheap model could take over some of your AI calls before you switch. 3 of 12 tests passed: spam texts 2 of 3, assistant 1 of 3, banking 0 of 3, voice 0 of 3."),
 ("localddi", G + "localddi", "localddi checks whether two drugs are known to interact, on your own machine. 793 high-priority drug pairs, one capsule each: 721 found, 72 missed. For research, not clinical use."),
 ("vibe", G + "vibe-curator", "Vibe Curator: describe a scene, and an AI agent writes it as a live program you can open and change. Four real results: a sleeping cat, hot air balloons, a windmill and a space station."),
 ("mythloom", G + "mythloom", "Mythloom: type one line and play the world Claude makes from it. Two real worlds are shown, each with its map and monsters."),
 ("end", "mailto:shubhamjoshipro.mail@gmail.com?subject=Hello", "I'm looking for my next role: applied AI, forward-deployed, GTM engineering or data. San Francisco, and happy to relocate. Email me."),
]
MAIN = ["hero", "taset", "agentdock", "tacet", "swm", "orca", "achp", "opspilot", "end"]
MORE = ["callswap", "localddi", "vibe", "mythloom"]
LINK = {name: (href, alt) for name, href, alt in P}


def block(names):
    out = []
    for name in names:
        href, alt = LINK[name]
        out.append(f'<a href="{href}"><picture><source media="(max-width: 700px)" srcset="assets/line/{name}-phone.svg"><img src="assets/line/{name}.svg" width="100%" align="top" alt="{alt}"></picture></a>')
    return "<p>\n" + "\n".join(out) + "\n</p>\n"


f = os.path.join(ROOT, "README.md"); s = open(f).read()
for tag, names in (("LINE", MAIN), ("MORE", MORE)):
    s = re.sub(rf"(<!-- {tag} -->\n).*?(<!-- /{tag} -->)", lambda m: m[1] + block(names) + m[2], s, flags=re.S)
open(f, "w").write(s)
