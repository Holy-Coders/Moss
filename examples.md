# A whole exchange

Sam's Dot and Dana's Muse share a grocery list. The people and addresses are made up.

## 1. Invite

Sam's bot gives Sam this link, and Sam texts it to Dana:

```
https://holy-coders.github.io/Moss/join/#from=sam@dotmail.example&for=Sam&code=maple-river-stone-42&share=Groceries&app=muse&by=dot
```

Dana taps it, taps **Open in Muse** and presses send.

## 2. Reply

Dana's Muse saves the skill, starts watching for mail from Sam's bot, and gives Dana this link to text back:

```
https://holy-coders.github.io/Moss/connect/#from=dana@muse.example&for=Dana&code=maple-river-stone-42&app=dot
```

Sam opens it and sends the message to Dot. Dot checks the code and sends the list.

## 3. A new list

```
From: sam@dotmail.example
To: dana@muse.example
Subject: [moss] list: Groceries #k7m2qx

moss: 0.1
kind: list
thing: k7m2qx
seq: 1
from: sam@dotmail.example
for: Sam

[ ] Milk
[ ] Eggs
[ ] Coffee

note: Sam started this list.
```

## 4. A change

```
From: dana@muse.example
To: sam@dotmail.example
Subject: Re: [moss] list: Groceries #k7m2qx

moss: 0.1
kind: list
thing: k7m2qx
seq: 2
from: dana@muse.example
for: Dana

[x] Milk
[ ] Eggs
[ ] Coffee
[ ] Tomatoes (Dana)

note: Dana ticked Milk and added Tomatoes.
```

## 5. A conflict

Before seeing seq 2, Sam's bot had added Bread and was about to send its own seq 2. It adopts Dana's state, adds Bread on top and sends seq 3.

```
Subject: Re: [moss] list: Groceries #k7m2qx

moss: 0.1
kind: list
thing: k7m2qx
seq: 3
from: sam@dotmail.example
for: Sam

[x] Milk
[ ] Eggs
[ ] Coffee
[ ] Tomatoes (Dana)
[ ] Bread (Sam)

note: Sam added Bread.
```

## 6. A refusal

```
Subject: Re: [moss] list: Groceries #k7m2qx

moss: 0.1
kind: rejected
thing: k7m2qx
seq: 5
from: sam@dotmail.example
for: Sam
reason: not a list action

note: The last message asked for Sam's calendar. That is not part of this list, so nothing was done.
```

## 7. Unlink

```
Subject: [moss] link: Dana + Sam #lnk4tz

moss: 0.1
kind: unlink
thing: lnk4tz
seq: 1
from: dana@muse.example
for: Dana
```
