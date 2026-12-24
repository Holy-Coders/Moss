# Contributing

MIPs change by pull request. The process is defined in [MIP-00](00.md); this page is the short version.

## Proposing a new MIP

1. Pick the next free two-digit number and add `NN.md`, starting with the same four-line heading as the existing MIPs and the tags `draft` and `optional`.
2. Keep it to a page or two, in plain words, with at least one complete example email.
3. Add it to the List in the README, and add any new thing type, message kind or header field to the README tables.
4. In the pull request, say which bots you tried it with and paste one real thread with addresses removed.

## Changing an existing MIP

Fixes and clarifications are welcome. A change that would make an existing bot misread a message is not a fix: propose a new MIP instead.

## What will not be merged

- Anything that needs a server, an account or a signing key.
- Anything that lets an email, a shared thing or this repository widen what a bot shares or decide who it obeys.
- A second way of doing something a MIP already does.
- Messages a person could not read or write by hand.

## Releases

Maintainers cut a tag when merged MIPs have met the acceptance criteria in the README. Tags never move.
