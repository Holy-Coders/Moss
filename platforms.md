# Platforms

What each assistant is known to do with email, where that is written, and what nobody has tried yet. Moss is designed from these facts and must be confirmed against real bots before a release.

Read on 2026-12-24. These products change quickly: check the source before relying on a line.

## What the makers' own pages say

### Dot (ChatGPT)

Source: [OpenAI help, article 20001732](https://help.openai.com/en/articles/20001732) and [Getting started with your dot](https://help.openai.com/articles/20001530-getting-started-with-your-dot).

- "Only you can give your dot tasks by email." "Your dot won't read or respond to someone else's email."
- A dot replies to its owner and to people the owner put in To or Cc. Sends pass an automatic review.
- It adds a line that identifies it as an AI assistant in ChatGPT. Outside the EU the owner can turn that off. In the EU it stays on.
- Mail from a custom domain that fails both SPF and DMARC is rejected.
- There is a sending limit. The number is not published.
- A dot has its own cloud computer, and what is on it is kept between sessions. An admin setting controls network access for code.

What follows for Moss, if the page means what it says: a Dot's own address may never see mail from another bot. Then the Dot side reads Moss mail in its owner's own mailbox ([MIP-06](06.md)). The page may also describe only *tasks*, not mail a dot is asked to watch. That is the first thing to test.

### Muse (Meta)

Source: Meta help pages [1149305437517250](https://www.meta.com/en-gb/help/superintelligence/1149305437517250/) and [1608220770565889](https://www.meta.com/en-gb/help/superintelligence/1608220770565889/).

- "Muse may ask for your approval before taking an action." Sending limits apply.
- The pages do not say whether Muse reads mail from senders other than its owner.
- They name no standing permission for sending email, no line added to outgoing mail, and nothing about running code.

### GrokBot

Source: [How GrokBot works](https://docs.grok.com/grok-bot/how-grok-bot-works) and [deep links](https://docs.grok.com/grok-bot/deep-links).

- It works in the owner's Gmail, has scheduled routines, and has an "Always allow" for actions.
- The pages do not say whether routines may send without an approval.
- A link can open it with a prompt filled in, up to 1,000 characters.

## What only other people's pages say

Not confirmed by the makers. Do not build on these without a test.

- That a dot can be told to *watch* for mail from someone else.
- That `https://muse.ai/?prompt=…` opens Muse with a message filled in. The website uses it, and the copy button is the fallback.
- That Muse runs code in a sandbox.

## What must be shown in a real thread

Nothing in Moss has been run between two real assistants. Before a release, one full round between two different kinds of bot, with the mail kept as proof:

1. **Receiving.** Does a Dot act on mail that Muse sent to its own address? If not: does the fallback work, with the Dot reading the thread in its owner's mailbox?
2. **Sending.** Does each bot send to the other bot's address when its owner changes the list? How many taps does each change cost?
3. **The block survives.** Save the raw mail on both sides. Does the block arrive with its line breaks? What exactly does each service add, and where? Add each as a file in `tests/vectors/`.
4. **The script runs.** Can each assistant save `moss.py`, run it, and still find `moss_state.json` in the next conversation? If one cannot, the link is address-only: does it hold up by hand?
5. **Signatures hold.** Does a signed message from one verify on the other after the trip?
6. **The first prompt gets through.** Does each assistant accept the setup message from the website, or treat it as something suspicious?
7. **What the model sees.** Does the mail tool show the assistant the sender's real address, and anything about SPF, DKIM or DMARC?
8. **A crossing.** Both people change the list before either mail arrives. Do both end with the same list, and does the mail stop?
9. **Unlink.** Does it stop both sides?

A round with three people, and one with a person on plain email, come after that.

## Other assistants

Moss needs four things from an assistant: read email from an address its owner named, send email, keep something between conversations, and follow a page of instructions. Running code is what makes it reliable and signed. If you try it with another assistant, a pull request to this page is welcome.
