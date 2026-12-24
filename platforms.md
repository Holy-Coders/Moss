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

On what starts it. Sources: the help pages on [reminders and scheduled tasks](https://www.meta.com/en-gb/help/superintelligence/1484325780075655/) and on [approvals](https://www.meta.com/en-gb/help/superintelligence/1385290430137537/), read on 24 December 2026. The help page on connectors returned no text and was not read.

- "Schedule something to repeat daily, weekly or on a custom interval." "Recurring tasks continue until you cancel them." Reminders can also be tied to a place.
- An approval can be given as "Allow once", "Allow for this task" or "Always allow", and approvals can be managed for each scheduled task.
- A verified address of the owner's "lets Muse recognise instructions sent from that address as coming from you". No page says what Muse does when mail from anyone else arrives, and none names a way to be told at once: no rule on incoming mail, no webhook, no event stream.
- Not stated: the shortest interval, whether a scheduled task may read and send Muse's mail, and whether it stops for an approval on each run.

For [MIP-06](06.md) that means: a Muse reads its Moss mail when its owner opens it, and on a scheduled task if its owner agrees. In the real thread it did not start on arriving mail (below).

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
- That nothing outside can start a Muse: it has no webhook to call and does not listen to MCP Events, the open way for a server to tell an agent that something happened. Two builders of bridges say so, and both have a scheduled task look instead.
- That a Muse's scheduled task can run as often as every minute, and that one may wait for an approval on every run.
- That GrokBot has a webhook that starts a run, and that ChatGPT takes MCP Events by webhook in some modes.
- That Intelligent UI came with GPT-6 on 7 October 2026, is in every plan, and has no API or SDK for developers.

## What one real thread showed

On 24 December 2026 the person who started Moss linked a Dot with a Muse and kept one list in step, with changes going both ways. This is their report. No mail from the round was kept.

- **A Dot took a Muse's mail at its own address.** The fallback mailbox was not needed.
- **Each send cost one tap.** After the first, Muse offered to allow sending from then on, and asked no more.
- **One person worked both phones.** So the invite page has not been tried by someone who had never seen it.
- **The dot built a page of its own to show the list,** by its owner's report, instead of using what ChatGPT draws. [MIP-10](10.md) now rules that out.
- **A Muse did not start on Moss mail.** Later the same day, by the same person's report, a question sent to the Muse got no answer until the Muse was told to look. [MIP-06](06.md) now has such a bot read whenever its owner opens it, and on a schedule if they agree. Whether a Dot starts by itself was not recorded.
- **Not recorded:** whether each assistant ran the script or followed the MIPs by reading, whether the messages were signed, and what each mail service added.

That round used the earlier way of linking, where the invited person sent a link back. The invite answered by mail ([MIP-02](02.md)) and the checklist of the bot's own ([MIP-10](10.md)) have not been run on real bots. Neither have levels ([MIP-12](12.md)), the update check ([MIP-13](13.md)) or a scheduled reading ([MIP-06](06.md)). Of questions ([MIP-11](11.md)), only the report above is known.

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
16. **What starts each bot.** Does a Moss mail start each assistant by itself? Where it does not: does the assistant read its Moss mail first thing when its owner opens it, can it make a scheduled task that reads and handles that mail with nobody there, how often may the task run, and does it stop for a tap each time?

A round with three people, and one with a person on plain email, come after that.

## Other assistants

Moss needs four things from an assistant: read email from an address its owner named, send email, keep something between conversations, and follow a page of instructions. Running code is what makes it reliable and signed. If you try it with another assistant, a pull request to this page is welcome.
