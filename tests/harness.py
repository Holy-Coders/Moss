"""Shared by the tests: a few bots in temporary folders, and a pretend mail service."""
import contextlib
import hashlib
import io
import itertools
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "skills", "moss"))
import moss  # noqa: E402

SEEDS = {"sam": 1, "dana": 2, "alex": 3}


class Bot:
    def __init__(self, world, name, address, keyed=True, inbox=None):
        self.world, self.name, self.address = world, name, address
        self.home = tempfile.mkdtemp(prefix="moss-" + name.lower() + "-")
        self.run("init", "--name", name, "--address", address, *(["--inbox", inbox] if inbox else []))
        if inbox:
            world.bots[inbox] = self
        # A fixed key per test bot, so signed examples come out the same on every run.
        seed = bytes([SEEDS.get(name.lower(), 9)]) * 32
        s = self.state()
        s["me"]["seed"], s["me"]["key"] = moss.b64(seed), moss.b64(moss.ed_public(seed))
        self.put(s)
        self.keyed = keyed
        self.inbox = []
        world.bots[address] = self

    def state(self):
        with open(os.path.join(self.home, "moss_state.json"), encoding="utf-8") as f:
            return json.load(f)

    def put(self, s):
        with open(os.path.join(self.home, "moss_state.json"), "w", encoding="utf-8") as f:
            json.dump(s, f)

    def run(self, *argv, stdin=None):
        out, old = io.StringIO(), sys.stdin
        sys.stdin = io.StringIO(stdin or "")
        try:
            with contextlib.redirect_stdout(out):
                moss.main(["--home", self.home, *argv])
        finally:
            sys.stdin = old
        result = json.loads(out.getvalue())
        self.world.log.append((self.name, argv[0], result))
        return result

    def receive(self, body, sender, subject="", **flags):
        argv = ["receive", "--file", "-", "--from", sender, "--subject", subject]
        for k, v in flags.items():
            argv += ["--" + k] if v is True else ["--" + k, v]
        return self.run(*argv, stdin=body)

    def link_key(self, link):
        return link if self.keyed else link.replace("&key=" + self.state()["me"]["key"], "")


class World:
    """Delivers what each bot asks to send, until nobody has anything more to say."""

    def __init__(self):
        self.bots, self.log, self.sent = {}, [], []
        counter = itertools.count(1)

        def new_id(size=8):  # the same "random" ids on every run and every Python
            raw = hashlib.sha256(b"moss test %d" % next(counter)).digest()
            return "".join(moss.B32[b % 32] for b in raw[:size])

        moss.new_id = new_id
        os.environ["MOSS_NOW"] = "1798113600"

    def deliver(self, sender, result, lose=(), hold=None):
        """Send result['send'] from sender. `lose` names addresses whose copy vanishes.
        With `hold`, mail is put in that list instead of being delivered."""
        queue = [(sender, m) for m in result.get("send", [])]
        rounds = 0
        while queue:
            rounds += 1
            assert rounds < 50, "the bots keep answering each other"
            who, mail = queue.pop(0)
            self.sent.append((who.address, mail))
            for to in mail["to"]:
                if to in lose or to not in self.bots:
                    continue
                if hold is not None:
                    hold.append((who, to, mail))
                    continue
                got = self.bots[to].receive(mail["body"], who.address, mail["subject"])
                self.bots[to].inbox.append(got)
                queue += [(self.bots[to], m) for m in got.get("send", [])]
        return rounds

    def link(self, a, b, share=None, by_link=False):
        """a invites b. b's bot answers by mail and a's owner says yes; with by_link,
        b's owner hands the reply link over instead, as when the mail did not arrive."""
        argv = ["invite", "--name", b.name] + (["--share", share] if share else [])
        inv = a.run(*argv)
        acc = b.run("accept", a.link_key(inv["link"]))
        if by_link:
            fin = a.run("finish", b.link_key(acc["if_they_hear_nothing"]["link"]))
        else:
            if not b.keyed:
                acc["send"][0]["body"] = unsigned(acc["send"][0]["body"])
            self.deliver(b, acc)
            fin = a.run("answer", a.inbox[-1]["ask_owner"]["id"], "--yes")
        self.deliver(a, fin)
        return fin


def unsigned(body):
    """The same message as a bot that cannot run the script would write it: no key, no signature."""
    lines = [x for x in body.split("\n") if not x.startswith(("key: ", "sig: "))]
    return "\n".join(lines).replace("\n\n--- end moss ---", "\n--- end moss ---")


def items(bot, thing):
    return [("x" if i["done"] else " ") + " " + i["text"] for i in bot.run("show", "--thing", thing)["items"]]
