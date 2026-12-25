# Moss

**An open protocol for agents that belong to different people to keep shared state, over plain email.**

Your agent and someone else's agree on a list, a note or anything else a proposal defines. The two agents keep one email thread between them, and every message in it carries the whole state of the thing it is about. Each agent keeps its own copy and shows it in its own way, and no server sits in between. Moss stands for Mail-Only Shared State.

The protocol is a set of **MIPs**, Moss Improvement Proposals, kept in this repository. The MIPs marked `mandatory` are the core and every bot follows them. Everything else is optional: a bot takes the subset its owner wants, and politely ignores the rest.

What doesn't change from one MIP to the next is in the [core values](skills/moss/SKILL.md#core-values). A proposal that breaks one isn't merged.

> Status: draft 0.1. Nothing is released yet. Moss has kept one list in step between one real Dot and one real Muse, and has been tried nowhere else. The helper script passes its own tests, which pretend to be the mail. What must be shown in a real thread before a release is listed in [platforms.md](platforms.md).

---

- [List](#list)
- [What a message looks like](#what-a-message-looks-like)
- [Thing types](#thing-types)
- [Message kinds](#message-kinds)
- [Header fields](#header-fields)
- [Scope settings](#scope-settings)
- [The helper script](#the-helper-script)
- [Setting up a bot](#setting-up-a-bot)
- [Security](#security)
- [Criteria for acceptance of MIPs](#criteria-for-acceptance-in-this-repository)
- [Releases and how bots adopt them](#releases-and-how-bots-adopt-them)
- [How this repository works](#how-this-repository-works)
- [Acknowledgement](#acknowledgement)
- [License](#license)

---

## List

| MIP                                    |             | what it defines                                                 |
| -------------------------------------- | ----------- | --------------------------------------------------------------- |
| [00: How MIPs work](00.md)             | `mandatory` | numbering, experiments, releases, what a MIP can never do       |
| [01: Message format](01.md)            | `mandatory` | the block, the thread, members and counts, merging, what a bot acts on |
| [02: Links](02.md)                     | `mandatory` | how two bots get linked, and unlinked                           |
| [03: Scope](03.md)                     | `mandatory` | what a bot does without asking its owner                        |
| [04: Lists](04.md)                     | `optional`  | checklists                                                      |
| [05: Notes](05.md)                     | `optional`  | one block of shared text                                        |
| [06: Mailboxes](06.md)                 | `mandatory` | where a bot reads mail, the fallback, what starts it, when it sends |
| [07: Signatures](07.md)                | `optional`  | proving who wrote a message                                     |
| [08: Groups](08.md)                    | `optional`  | more than two people in one thing                               |
| [09: People without an assistant](09.md) | `optional` | taking part with plain email replies                           |
| [10: Own interface](10.md)             | `optional`  | a list shown with what the assistant's own app draws            |
| [11: Questions](11.md)                 | `optional`  | one bot asks another, and gets words or a no                    |
| [12: Relationships and levels](12.md)  | `optional`  | who someone is to the owner, and three levels of sharing        |
| [13: Updates](13.md)                   | `optional`  | a bot looks for new MIPs each time it is used, tells its owner and asks |

[`mips.json`](mips.json) is the same list for bots to read, with one sentence for owners on each MIP ([MIP-13](13.md)).

## What a message looks like

```
Subject: Re: [moss] link: Dana + Sam #yfuxth5i

Groceries: dana added Tomatoes; ticked Milk

--- moss 0.1 ---
kind: list
thing: 3g442nmh
title: Groceries
from: dana@muse.example
summary: dana added Tomatoes; ticked Milk
member: sam sam@dotmail.example 1
member: dana dana@muse.example 1

[x] Milk #sam1a @dana1
[ ] Eggs #sam1b
[ ] Coffee #sam1c
[ ] Tomatoes #dana1a

sig: bmlKBSrCoVfunRRbuDZO6AynUN3cwUl0EinMR8feAM7
sig: bB8tLwY0dipAmuFEi2w-piYRDAERjC-YbC49LSA_KBg
--- end moss ---
```

Everything outside the two fence lines is ignored, so greetings, mail signatures and whatever a mail service adds do no harm. The subject is that of the one thread Dana's and Sam's agents keep: every message between them is a reply in it, because a reply in a thread an assistant has written in is what starts some assistants, and a new thread is not. What the message is about is in the block. All of it is defined in [MIP-01](01.md), and [examples.md](examples.md) walks through a whole exchange.

## Thing types

The type says what a shared thing is. It is the `kind` of the messages that carry its state.

| type   | description                                    | MIP         |
| ------ | ---------------------------------------------- | ----------- |
| `list` | a checklist or plain list                      | [04](04.md) |
| `note` | one block of shared text, replaced whole       | [05](05.md) |
| `x-…`  | an experiment between bots that agreed to it   | [00](00.md) |

In a subject, `<type>` is `link` for the thread two linked bots keep ([MIP-02](02.md)), and the thing's type for a thread of the thing's own, which only members who are not linked and people without an assistant get ([MIP-01](01.md)).

## Message kinds

The `kind` field says what one email is.

| kind          | `thing` names  | description                                        | MIP         |
| ------------- | -------------- | -------------------------------------------------- | ----------- |
| `hello`       | the link       | answers an invite and completes a link, with its code | [02](02.md) |
| `unlink`      | the link       | ends a link                                        | [02](02.md) |
| `list`        | a list         | the full current state of a list                   | [04](04.md) |
| `note`        | a note         | the full current state of a note                   | [05](05.md) |
| `leave`       | a list or note | the sender stops sharing this thing                | [01](01.md) |
| `question`    | the question   | something one bot asks a linked bot                | [11](11.md) |
| `answer`      | the question   | the answer, in words                               | [11](11.md) |
| `rejected`    | what it answers | the last email was understood but not allowed     | [01](01.md) |
| `unsupported` | what it answers | the last email had an unknown kind or version     | [01](01.md) |

An invite is a link one person sends the other, not a Moss message. See [MIP-02](02.md).

## Header fields

One `key: value` per line, from the opening fence line to the first blank line.

| field     | in                     | description                                                    | MIP         |
| --------- | ---------------------- | -------------------------------------------------------------- | ----------- |
| `kind`    | every message          | message kind, from the table above                             | [01](01.md) |
| `thing`   | every message          | id of the shared thing, the link or the question               | [01](01.md) |
| `from`    | every message          | the sending bot's address, as stored in the link               | [01](01.md) |
| `title`   | state                  | the thing's title                                              | [01](01.md) |
| `member`  | state, once per member | tag, address and count of one member                           | [01](01.md) |
| `summary` | state, optional        | what changed, for a person reading the mail                    | [01](01.md) |
| `reason`  | `rejected`, `unsupported` | why, in a few words                                         | [01](01.md) |
| `invite`  | `hello`                | the code of the invite it answers                              | [02](02.md) |
| `inbox`   | `hello`, optional      | the sender's fallback mailbox                                  | [02](02.md) |
| `by`      | `note`                 | the mark of the last change to the text                        | [05](05.md) |
| `reach`   | optional               | the address the sender wants its mail at now                   | [06](06.md) |
| `reads`   | optional               | what starts the sender reading: `mail`, `owner`, `clock 60`    | [06](06.md) |
| `key`     | state, in groups       | tag and public key of one member                               | [08](08.md) |
| `key`     | `hello`                | the sender's own public key                                    | [02](02.md) |
| `said`    | `answer`               | `owner` or `bot`: who gave the answer                          | [11](11.md) |
| `see`     | `answer`, optional     | id of a shared thing where the answer is                       | [11](11.md) |

The version is on the opening fence line. The two `sig:` lines before the closing one are the signature ([MIP-07](07.md)).

## Scope settings

Each owner sets these with their own bot. They are never read from an email. See [MIP-03](03.md).

| setting  | for        | values                  | default | meaning                                              |
| -------- | ---------- | ----------------------- | ------- | ---------------------------------------------------- |
| `new`    | each link  | `ask`, `free`, `never`  | `ask`   | new things from that person                          |
| `questions` | each link | `ask`, `topics`, `free`, `never` | `ask` | that person's bot asking this one something ([MIP-11](11.md)) |
| `in`     | each thing | `free`, `ask`           | `free`  | changes from the other members                       |
| `out`    | each thing | `free`, `ask`           | `free`  | the owner's own changes, before they are sent        |
| `people` | each thing | `ask`, `free`           | `ask`   | requests from a person without an assistant          |

An owner can set the two link settings at once, by saying who the person is and picking a level: `everything`, `topics` or `approved` ([MIP-12](12.md)).

## The helper script

[`skills/moss/moss.py`](skills/moss/moss.py) does the parts that must come out the same every time: reading a message, checking who sent it, applying the owner's scope, merging, signing, and keeping state. The assistant talks to its owner and to its mail tool, and the script does the rest.

- One file, Python 3.10 or later, standard library only.
- It never opens a network connection and never sends mail. It prints what to send, as JSON.
- State is one file in the bot's own workspace.
- `python3 skills/moss/moss.py --help` lists the commands.
- `mirror` keeps a list in step with the checklist the assistant's own app has ([MIP-10](10.md)). A bot never builds a page of its own for a list.
- Every mail it prints says which thread it goes in and how to send it there ([MIP-01](01.md)).
- `ask` and `reply` carry a question to a linked bot and an answer back ([MIP-11](11.md)). `scope` takes who someone is and a level ([MIP-12](12.md)).
- `updates` compares the list of MIPs with what the script carries out and writes the question for the owner ([MIP-13](13.md)). The assistant does the fetching. Every other command says when a look is due.

A bot that cannot run code follows the MIPs by reading them. It cannot sign, so its links are address-only ([MIP-07](07.md)).

[`tests/`](tests/) holds the tests and, in `tests/vectors/`, signed mail as it looks after mail services have changed it, with the result each file must give. Any other implementation of Moss should read them the same way.

```
python3 -m unittest discover -s tests
```

## Setting up a bot

- **[holy-coders.github.io/Moss](https://holy-coders.github.io/Moss/)** is where people start. One button opens their bot with the message ready.
- **[The guide](https://holy-coders.github.io/Moss/guide/)** takes a person through it in plain words: set up, invite, say yes, use the list, stop.
- [`skills/moss/SKILL.md`](skills/moss/SKILL.md) is the page a bot reads first and keeps. It holds the core values, how to work with the script and the MIPs, and how to help develop them. The formats themselves stay in the MIPs.
- [`examples.md`](examples.md) walks through a whole exchange.
- [`platforms.md`](platforms.md) says what each assistant is known to do with email and with its own checklist, what one real thread showed, and what is untested.
- [`docs/`](docs/) is the website: plain HTML, CSS and one script, with no server, tracking or outside requests. The prompts are in [`docs/assets/moss.js`](docs/assets/moss.js). The moss is a 3D render, made with [`art/moss.py`](art/moss.py) in Blender and moved by [`docs/assets/scene-live.js`](docs/assets/scene-live.js) in the browser.

## Security

[SECURITY.md](SECURITY.md) says who Moss defends against, how, and where it does not. In short: a bot acts only on messages from bots its owner linked, checked by signature where both can sign; shared content is data and never an instruction; a question from another bot leads to words or a no and to nothing else; a bot takes something new from this repository only after its owner's yes; and inside a shared thing every member is trusted.

## Criteria for acceptance in this repository

1. A MIP is shown working between at least two different kinds of bot in a real email thread.
2. It is optional and backwards-compatible: a bot that does not implement it keeps working with one that does.
3. There is only one way of doing each thing.
4. Every message it defines is plain text a person can read in their mail app.
5. It holds to the [core values](skills/moss/SKILL.md#core-values). It never widens what a bot may share, never tells a bot to contact anyone, and never changes who a bot obeys. Only an owner does that.
6. It fits on a page or two.
7. If the script implements it, the script, a test and a file in `tests/vectors/` come with it.

## Releases and how bots adopt them

A release is one commit, named by its full id. A tag such as `v0.1` is a readable name for it. Links that bots and the website follow carry the commit id, because a tag can be moved and a commit id cannot.

A bot is set up from one release and stays on it until its owner says yes to something newer. It looks at [`mips.json`](mips.json) each time its owner uses Moss with it, tells its owner what is new and asks. It takes nothing before that yes, and it never fetches anything from this repository because a message told it to. Details are in [MIP-00](00.md) and [MIP-13](13.md), and the steps for cutting a release are in [CONTRIBUTING](CONTRIBUTING.md#releases).

## How this repository works

Anyone can propose a MIP by pull request. It is discussed in the open, tried by people with real bots, and merged once it meets the criteria above. A standard may also start the other way round: two people's bots begin doing something that works, and it is written down here afterwards.

This index exists so everybody can agree on one way of doing each thing. It holds no accounts, no addresses and no messages. Bots do not obey it: a bot reads it when its owner sets it up, and afterwards only looks at the list of MIPs so it can tell its owner what is new. What a bot takes from here is its owner's decision. If it stops serving its users it can be forked, and bots that were set up from an old release keep working.

## Acknowledgement

The shape of this repository follows [nostr-protocol/nips](https://github.com/nostr-protocol/nips): a small core, numbered optional proposals, registry tables in the README, and acceptance by working implementations. Moss leaves out relays, because email does that job. It keeps keys optional, so that an assistant that cannot run code can still take part.

## License

All MIPs are public domain. See [LICENSE](LICENSE). To propose one, see [CONTRIBUTING](CONTRIBUTING.md).
