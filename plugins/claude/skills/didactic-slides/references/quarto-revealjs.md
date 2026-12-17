# Plain Quarto/revealjs techniques

Ways to get the outcomes in `SKILL.md` with nothing but Quarto and revealjs. If the project's theme has a
helper for one of these, use the helper. Copy the shape, not the content.

Contents: clicks · one bullet per click · text left, figure right · a figure that builds · caption ·
code that builds · spacing and a box at the bottom · nested lists and tables · deck-only and handout-only ·
titles · traps · looking at every click state

## Clicks

`::: {.fragment fragment-index=1}` puts a block on click 1. Blocks that share an index arrive together; a
block with no fragment is there when the slide opens. Number explicitly whenever text and a figure must
change on the same click.

A hidden fragment still takes up its space, so in a plain deck a block that appears pushes nothing.
Things move when something collapses instead (a theme's replace helper, `display: none`), when stacked
frames differ in size, or when the slide is vertically centred (`center: true`) or spaced with flexible
gaps. Keep `center: false`.

## One bullet per click

```markdown
::: {.fragment fragment-index=1}
- How does data move through the network?
:::

::: {.fragment fragment-index=2}
- How do neurons become layers?
:::
```

`::: {.incremental}` around a list does the same without explicit indices. Sub-bullets stay inside their
parent's block. Separate one-item lists can sit further apart than an ordinary list: compare the two on
screen.

## Text left, figure right

```markdown
:::: {.columns}

::: {.column width="55%"}
Lead-in sentence, visible when the slide opens.

::: {.fragment fragment-index=1}
The step that the figure illustrates.
:::
:::

::: {.column width="45%"}
![](figure.png){fig-alt="..." height="300px"}
:::

::::
```

Choose widths per slide: wide enough for the longest code line or to remove an orphan word, the rest to
the figure. Quarto columns do not nest; for a picture beside its text inside a column use a flex row
(`::: {style="display:flex; gap:1em"}` with two child divs).

## A figure that builds, or highlights the step being talked about

Frames stacked on one spot with `.r-stack`. Every frame has the same canvas and the same pinned height.

```markdown
::: {.content-visible when-format="revealjs"}
::: {.r-stack}

::: {.fragment .fade-out fragment-index=1}
![](step-0.png){fig-alt="..." height="300px"}
:::

::: {.fragment .fade-in-then-out fragment-index=1}
![](step-1.png){fig-alt="..." height="300px"}
:::

::: {.fragment fragment-index=2}
![](full.png){fig-alt="..." height="300px"}
:::

:::
:::

::: {.content-hidden when-format="revealjs"}
![](full.png){fig-alt="..."}
:::
```

The first frame is on the slide when it opens and leaves on click 1; each middle frame shows for one
click; the last stays. The two conditional blocks make the handout show the finished figure once. Give
the bullets the same indices as the frames they describe.

Frames come from the figure's own script where it can write step or focus variants; otherwise mask or
grey regions of the finished image with a few lines of Pillow, saving every frame at the original size.
Crop all frames to one common box: a picture with wide white margins looks smaller than its box.

## A caption that does not move the figure

Its own fragment under the stack, with the index of the last frame. Its space is there from the start. A
caption written inside the last frame makes that frame taller than the others, and the figure jumps.

```markdown
::: {.fragment fragment-index=2}
What the finished figure shows.
:::
```

A figure that is not built takes its caption with no fragment.

## Code that builds

The longer block replaces the shorter one, and the lines they share stay where they were. `.r-stack`
centres its children, so pin them to the top with `margin:0`; the stack is as tall as the longest block,
which reserves the final height.

````markdown
::: {.r-stack}

::: {.fragment .fade-out fragment-index=1 style="margin:0"}
```python
z = x @ w + b            # weighted sum
h = torch.sigmoid(z)     # activation
```
:::

::: {.fragment fragment-index=1 style="margin:0"}
```python
z = x @ w + b            # weighted sum
h = torch.sigmoid(z)     # activation

x = torch.randn(10, 15)  # 10 obs, d = 15 features
```
:::

:::
````

The same stack replaces one group of text by the next. Decide per case whether the handout should show
every stage (a question and its answer) or only the last (stages of one code block).

## Spacing, and a box at the bottom

- Fixed space between chunks: `<div style="height:0.8em"></div>`.
- A box pinned to the bottom, last click:

```markdown
::: {.absolute bottom=20 left=0 right=0}
::: {.fragment fragment-index=4}
::: {.callout-note title="NB"}
The caveat, last and at the bottom.
:::
:::
:::
```

An absolutely placed block cannot push anything, and nothing reserves room for it: check that it does not
cover the content above.

## Nested lists and tables, item by item

Fenced divs cannot split a nested list or a pipe table across clicks. Write raw HTML:

````markdown
```{=html}
<table>
<thead><tr><th>Step</th><th>Dense unit</th><th>Conv unit</th></tr></thead>
<tbody>
<tr><td>Weighted sum</td><td>over <em>all</em> inputs</td><td>over <em>one window</em></td></tr>
<tr class="fragment" data-fragment-index="1"><td>Add bias</td><td>one per unit</td><td>one per kernel</td></tr>
</tbody>
</table>
```
````

For a list, `<li class="fragment" data-fragment-index="N">`. The same form gives two bullets that sit as
close as an ordinary list while arriving on different clicks. Inside raw HTML, emphasis is `<em>` and
`<strong>`, and maths goes between `\(` and `\)`.

## Deck-only and handout-only

`::: {.content-visible when-format="revealjs"}` shows a block only on the slide (a divider card, a
reminder copy of an earlier figure, the frames of a build); `content-hidden when-format="revealjs"` only
in the handout (explanation text, a fold, a longer derivation). A fold is a collapsed callout:
`::: {.callout-note collapse="true" title="Go deeper: ..."}`. Projects often wrap these in their own
classes or filters; look before adding new ones.

## Titles

```markdown
## From neurons to a layer

### Width: how many neurons?
```

The `##` repeats on every slide of the sequence; the `###` changes. A sub-title that arrives on a click
takes the class on its own line: `### Title {.fragment fragment-index=1}`.

## Traps

- **A heading inside a wrapper div** can become a nested slide and break the deck. Put classes on the
  heading line itself.
- **Auto-stretch**: Quarto stretches a lone image to fill the slide, which changes its size when anything
  else is added. Pin a height, or add `.nostretch`.
- **Do not fix overflow with** `.smaller`, `.scrollable` or `r-fit-text`: text stays one size and nothing
  scrolls.
- **A theme that fits pictures automatically** scales every picture on a slide by one factor: a small
  reminder picture shrinks with the main one, two pictures meant to be equal come out unequal, and a
  `width=` may be overridden. Find the theme's way to opt a picture out and pin it.
- **Two tall pictures in half-width columns** are limited by the column, not their height, and come out
  small. Say so, or stack them.
- **Two pictures meant to sit level** in neighbouring columns need label blocks of equal height above
  them.
- **Side-by-side code columns** hold far fewer characters than a full-width block. A long trailing
  comment can move to its own line above the code; mention it in the report.
- **Bulk find-and-replace of a pinned height** hits every picture that shares the number. Replace within
  the slide, then diff for strays.
- **Every code block needs its language**, or it is not coloured.
- **A handout opened as a local file** may lose features that load by script; view it over HTTP.

## Looking at every click state

If the project has no check script, this one writes a screenshot per click state and lists states that run
past the bottom of the slide. It needs a rendered deck and Playwright
(`uv run --with playwright python click_states.py DECK.html OUT_DIR [SLIDE ...]`).

```python
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

deck, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
wanted = {int(n) for n in sys.argv[3:]}  # 1-based slide numbers; none = all
out.mkdir(parents=True, exist_ok=True)

LAST = """i => Math.max(-1, ...[...Reveal.getSlides()[i].querySelectorAll('.fragment')]
            .map(f => +f.dataset.fragmentIndex))"""
GOTO = "([i, f]) => { const x = Reveal.getIndices(Reveal.getSlides()[i]); Reveal.slide(x.h, x.v, f); }"
OVER = "i => Reveal.getSlides()[i].scrollHeight - Reveal.getConfig().height"

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome")  # drop channel= to use Playwright's own Chromium
    page = browser.new_page()
    page.goto(deck.as_uri())
    page.wait_for_function("window.Reveal && Reveal.isReady()")
    width, height = page.evaluate("[Reveal.getConfig().width, Reveal.getConfig().height]")
    page.set_viewport_size({"width": width, "height": height})  # one screen px per slide px
    for i in range(page.evaluate("Reveal.getSlides().length")):
        if wanted and i + 1 not in wanted:
            continue
        for f in range(-1, page.evaluate(LAST, i) + 1):  # -1 = as the slide opens
            page.evaluate(GOTO, [i, f])
            page.wait_for_timeout(400)  # let the transition finish
            page.screenshot(path=out / f"{i + 1:03d}-{f + 1:02d}.png")
            if (over := page.evaluate(OVER, i)) > 0:
                print(f"slide {i + 1}, click {f + 1}: {over}px past the bottom")
    browser.close()
```

Read the states of one slide side by side. To compare a figure's position exactly, read its box in each
state (`getBoundingClientRect()` of the `img`, divided by `Reveal.getScale()`) and check that the numbers
do not change. The overflow figure is rough: an absolutely placed block is not counted, and a code line
that runs past the right edge of its box needs its own look.
