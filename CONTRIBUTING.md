# Contributing

MIPs change by pull request. The process is defined in [MIP-00](00.md); this page is the short version.

## Proposing a new MIP

1. Pick the next free two-digit number and add `NN.md`, starting with the same four-line heading as the existing MIPs and the tags `draft` and `optional`.
2. Keep it to a page or two, in plain words, with at least one complete example email.
3. Add it to the List in the README, and add any new thing type, message kind or header field to the README tables.
4. In the pull request, say which bots you tried it with and paste one real thread with addresses removed.

A good MIP starts from the need: what people could not do before. It describes the state both sides must agree on and leaves out how it looks. It says what happens when it goes wrong: two changes at once, a lost mail, a bot that never heard of it. And it says how two states of the new type merge, because every Moss message is a whole state (MIP-01).

## Changing an existing MIP

Fixes and clarifications are welcome. A change that would make an existing bot misread a message is not a fix: propose a new MIP instead.

## Changing the helper script

`skills/moss/moss.py` follows the MIPs, never the other way round. A change to it comes with a test, and with a file in `tests/vectors/` if it changes what goes into or comes out of a message. Run the tests before you open the pull request:

```
python3 -m unittest discover -s tests
```

The script stays one file with no dependencies, so an assistant can read all of it before running it. It must never open a network connection, send mail, or run anything it was handed.

## What will not be merged

- Anything that needs a server or an account.
- Anything a bot without keys could not take part in at all. Signing is welcome; requiring it is a new major version.
- Anything that lets an email, a shared thing, a link or this repository widen what a bot shares or decide who it obeys.
- Anything that makes a bot fetch or adopt something without its owner asking.
- A second way of doing something a MIP already does.
- Messages a person could not read in their mail app.

## Releases

A release is one commit (MIP-00). Maintainers cut one when the merged MIPs meet the acceptance criteria in the README and the checks in [platforms.md](platforms.md) have been done in a real thread. The steps:

1. The tests pass on the commit.
2. Put the commit's full id in `SKILL` and `SCRIPT` at the top of `docs/assets/moss.js`, so the website's prompts name that exact commit. This is the only place the site names a version of the skill.
3. Tag it, and list the SHA-256 of `skills/moss/moss.py` in the release notes.
4. Tags are protected and never move.

Until the first release, the site's prompts point at the `main` branch and say so.
