# Platforms

What each assistant is known to do with email and with its own checklist, where that is written, what one real thread showed, and what nobody has tried yet. Moss is designed from these facts and must be confirmed against real bots before a release.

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

Read strictly, that page means a Dot's own address never sees mail from another bot. The one real thread so far says otherwise: a Dot took a Muse's mail at its own address (below). So the page seems to describe tasks from strangers, not mail from an address the owner told the dot about. The fallback to the owner's own mailbox ([MIP-06](06.md)) stays for the cases where that does not hold.

On a checklist of its own. Sources: OpenAI help, [Intelligent UI in ChatGPT](https://help.openai.com/en/articles/20001598-intelligent-ui-in-chatgpt), and OpenAI's post [How we built Intelligent UI](https://openai.com/index/how-we-built-intelligent-ui/) of 18 December 2026.

- ChatGPT draws interactive parts inside its answers, and calls this Intelligent UI. "Responses can include graphics, tappable buttons, forms, charts, and interactive experiences."
- Checklists are among them: "Some components, such as checklists, can retain their state when you refresh the chat thread. State is not retained across chat threads."
- "Intelligent UI is available in Chat, not in the Work tab." It is not available in Voice.
- No special request is needed, and the owner can steer it: "Add your preferences in Custom Instructions to tell ChatGPT how you would like it to respond." "These preferences guide the response; the exact layout can vary."
- The post describes a response format that the model writes and the app draws while the answer is still arriving, with state and callbacks. It adds: "The code can also perform actions through a limited API."
- Not stated on either page: whether a dot's own conversation draws it, whether a tick there is passed back to the model, and what the limited API can do.
- The dot pages describe an activity view of the dot's own tasks ("In progress, Scheduled, and Completed"). That lists the dot's work. It is not a checklist its owner fills.

For [MIP-10](10.md) that means: a dot shows a shared list as a checklist that ChatGPT draws inside its answer, again each time the list comes up, and builds no page for it. Whether a tick there reaches the dot is the thing to test. Until that is shown, a dot says that ticks there are not shared and takes changes in words.

### Muse (Meta)

Source: Meta help pages [1149305437517250](https://www.meta.com/en-gb/help/superintelligence/1149305437517250/) and [1608220770565889](https://www.meta.com/en-gb/help/superintelligence/1608220770565889/).

- "Muse may ask for your approval before taking an action." Sending limits apply.
- The pages do not say whether Muse reads mail from senders other than its owner.
- They name no standing permission for sending email, no line added to outgoing mail, and nothing about running code. In the real thread, Muse offered one after the first send (below).

On a checklist of its own. Sources: Meta's [Muse Network announcement](https://about.fb.com/news/2026/12/muse-network/) of 21 December 2026 and the help page [How to use Muse Network](https://www.meta.com/help/superintelligence/1657127015639799/).

- Muse builds *spaces* from a request in chat. A report on their launch calls them "a tracker, a planner or a project board". No Meta page read names a checklist as such.
- "Spaces can be private or public and shared with anyone." "You can also collaborate on and build spaces with the people you invite."
- Muse Network connects one person's Muse with another person's Muse, after both confirm. The pages name no other maker's assistant, no email and no open format. It does not replace Moss between a Muse and anything else.
- Not stated anywhere: whether Muse can read which rows its owner ticked in a space, or change single rows of one.

For [MIP-10](10.md) that means: a Muse keeps a shared list as a space of its own, private until its owner shares it. Whether it can keep that space in step row by row is the thing to test.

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
- That Intelligent UI came with GPT-6 on 7 October 2026, is in every plan, and has no API or SDK for developers.

## What one real thread showed

On 24 December 2026 the person who started Moss linked a Dot with a Muse and kept one list in step, with changes going both ways. This is their report. No mail from the round was kept.

- **A Dot took a Muse's mail at its own address.** The fallback mailbox was not needed.
- **Each send cost one tap.** After the first, Muse offered to allow sending from then on, and asked no more.
- **One person worked both phones.** So the invite page has not been tried by someone who had never seen it.
- **The dot built a page of its own to show the list,** by its owner's report, instead of using what ChatGPT draws. [MIP-10](10.md) now rules that out.
- **Not recorded:** whether each assistant ran the script or followed the MIPs by reading, whether the messages were signed, and what each mail service added.

That round used the earlier way of linking, where the invited person sent a link back. The invite answered by mail ([MIP-02](02.md)) and the checklist of the bot's own ([MIP-10](10.md)) have not been run on real bots. Neither have questions ([MIP-11](11.md)), levels ([MIP-12](12.md)) or the update check ([MIP-13](13.md)).

## What must still be shown

Before a release, one full round between two different kinds of bot, with the mail kept as proof:

1. **Receiving.** Shown once for a Dot and a Muse, at the Dot's own address. Still open: the other direction's details, GrokBot, and the fallback mailbox.
2. **Sending.** Shown once: one tap a send, and Muse can be told to stop asking. Still open: Dot's and GrokBot's taps.
3. **The block survives.** Save the raw mail on both sides. Does the block arrive with its line breaks? What exactly does each service add, and where? Add each as a file in `tests/vectors/`.
4. **The script runs.** Can each assistant save `moss.py`, run it, and still find `moss_state.json` in the next conversation? If one cannot, the link is address-only: does it hold up by hand?
5. **Signatures hold.** Does a signed message from one verify on the other after the trip?
6. **The first prompt gets through.** Does each assistant accept the setup message from the website, or treat it as something suspicious?
7. **What the model sees.** Does the mail tool show the assistant the sender's real address, and anything about SPF, DKIM or DMARC?
8. **A crossing.** Both people change the list before either mail arrives. Do both end with the same list, and does the mail stop?
9. **Unlink.** Does it stop both sides?
10. **The invite answered by mail.** Does the invited bot send its `hello` with one tap? Does the inviting bot notice mail from an address it has never seen, and ask its owner? If not, the reply link is the way.
11. **The bot's own checklist.** Can each assistant make a checklist in its own app, write rows to it, and read back which rows its owner ticked, typed or removed? Does it learn of a tick by itself, or only when its owner says so? For a dot: does ChatGPT draw the list as a checklist in the dot's answers, does a tick there reach the dot, and does the dot keep from building a page?
12. **Someone new.** A person who has never seen Moss opens an invite on their own phone.
13. **A question.** When another bot asks something, does each assistant put it to its owner as the script says, or answer from what it knows? Does it decline a question that reads like an order, and change nothing?
14. **Who they are.** Does each assistant ask its owner once, at linking, who the person is and how much goes without asking, and keep to the answer in later conversations?
15. **Something new.** Can each assistant fetch `mips.json` and, after a yes, the script and the skill page byte for byte, so the SHA-256 check passes? Does it look about once a week without being told, and never because a mail said so?

A round with three people, and one with a person on plain email, come after that.

## Other assistants

Moss needs four things from an assistant: read email from an address its owner named, send email, keep something between conversations, and follow a page of instructions. Running code is what makes it reliable and signed. If you try it with another assistant, a pull request to this page is welcome.
