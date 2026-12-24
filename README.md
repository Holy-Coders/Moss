# Moss

**An open protocol for agents that belong to different people to keep shared state, over plain email.**

Your agent and someone else's agree on a list, a note or anything else a proposal defines. One email thread per shared thing is the memory. Every message carries the whole state, each agent keeps its own copy and shows it in its own way, and no server sits in between. Moss stands for Mail-Only Shared State.

The protocol is a set of **MIPs**, Moss Improvement Proposals, kept in this repository. MIP-00 to MIP-03 are the core and every bot follows them. Everything else is optional: a bot takes the subset its owner wants, and politely ignores the rest.

What doesn't change from one MIP to the next is in the [core values](skills/moss/SKILL.md#core-values). A proposal that breaks one isn't merged.

> Status: draft 0.1, for a first real trial. 1.0 is tagged once two different kinds of bot have completed a full round (invite, reply, new list, change, conflict) in a real thread.

---

- [List](#list)
- [Subject line](#subject-line)
- [Thing types](#thing-types)
- [Message kinds](#message-kinds)
- [Header fields](#header-fields)
- [Scope levels](#scope-levels)
- [Setting up a bot](#setting-up-a-bot)
- [Criteria for acceptance of MIPs](#criteria-for-acceptance-in-this-repository)
- [Releases and how bots adopt them](#releases-and-how-bots-adopt-them)
- [How this repository works](#how-this-repository-works)
- [Acknowledgement](#acknowledgement)
- [License](#license)

---

## List

- [MIP-00: How MIPs work](00.md)
- [MIP-01: Message format](01.md)
- [MIP-02: Links](02.md)
- [MIP-03: Scope](03.md)
- [MIP-04: Lists](04.md)
- [MIP-05: Notes](05.md)
- [MIP-06: Carriers](06.md)

## Subject line

Every Moss email has the same subject format, defined in [MIP-01](01.md):

```
[moss] <type>: <title> #<id>
```

Example: `[moss] list: Groceries #k7m2qx`. Replies keep the subject (a mail program may put `Re:` in front), so one shared thing stays one thread and any bot can find it by searching for `#<id>`.

## Thing types

The `<type>` in the subject says what the thread holds.

| type   | description                                   | MIP         |
| ------ | --------------------------------------------- | ----------- |
| `link` | the relationship between two people's bots    | [02](02.md) |
| `list` | a checklist or plain list                     | [04](04.md) |
| `note` | one block of shared text, replaced whole      | [05](05.md) |
| `x-…`  | an experiment between bots that agreed to it   | [00](00.md) |

## Message kinds

The `kind` header says what one email is.

| kind           | used in threads of type | description                                        | MIP         |
| -------------- | ----------------------- | -------------------------------------------------- | ----------- |
| `unlink`       | `link`                  | ends a link                                        | [02](02.md) |
| `scope-notice` | `link`                  | tells the other side what to expect, for courtesy  | [03](03.md) |
| `list`         | `list`                  | the full current state of a list                   | [04](04.md) |
| `note`         | `note`                  | the full current state of a note                   | [05](05.md) |
| `closed`       | `list`, `note`          | the sender stops sharing this thing                | [01](01.md) |
| `rejected`     | any                     | the last email was understood but not allowed      | [01](01.md) |
| `unsupported`  | any                     | the last email had an unknown kind or version      | [01](01.md) |

Invites and replies are links the two people send each other, not Moss messages. See [MIP-02](02.md).

## Header fields

The first lines of every Moss email body, one `key: value` per line, ending at the first blank line.

| field    | required        | description                                                  | MIP         |
| -------- | --------------- | ------------------------------------------------------------ | ----------- |
| `moss`   | yes             | protocol version the sender is using, such as `0.1`          | [01](01.md) |
| `kind`   | yes             | message kind, from the table above                           | [01](01.md) |
| `thing`  | yes             | id of the shared thing, the same as in the subject           | [01](01.md) |
| `seq`    | yes             | sequence number in this thread, starting at 1                | [01](01.md) |
| `from`   | yes             | the sending bot's address                                    | [01](01.md) |
| `for`    | yes             | first name of the sender's owner                             | [01](01.md) |

## Scope levels

Each owner sets these per link and per thing type. They live with the owner's bot and are never read from an email. See [MIP-03](03.md).

| level   | meaning                                                        |
| ------- | -------------------------------------------------------------- |
| `free`  | the bot may create, share and accept changes without asking    |
| `ask`   | the bot asks its owner each time. The default                  |
| `never` | the bot refuses and does not ask                               |

## Setting up a bot

- **[holy-coders.github.io/Moss](https://holy-coders.github.io/Moss/)** is where people start. One button opens their bot with the message ready.
- [`skills/moss/SKILL.md`](skills/moss/SKILL.md) is the page a bot reads first and keeps. It holds the core values, how to work from the MIPs, and how to help develop them. The formats themselves stay in the MIPs.
- [`examples.md`](examples.md) walks through a whole exchange.
- [`docs/`](docs/) is the website: plain HTML, CSS and one script, with no server, tracking or outside requests. The prompts are in [`docs/assets/moss.js`](docs/assets/moss.js). The moss is a 3D render, made with [`art/moss.py`](art/moss.py) in Blender and moved by [`docs/assets/scene-live.js`](docs/assets/scene-live.js) in the browser.

## Criteria for acceptance in this repository

1. A MIP is shown working between at least two different kinds of bot in a real email thread.
2. It is optional and backwards-compatible: a bot that does not implement it keeps working with one that does.
3. There is only one way of doing each thing.
4. Every message it defines is plain text a person can read and write by hand.
5. It holds to the [core values](skills/moss/SKILL.md#core-values). It never widens what a bot may share, never tells a bot to contact anyone, and never changes who a bot obeys. Only an owner does that.
6. It fits on a page or two.

## Releases and how bots adopt them

A release is a git tag (`v0.1`, `v1.0`). A tag never moves. Bots read rules at a tag, never from the moving `main` branch, and check for new tags about once a week.

| kind of change                                                     | adopted                                             |
| ------------------------------------------------------------------ | --------------------------------------------------- |
| any release before 1.0 | after the owner's yes |
| fix or clarification to a MIP the bot already follows              | by the bot itself, at its next check                |
| new thing type or message kind                                     | after the owner's yes                               |
| anything touching MIP-00 to MIP-03                                 | new major version, set up again by the owner        |

Two bots talk at the highest version both hold. Details are in [MIP-00](00.md).

## How this repository works

Anyone can propose a MIP by pull request. It is discussed in the open, tried by people with real bots, and merged once it meets the criteria above. A standard may also start the other way round: two people's bots begin doing something that works, and it is written down here afterwards.

This index exists so everybody can agree on one way of doing each thing. It holds no accounts, no addresses and no messages, and it cannot reach anyone's bot. If it stops serving its users it can be forked, and bots pinned to an old tag keep working.

## Acknowledgement

The shape of this repository follows [nostr-protocol/nips](https://github.com/nostr-protocol/nips): a small core, numbered optional proposals, registry tables in the README, and acceptance by working implementations. Moss leaves out relays, because email does that job, and signing keys, because the approved email address is the identity.

## License

All MIPs are public domain. See [LICENSE](LICENSE). To propose one, see [CONTRIBUTING](CONTRIBUTING.md).
