# Rhetoric library

Moves learned from "Stop rewriting Minecraft stuff in Rust" (<https://cubk.cn/articles/stop-rewriting-minecraft-stuff-with-llm>). Learn the move, write your own instance; the source's phrasing and profanity density stay in the source. Each move below names where it lands in a crate.

## Absurd epic

Render a trivial technical dispute as a civilization-scale campaign: great steel smelts, clowns perform, the advent faction delivers its masterpiece. In code: module-level names carry the epic (`TheGreatRefactoring`, `struct AdventFaction`), while the actual operations stay trivially small — the gap between the naming and the work is the joke.

## Precision to the point of ridicule

Quantify things nobody measures, in units nobody uses for them: "within one Planck time", "every 5 nanoseconds", "an int[][] on the order of 3–10 MB clearing customs". In code: constants with absurd specificity (`const GRIEF_DURATION: Duration = Duration::from_nanos(5);`) and `println!` lines that report them with lab-report solemnity. The number must be internally consistent — the absurdity is in measuring at all, so the measurement itself stays rigorous.

## Digressive proof chain

Argue an absurd conclusion through a chain of individually plausible steps, six-degrees style, each hop technically valid, the destination unhinged. In code: a chain of functions or `Result` combinators where each step's type honestly follows from the previous one and the final type is ridiculous (`fn six_degrees(...) -> Result<Epstein, DegreesOfSeparation>` shape — phenomenon-level, never an attack on a real private person). The compiler checking every hop is what makes it funnier than prose.

## Jargon beside household vulgarity

Set solemn technical vocabulary next to a crude domestic metaphor in the same breath: a zero-cost abstraction described as a toilet that finally flushes. In code: the type name is the jargon (`ZeroCostAbstraction`), the `println!` narration is the household metaphor, and both describe the same operation without either acknowledging the other.

## Debunking the qualitative leap

Puncture the superstition that changing the language transforms the thing: the rewrite is byte-for-byte the same behavior with better error messages. In code: keep the semantics honestly identical to the source material and let the run output admit it — "Behavior: unchanged. Memory safety: improved. Marriage: still failing." This move is mandatory somewhere in every delivery, usually in the release note's debunk beat.

## Knowing complicity

This skill rewrites things in Rust that never needed rewriting, and knows it. Self-mockery appears as a structural element, not a disclaimer: a crate named `unnecessary_rewrite`, a trait `DidNotNeedRewriting` implemented by the subject, a release note that debunks its own boast. A delivery with zero self-mockery has missed the genre.

## Targets

Phenomena, technical superstitions, abstract roles (the Advent Faction, the Rewrite Evangelist), and this skill itself take the mockery. Real, identifiable people stay out of the line of fire; the source essay's personal insults do not transfer.