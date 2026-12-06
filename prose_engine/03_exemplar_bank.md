# 03 — Golden Exemplar Bank

There are 25 passages (163–324 words each) from *The Way of Shadows* (WOS) and *Shadow's Edge* (SE), sorted into four modes.

## How this bank is stored (read first)

The passages are published, copyrighted novels, and this repository is public, so the bank does **not** reproduce them in full. Each entry gives:

- **Location**: book and chapter (EPUB spine numbering).
- **Anchors**: the exact first words and last words. The passage is everything in between.
- **Key line(s)**: a short verbatim quote of the line that shows the technique.
- **Annotation**: two sentences on why the rhythm, word choice and syntax work.

**To get the full verbatim text for drafting sessions,** run this against your own copies:

```bash
python3 prose_engine/extract_exemplars.py
```

That writes `prose_engine/exemplars_full.local.md`, which is git-ignored. Every anchor has been checked against the EPUBs. Word counts are listed below and come from `extract_exemplars.py --check`. The skill and system prompt load the local file when it exists and fall back to this bank when it doesn't.

---

## Mode A — Kinetic action / violence

### A1 · WOS ch. 1 · 185 words · *Violence offstage, dread onstage*
**From** "Above him, the assassin reached two fingers…" **to** "…it didn't take much imagination to guess."
**Key lines:** "Azoth didn't see Durzo move, but the whistle ended in a gurgle and a moment later, the assassin's body tumbled to the floor." / "A few feet away, something was dripping from the boards into a puddle."
**Annotation:** A whole fight among seven men is told only through sound, flexing boards and liquid, because the POV is face-down in mud and trying not to disturb a spider on his thumb. The tight frame and the refusal to name the blood ("it didn't take much imagination to guess") make the violence worse than describing it would.

### A2 · WOS ch. 15 · 274 words · *Beating that ends in collapse*
**From** "He swept Azoth off the ground as if he were a kitten…" **to** "…seemed further and further away."
**Key lines:** "He locked the door, unlocked it, and relocked it in rapid succession." / "Then the world faded into repeated heavy blows and exploding light and pain and the sharp garlicky breath of Master Blint and distant shouting…"
**Annotation:** The sentences stay short and exact while Azoth is still thinking, and a compulsive tic (lock, unlock, relock) runs through the middle of the violence. When he loses consciousness the syntax gives way to a single polysyndetic sentence. The structure acts out the blackout, so the prose never has to say "he passed out."

### A3 · WOS ch. 24 · 306 words · *The botched kill, told technically*
**From** "He recovered late, and it was as if his training abandoned him." **to** "…He'd done it just like Durzo had taught."
**Key lines:** "The knife bit into the back of Devon's neck, hit spine, and bounced out." / "slashed again, twice, slightly up, so the blood shot down rather than up. Not a drop got on Kylar."
**Annotation:** The anatomy is plain and cold ("hit spine, and bounced out"), and the boy's moral panic comes out as angry questions about the victim ("Why must he act like a sheep?"), not as guilt. Ending on correct technique ("just like Durzo had taught") is the cruelest beat, because competence is what remains once the conscience has gone quiet.

### A4 · SE ch. 27 · 301 words · *Cold-rage interrogation and a warehouse fight*
**From** "Kylar caught one of the mugger's flailing hands…" **to** "…They hurried to Death's embrace."
**Key lines:** "A bone popped. The man screamed. Kylar waited, then squeezed harder. Another bone popped." / "Dress a thug in armor and give him a sword instead of a cudgel and you don't get a soldier, you get a thug who swings a sword like a piece of wood."
**Annotation:** The torture is a four-beat loop of subject-verb sentences, and "waited" turns the cruelty into patience, which is scarier. In the middle of the fight the narrator stops for a second-person aphorism about thugs and then ends on a mock-grand cliché ("Death's embrace"). The contempt for incompetent killers is a joke the voice keeps telling.

### A5 · WOS ch. 59 · 201 words · *Bravura feat, then flight from grace*
**From** "Durzo caught the bow in his hand…" **to** "…He was already gone."
**Key lines:** "Durzo emptied the quiver of twenty arrows in less than ten seconds. It was, Durzo thought, some damn fine shooting." / "Count Drake's mouth opened to bestow a blessing. Durzo couldn't take it. He was already gone."
**Annotation:** The feat comes as an ordered kill list (the giant, then the meisters, then the officers) with hard numbers, and then the man who did it gives it a dry review in his own idiom. The scene turns on what Durzo can't bear, which is being thanked. Three short sentences carry him out of frame before the blessing lands.

### A6 · WOS ch. 7 · 242 words · *Ten minutes of setup, four sentences of fight*
**From** "“I don’t want to spar at all…" **to** "…He didn’t offer to help Lord Gyre stand."
**Key lines:** "Before Logan could react, Solon jabbed his fingers through the boy’s visor and grabbed the nosepiece." / "He didn’t offer to help Lord Gyre stand."
**Annotation:** The stakes are stacked by other people's reactions (hooting men, a troubled Marcus, Logan's own second thoughts) until the reader expects a long duel. Then the fight is one dirty trick in four sentences, and the courtesy Solon withholds afterward is the real blow.

---

## Mode B — Subtext-heavy dialogue and blocking

### B1 · WOS ch. 11 · 296 words · *Two people who won't say what they mean*
**From** "“He really does have you nervous…" **to** "…“I don't think he has it in him.”"
**Key lines:** "“No.” / “Liar.”" / "It was a cheap shot. Moreover, it was the kind of comment a whore would have been hit with enough times that she was well armored against it now." / "Now you're staring at your hands again."
**Annotation:** Every line deflects: denial, accusation, a counter-jab, then an anecdote cut off with "Spare me." Meanwhile the body (staring at his hands, at her breasts) gives away what the words hold back. The narrator scores the exchange like a fight judge ("It was a cheap shot"), which is how this voice turns dialogue into combat.

### B2 · WOS ch. 11 · 317 words · *Tenderness withheld on purpose*
**From** "“You see more than most, don't you,” Momma K said." **to** "…“First kill, too,” Momma K said. “Good.”"
**Key lines:** "She couldn't remember the last time she'd held someone who hadn't paid for the privilege." / "“So, Azoth,” she asked, folding her arms under her breasts, “who'd you kill?”"
**Annotation:** The passage lays out Momma K's whole argument for comfort in italic questions and lets the reader want her to hold the boy. Then she chooses strategy, and the choice is a single blunt question. The emotional climax is something she doesn't do, and the one-word verdict "Good." is colder than any description could be.

### B3 · WOS ch. 2 · 284 words · *Public power, private hatred*
**From** "Azoth held out his four coppers." **to** "…Go bugger yourself, Ratty Fatty.”"
**Key lines:** "Azoth didn't protest, didn't point out that Doll Girl was mute. Rat knew. Everyone knew." / "Black hatred stabbed through him. Azoth hated Rat, hated the guild, hated himself."
**Annotation:** The dialogue is short, crude and transactional ("Eight, puke."), while the narration tracks the audience: who shifts, who laughs, who just hopes Rat stays in a good mood. The release is a schoolyard insult delivered with phlegm, and its childishness is what makes it brave and doomed.

### B4 · SE ch. 5 · 306 words · *Being looked at as a commodity*
**From** "He beckoned her forward, and she climbed…" **to** "…“You're already a whore.”"
**Key lines:** "Garoth Ursuul looked at her as if she were a pile of grain and he was trying to guess her weight." / "Her nudity was her armor. It blinded the drooling fools."
**Annotation:** Vi's cynical stage-management of her own body (no undergarments, "the most punctilious obedience") is answered by a man who looks at her the way a farmer looks at grain. The single dismissive line that "sank in with barbs" shows that her armor is real and also breakable. The metaphors come from commerce and farm work, not from romance.

### B5 · WOS ch. 60 · 170 words · *The confession, and a gesture that undercuts it*
**From** "He threw a garlic clove in his mouth." **to** "…he'd never let himself see the evil there."
**Key lines:** "“Rat didn't mutilate Doll Girl,” Durzo said. “I did.”" / "Kylar couldn't move. Couldn't breathe. Couldn't even protest."
**Annotation:** The worst revelation in the book is set up by a snack, Durzo's garlic habit, and lands in two words after a long, rambling confession. The environment takes over the pulse (the fan "chopped into pieces"), and then a triple fragment and a self-indicting question move the horror from Durzo to Kylar's own blindness.

### B6 · WOS ch. 7 · 230 words · *The insult duel that ends in friendship*
**From** "“The duke?” the guard asked…" **to** "…he decided he liked him."
**Key lines:** "*Not a simpleton, an ass.*" / "“She was blind,” Solon said, and when the man laughed, he decided he liked him."
**Annotation:** Solon's verdict on the guard is revised in italics three times, and the exposition (gone and not gone) is withheld as a game. The insults are long, crafted ethnographies that build the world, and the duel is won by the shortest line, which turns the insult on himself.

### B7 · WOS ch. 7 · 257 words · *Humiliation answered with grace*
**From** "Logan removed his helmet, and he was red-faced…" **to** "…“Yes, sir!”"
**Key lines:** "He said, “I, I deserved that." / "Logan let the pained silence sit and grow."
**Annotation:** The scene's peak is not the win but how the loser takes it: an apology with a stammer, then a command that punishes the men with their own idea of entertainment. A held silence does what a speech would have spoiled.

---

## Mode C — Quiet atmosphere / worldbuilding / grief

### C1 · SE ch. 3 · 305 words · *Worldbuilding as gallows humor*
**From** "Hell's Asshole was no place for a king." **to** "…that sanity-breaking sound."
**Key lines:** "reeked of brimstone and human waste in its three forms: their shit, their dead, and their unwashed flesh." / "There was only one wall because the Hole was a circle."
**Annotation:** The exposition is exact (five paces, three paces, a slope toward the drop), and every detail is a threat to the body, so the setting is felt rather than looked at. A crude, deadpan opener and a dark comic list sit alongside real terror, and the reader laughs and recoils in the same sentence.

### C2 · WOS ch. 2 · 302 words · *Exposition that ends in a sting; love as arithmetic*
**From** "They were propped against a wall several blocks away…" **to** "…Jarl didn't even notice."
**Key lines:** "Cenarians didn't think long term because they didn't live long term." / "In the Warrens, there wasn't even pride." / "Azoth sighed and took the small piece for himself."
**Annotation:** An architectural comparison built on three parallel "If…" clauses ends on a social verdict, not a fact, so even the world-notes are delivered with bitterness. Then a loaf torn into uneven thirds carries more love than any line of dialogue: a starving child takes the small piece because a mute girl puckers her face.

### C3 · WOS ch. 15 · 263 words · *The wound as evidence*
**From** "Rat's sadism was evident." **to** "…Rat's death had been even more horrible."
**Key lines:** "the resulting scar would tug the corner of Doll Girl's mouth up into an unnatural grin forever." / "All in all, her face was, and was supposed to be, a testament to cruelty."
**Annotation:** The injury is mapped like a surgeon's chart (loops, X-shapes, swelling, a reset nose), and the narration then reads the *intent* behind it, which is where the horror really is. The grief comes out as a wish for a crueler revenge, not as tears: anger is the feeling this POV can bear.

### C4 · SE ch. 16 · 163 words · *A parable in place of an explanation*
**From** "Jarl hadn't banged since he'd become Shinga." **to** "…they never tried."
**Key lines:** "That future had arrived so suddenly he didn't know what to do with it. Freedom lay useless in his hands." / "The iron bulls were so sure they couldn't get free, they never tried."
**Annotation:** Jarl's trauma is never put in therapeutic language. It is moved into a secondhand animal fable ("He'd never seen one, of course"), told in plain, practical detail. The parable ends without a moral attached, and the reader makes the connection the character can't say out loud.

### C5 · WOS ch. 2 · 231 words · *Shame, then resolve*
**From** "Looking at that treasure, part of Azoth…" **to** "…He knew who he'd kill first."
**Key lines:** "He was so ashamed. He was so afraid. Afraid of Rat. Afraid of Durzo Blint. Always afraid." / "He knew who he'd kill first."
**Annotation:** The passage admits the ugly impulse first (he wanted to rob his friend) so that the gift lands as grace, not sentiment. The cascade of fragments gets shorter as the fear builds, and then a six-word chapter button changes the boy from victim to killer.

### C6 · WOS ch. 7 · 192 words · *Architecture as moral opinion*
**From** "Solon Tofusin led the nag…" **to** "…The squalor there made the wealth here obscene."
**Key lines:** "These had been made by those hoping their money could purchase culture." / "Slave money, he thought."
**Annotation:** The street is a catalog of borrowed exotic styles, satirized by an outsider and landed on a two-word verdict. The next paragraph complicates the POV instead of flattering him: slavery doesn't appal him, only this kind does.

---

## Mode D — Sharp interiority / cynicism / wit

### D1 · WOS ch. 24 · 203 words · *The mind as a drill*
**From** "Kylar was awake instantly." **to** "…The third time, he didn't."
**Key lines:** "*What do you smell?* Blint, sewage, the Plith." / "Fortunately, he'd capped the point that first time, and the second time. The third time, he didn't."
**Annotation:** Interiority is shown as a trained procedure: italic questions with telegraphic answers. The character's competence is the window into his mind. The rule-of-three anecdote about the sword ends on a deadpan sting that makes the training funny and appalling at once.

### D2 · SE ch. 16 · 266 words · *Self-mocking menace*
**From** "So Kylar materialized in front of the Shinga." **to** "…but the effect was worth it."
**Key lines:** "hatredenvygreedmurder betrayal" / "he knew what the man was seeing—because, well, because he'd practiced it in the mirror." / "It was totally gratuitous—it spoiled his night vision, not to mention feeling unpleasant, but the effect was worth it."
**Annotation:** The mythic Night Angel reveal is undercut from inside by a young man who rehearsed the scary face and knows the blue fire is showing off. The voice keeps two registers going at once, legend and smart-aleck, and the run-together "hatredenvygreedmurder" turns judgment into something typographic.

### D3 · SE ch. 5 · 257 words · *Seduction as tradecraft*
**From** "If the guard was like most men…" **to** "…“I, uh, don't think that would be a problem,” he said."
**Key lines:** "If the guard was like most men, he would stare for two to four seconds, double-check that no one was noticing him stare, and then stare again. The trick was—*Now.*" / "Vi instantly forgot him and listened."
**Annotation:** Vi's mind runs seduction as a timed operation, with stopwatch numbers and cultural adjustments for Khalidoran personal space. The em-dash interrupted by an italic "*Now.*" puts the reader inside the timing. The final dismissal ("instantly forgot him") is the cynicism in four words.

### D4 · WOS ch. 15 · 179 words · *Precise distinctions, deadpan escalation*
**From** "Azoth's training was brutally hard…" **to** "…Azoth's life was good."
**Key lines:** "Azoth's training was brutally hard, but it wasn't brutal." / "Azoth hurt exactly as much as Blint wanted him to. Usually, that was a lot." / "It was the closest thing to safety he'd ever known."
**Annotation:** The wit is precision. The voice separates "brutally hard" from "brutal" and then undercuts its own reassurance with "Usually, that was a lot." The italic refrain "*But so what?*" and the plain verdict "Azoth's life was good" are only heartbreaking because the narrator never asks for pity.

### D5 · SE ch. 71 · 324 words · *Refusing to believe you're crying*
**From** "Something splashed on his cheek." **to** "…But he would never forgive her."
**Key lines:** "*That bitch called me stupid.* / And so she was." / "If she did this, it would be like rape, and Vi knew rape."
**Annotation:** Vi's grief arrives as an insult she remembers and an annoyed "*What the hell?*". Then the narrator coldly agrees with her in four words. The moral reasoning goes in short, blunt, repeated clauses ("Vi knew rape") with no softening, and the last line shuts the door on any happy ending.

### D6 · WOS ch. 59 · 235 words · *Seven centuries of self-loathing, in idiom*
**From** "Durzo's heart had just leapt out that goddam window." **to** "…*Where did I go wrong?*"
**Key lines:** "*In all my years, I never tried anything so dumb, and here he does it on his first day—and it works.*" / "All the world was salt and Durzo Blint was an open wound."
**Annotation:** The cosmic register (seven centuries, Jorsin, legends) is set inside profane, grudging speech ("goddam", "The stubborn fool"), so the immortal sounds like a tired mentor. A single bodily metaphor (salt and an open wound) does all the emotional work and comes back twice more in the chapter.
