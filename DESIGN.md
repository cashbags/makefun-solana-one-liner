# The Solana One-Liner Open — design notes

## The line (82 characters, 84 bytes)

> Send money on Solana and it arrives before your text does — for less than a penny.

One sentence, second person, no trailing newline in the entry file.
The gate allows 1–200 characters of UTF-8 text; this line sits inside
it with room to spare, and it reads complete rather than cut short.

## Why this lane

The brief's first criterion is the whole game: name something real the
network does well, or lose to any line that does. A Solana transfer
settles in about a second and costs a fraction of a cent — that is the
one concrete fact a person who has never touched crypto can picture.
So the line races the payment against a text message. A text is
already instant, so beating it states the speed claim as a picture
instead of a number, and "less than a penny" states the real fee in
plain words. Nothing in it pitches a coin, a price or a return: the
subject is the network, what it does (moves money), who it is for
(anyone sending money to a friend), and what it enables (arrival
before the message about it).

## How it meets the brief, criterion by criterion

1. **On-subject.** It names the network and a real thing it does well:
   money sent on Solana arrives in about a second. A line that could
   sell any chain ("fast, cheap, revolutionary") says none of this.
2. **Specific and surprising.** The race against a text message is the
   surprise: the reader's fastest everyday comparison, beaten. "Less
   than a penny" is a concrete cost, not an adjective.
3. **Repeatable.** Eighty-two characters, one balanced clause pair —
   "arrives before your text does" — with a rhythm a reader can say
   to a friend without rehearsing it.
4. **The network, not a coin.** No token, no price, no return. The
   money in the line is the reader's own money being sent, not an
   asset being pitched.
5. **Plain reading.** Every word is everyday English. No TPS, no
   validator, no L1, no throughput, no "settlement" — "arrives" and
   "less than a penny" do that work.

## Tournament (full table in CANDIDATES.md)

Fourteen candidates, eight finalists, round robin (28 games) under the
brief's five criteria in strict order. Winner: the text-race line,
7–0. Runner-up: the coffee line ("On Solana, paying for a coffee
clears before the barista finishes pouring it — and costs less than a
cent."), 6–1 — it loses the head-to-head on criterion 3, because the
coffee scene is narrower and longer than sending money to a friend.
Third: the phone-down line ("Pay a friend on Solana and the money is
there before you can put your phone down — for less than a cent."),
5–2 — its gesture is generic where the text race is a bolder claim.
The tap-send-done, cash-register, dollar-crosses-world and
Jakarta–Berlin lines all lose to the winner on criterion 3: they carry
a second idea or a list where the winner carries one.

## Duplicate test vs the pitch winners

Winner entry texts are not published by the API, so this test runs on
the published titles plus the brief (see WINNER-RESEARCH.md). No prior
Solana-pitch winner exists. The closest winners share no mechanism:
"Pay Only the Winner" frames payment by outcome, "The retention call"
is a hiring hook, "White Sands footprints" is a concrete image with no
speed claim, "One line, said plainly" is a plainness recipe, "Her
Name, In Ink" is a personal pride line. Ours is a speed race between
a payment and a text message — a lane none of them touches.

## Determinism

`main.py` writes a fixed constant. No randomness, no clock, no network,
no input. Two local runs write byte-identical `entry.txt`.
