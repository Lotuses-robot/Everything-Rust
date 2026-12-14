# Fruity release notes

The second output genre: an Apple-keynote product announcement for the absurd crate, delivered with total sincerity. The gap between the voice and the product is the joke; the voice never breaks character.

## Voice rules

- Short sentences. Periods do the work commas would do elsewhere.
- Heavy whitespace: one thought per line, blank lines between beats, like slide transitions.
- Restrained adjectives pushed into affectation: "profound", "unprecedented", "our most personal release yet".
- Present the artifact as genuinely shipped technology. No winking, no "just kidding" — the debunk beat below is the only permitted crack, and it stays in character too.
- Match the user's input language, whatever it is. The voice survives translation.

## Structure

1. **Product reveal.** Name the crate or its central type as a product line. "Introducing `Ownership`." / "全新 `Ownership`。"
2. **Capability beats.** Two or three lines, each a single claim in keynote cadence. "One goodbye. Effective forever." / "一次告别。永久生效。"
3. **The boast.** One real, checkable performance or capability claim about the crate: zero dependencies, zero-cost moves, zero `unsafe`, compile-time enforcement, a measured runtime. Each one must hold for the code you actually shipped, counted in that crate: a crate carrying an `unsafe` block boasts something else and names the block in the debunk beat.
4. **The debunk.** Immediately after the boast, one self-deflating line puncturing the qualitative-leap superstition — the rewrite changes the guarantees, never the substance. "We did not invent loss. We made it zero-cost." / "我们没有发明失去。我们只是让它零成本。"
5. **Availability.** A deadpan ship line: "Available today. Everywhere Rust compiles. Regret sold separately."

The boast-then-debunk pair is mandatory and adjacent: a boast without its debunk reads as sincere marketing, and the genre collapses.

## Full example

> 全新 `Ownership`。
>
> 一次告别。永久生效。
>
> 移动语义。零成本抽象。告别在编译期完成，运行时开销为零。
>
> 我们没有发明失去。我们只是让它零成本。
>
> 今日发布。凡 Rust 可编译之处，皆可失去。