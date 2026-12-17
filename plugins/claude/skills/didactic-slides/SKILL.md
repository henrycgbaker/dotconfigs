---
name: didactic-slides
description: Make teaching slides didactic - arrange a lecture, course or workshop deck (Quarto revealjs, with or without a handout) so that each slide opens on its lead-in, each click adds one step of the argument, figures build in place without moving, and the handout carries the detail. Use when the user asks to "do the flow pass", make lecture or teaching slides didactic, add click-throughs or figure builds, rework how a session reveals its content, turn lecture notes into slides, review a teaching deck click by click, or write or tidy the handout or explanation text that goes with it. Not for business, pitch or status decks, and not for a plain re-render or a project's own sync or publish steps.
---

# Didactic slides

A teaching slide is followed at the speed of the speaker's voice. This skill arranges a session so that
nobody reads ahead of the speaker and every picture arrives when it is being talked about: what the room
sees when a slide opens, what each click adds, where the figure sits and how it builds.

It is a way of looking at a slide and a procedure that keeps the work checkable, not a converter. A layout
rule that is right for ten slides is wrong for the eleventh: judge each slide on its own and place its
layout by hand.

The principles carry three weights:

- **Firm** - holds unless the author says otherwise; check it, do not hope.
- **Default** - a preference of the lecturer these were developed with; the author's notes and the
  project's rules override it.
- Unmarked - judgement: decide per slide and say what you decided.

Outcomes come first here. Plain Quarto/revealjs ways to get them, and the traps, are in
`references/quarto-revealjs.md`.

## Before the first edit

Look for what the project supplies, and use it in preference to the plain techniques:

- **Rules**: `CLAUDE.md`, an authoring guide, a project skill - above all, which file is the source of
  truth and which copies follow it.
- **Theme helpers**: spacing, replace-in-place, one bullet per click, deck-only and handout-only content,
  automatic fitting of pictures.
- **Check scripts** that screenshot click states or measure overflow.
- **A finished session** to skim for the feel, and the author's notes in the source, which outrank
  everything here.

## Who owns what

- **Firm: the author owns the words.** Slide text stays verbatim, emphasis included. Fix an obvious typo,
  or code that would not run, and list it; never reword. A factual slip is flagged, not silently
  corrected.
- **Firm: an author's build note in the source is an instruction, not content.** Carry it out on that
  slide; its text never reaches the slide or the handout.
- **You own layout and clicks**, and may split or merge slides to serve them; list every split and merge
  so the author can veto.
- Talk about slides as the audience sees them: two source slides that behave as one slide in two states
  are one slide.

## What a didactic slide does

### Opening and clicks

1. **It opens on its lead-in**: title, sub-title, and the one line or object the speaker starts from.
   Everything else waits, because a slide that opens full is read, not listened to. **Firm:** nor does a
   slide open on a bare title; the lead line, the figure or the first bullet is there, and clicks count
   from that.
2. **One click, one step of the argument.** The usual order: the object or claim, the formal statement,
   the interpretation, the example, the code, then any box (caveat, summary, notation). Where a slide
   builds an argument, split finer than feels necessary: the object on its own before the bullets about
   it, code on its own click after the prose it implements.
3. **A click has to earn its place.** Does the speaker say something new on it? If they would just keep
   reading the list, it is not a step. Parallel points that are each a step arrive one per click, a
   sub-bullet with its parent. No clicks on learning objectives, a recap, checklist or reference slide, a
   closing list of takeaways, a short opening list, a table read as a whole, a figure that is one
   statement, or a caption.
4. **Text builds by adding** (default, not a hard rule). Earlier steps stay visible while the next
   arrives, so the argument grows on the slide and can be re-read. Replace text when the slide is full,
   and then as a group. One line per figure frame, swapped on every click, feels frenetic: several frames
   can share a line or advance with no new text. A replace is right where the earlier line really is
   superseded.

### Figures

5. **The figure is the main thing** (default: when in doubt, draw one and offer alternatives; the author
   can delete). Give it the room. When text or code gets shorter, re-flow so the figure grows; measure
   rather than guess.
6. **The picture changes on the click that changes the idea.** When a list walks through the parts of a
   diagram, each click highlights that part and greys the rest. When a concept transforms what a plot
   shows (pre-activation to activation), the transformed plot replaces it in place. Before asking for new
   art, look for what exists: step or focus variants from the figure's script, or a multi-panel figure
   masked into frames.
7. **A build ends on the whole figure**, in full colour, on the slide's closing line - unless the slide's
   point is the highlighted part, or the next slide shows the whole figure again.
8. **One persistent figure beats the same figure three times.** When several bullets or slides discuss
   parts of one diagram, pin it and move the highlight; the text beside it is replaced group by group as
   it fills the space. Size the pin for the fullest slide of the sequence and say what that costs the
   figure. A small reminder copy of an earlier figure on a later slide is welcome.
9. **Animations play on arrival**; pausing one on the frame that shows the whole thing is not one of the
   slide's clicks.

### Nothing on screen moves (firm)

A build should read as one picture gaining parts; a figure that jumps reads as sloppy. This is the fault
that recurs most, so check it state by state.

- Frames of a build share the canvas of the finished figure and replace each other on the same spot.
- A caption comes with its picture, never on a click of its own. On a build it arrives with the last
  frame, and its space is reserved from the start.
- Text that grows beside or under a figure must not push it: top-align the columns or pin the figure's
  height, and fix the space above it. Flexible gaps and vertical centring re-centre the slide every time
  a line arrives.
- A figure carried onto the next slide sits on the same pixels there, so the change of slide reads as a
  click.
- Sides stay put across a sequence: what was on the left stays on the left.

### Layout and space

10. **Firm: text is one size.** Never scale it to fit, up or down (exception: a box the author asks to be
    smaller). **Firm: nothing overflows or scrolls.** Fix by layout - columns, a smaller or side-by-side
    picture, a tighter list; if layout cannot do it, propose a split rather than cram.
11. **Use the space, in chunks.** Neither huddled at the top with the bottom half empty, nor stretched to
    fill. Lines that belong together sit tight, a fixed space separates chunks, the figure takes the spare
    room. Pictures flex; text does not. Uneven vertical spacing gets noticed: compare click-by-click lists
    with ordinary ones.
12. **Slides read left to right** (default): text left, figure right, though a one-line lead-in or a very
    wide figure may stay stacked. A statement sits next to what it describes: a label above its own
    figure, a formula above the diagram it names, the one-line reading directly under the figure.
13. **Boxes sit at the bottom and arrive last** (default, not a hard rule): a note or the layout can put
    a box beside the one figure it belongs to.
14. **Chains read downwards** ("a → b → c" becomes a short vertical sequence when it is the slide's
    subject), and **the punchline leads**: in a takeaway line the bold phrase comes first.

### Code

15. **Code on a slide is for reading aloud**: short, after the figure it implements, one name for one
    thing across the session, comments aligned and never restating the line, every line inside its box. An
    argument is named by keyword when it is new or under discussion on that slide.
16. **Code builds in place**: a block that extends the previous one replaces it so the shared lines stay
    where they were, each block on its own click.

### Hierarchy and session structure

17. **A topic that runs over several slides keeps its title**, and each slide gets a sub-title naming its
    one idea. Propose a missing sub-title; do not invent it on the slide.
18. **Fewer, fuller slides** (default). Split when the figure changes; replace in place when only the
    words do. Slide count is not a goal in either direction.
19. **Cut what repeats**: a recap of what was just built, a second copy of code, a "try it" that restates
    the slide before. Do not add these, and flag the ones you find rather than giving them clicks. Content
    goes because it is duplicated or off scope, never to hit a number.
20. **One session, one clear idea** (default), so a student can file each idea under one session. A shape
    that has worked: the problem, the big picture, the unpacking, the whole model, its limits. Within a
    topic, intuition first, then shapes and formal detail; follow the logic of an idea, not the order it
    was discovered in. When a session feels too big, first move duplicated material to where it is used,
    or into the handout. Short sessions are fine; zigzagging between topics is not.
21. **A long part gets breathers** (default): a divider card carrying only the sub-topic's name at each new
    beat, for every beat of a part or for none. Never cut one to save a slide.
22. **A bridge gets its own beat.** A closing line that sets up the next part can stand alone, centred; a
    stray one-liner that only finishes a thought folds into the previous slide's last click (unsure: fold
    it and flag it). A session ends on purpose: the answer to its question, or a bridge to the next.

## The handout layer

Where the deck has a handout or self-study notes, each layer has one job and nothing essential lives in
two:

- **Slide**: intuition and visuals; one idea; it states what.
- **Clicks**: the unpacking of that idea in the room.
- **Explanation under each slide**: detail, structure and formalism, so that a reader who was not there
  needs no lecturer. Intuition first, then precision; why, not only what.
- **Fold, collapsed, directly under the slide it deepens**: whatever would break the flow - derivations,
  proofs, history, side topics. Never needed to follow the session.

Defaults (the house style is in `references/handout-style.md`): err on concision, because a handout that
tries to be comprehensive bloats and stops being used; write it to stand alone, without stage language and
with few pointers elsewhere. A pass over the handout does not touch slide text, and a pass over the slides
leaves explanations and folds byte for byte.

## Procedure for a session

1. **Read first**: the project's rules, the whole session, the author's notes, a finished session. Keep a
   copy of the source as it was, outside the repo. Note what earlier conversions broke, since this is the
   moment to repair it: slide content stranded in a fold, stray markup, a broken table, an empty slide.
2. **Walk the session once and decide each slide**: its one idea, what is on screen when it opens, the
   steps, which figure, whether the figure can change with the steps. Note splits, merges and missing
   sub-titles. No planning files in the repo.
3. **Build in the source**, slide by slide. For a big pass, a small script that rewrites slide bodies from
   the backup keeps it repeatable.
4. **Make the frames**: stills, masks and highlight variants from the existing figure or its script, all
   on one canvas.
5. **Render and look at every click** (next section). Fix and repeat until each slide holds up in every
   state.
6. **Report.** Do not commit, publish, or update a downstream copy unless asked.

## Verify by looking

Layout can only be judged on the rendered slide. Use the project's check scripts if it has them; otherwise
the reference file has a short script that screenshots every click state.

- **Every changed slide, in every click state**: the only way to see a figure that jumps, a label that
  wraps, a slide that opens empty or a build that ends on the wrong frame.
- **Position, state by state**, for every build, replace, or figure carried across slides.
- **Overflow** in the tallest state, and code lines running past their box, which a height check misses.
- **Picture sizes** before and after adding content: where pictures shrink to make room, a slide can pass
  the overflow check with figures that have become tiny.
- **The whole session** in final states, for spacing and consistency.
- **The handout**, for slides with frames or replacement: it shows the finished figure once.
- **Words**: check by script that every line of the author's slide text survives; list the exceptions.

## What to bring to the author

Decide alone, and list: layout, click order, figure placement and size, spacing, splits and merges,
obvious typos.

Bring to the author:

- **Wording** - a garbled lead-in, a missing sub-title, a factual slip: a suggestion, with the slide left
  as written.
- **A question in a note** ("could this be bigger?") is a request for advice: answer with a
  recommendation, trying the layout if that is what it takes.
- **A note offering alternatives** is asking to see them: build the one you recommend and render the
  other as a mock-up, so the choice is between two pictures.
- **A note you cannot read, or one that is unfinished or contradictory**: leave the slide as it was and
  quote the note. Text that looks mid-edit is not carried.
- **A request the slide cannot hold**: still try - tighten spacing, then shorten the box, then shrink the
  figure. Stop when the figure becomes hard to read, give the numbers and offer the split.
- **Anything that costs the figure**: state the trade with numbers, with your recommendation applied.
- **Structure**: splitting a session, cutting content, moving a topic between sessions.

## Report

Lead with the state: slides changed, overflow count, where to look. Then, briefly:

- slides that changed materially, one line each on what the audience now sees;
- splits and merges; typos fixed;
- questions from notes, each with the answer;
- left as written but worth a look;
- which click sequences were checked state by state, which were not, and what was not done and why.
