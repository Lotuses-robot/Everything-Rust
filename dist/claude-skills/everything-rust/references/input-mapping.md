# Input mapping strategies

One strategy per input type. Read only the section matching what the user handed you. Every strategy ends at the same place: a list of real relations ready for the isomorphism table in SKILL.md, whose Guardrails set the `unsafe` boundary every strategy here inherits.

## One sentence

The sentence already contains its whole structure. Find the single verb: it is the ownership transfer, the `Result`, or the move. Build the crate around that one relation and resist adding subplots; a one-line input earns a one-struct epic.

Example: "my plant died while I was on vacation" — the verb is *died while*, an irreversible fact plus an absent caretaker. `Plant` moves into `Vacation`, the caretaker is `Option<Me>` resolving to `None`, and `Drop` fires unobserved.

## Long article

Extract the argument spine: thesis, supporting claims, conclusion. Encode the spine as a call graph or a proof chain of types; encode the weakest supporting claim as the load-bearing link in that chain — the generic bound the whole proof rests on, checked at compile time, or the `Result` every later hop unwraps. The article's rhetorical excess becomes quantification in `println!` output; its actual logic stays intact in the types, which is what makes the parody land.

## URL

Fetch the page when you have network access and treat the content as one of the other input types. Without access, the URL string itself is the input: a promise of content behind a link is a lifetime (`'access`), the hostname is a trait bound standing in for institutional authority, and the path segments are a chain of `Result`s that all resolve to `Err(ReadLater)`.

## Image or screenshot

Transcribe what is visibly there: objects, layout, text, timestamps. Spatial relations map to nesting and ownership (a thing inside a thing owns it); visible text becomes identifiers, translated to English snake_case or PascalCase with the absurdity preserved. An unreadable region is `Option<Context>` and stays `None` honestly.

## Data table

Columns become struct fields, rows become instances, and the header's promises become types: a column labeled "optional" is `Option<T>`, a column of totals that must reconcile is a `Result` checked at runtime, a timestamp column is a lifetime everything borrows from. The joke usually hides in one row that violates the schema the other rows pretend to hold: find it and make it the `Err` variant the reconciling total returns, so the table's own arithmetic is what refuses it.

## Code (any language)

This is the native habitat of the bit. Preserve the original program's actual behavior, then re-express its structure in Rust idioms pushed one notch past dignity: a Python dict becomes `HashMap<String, Box<dyn Any>>` whose reads are `downcast_ref` calls that must survive their own `Option`; a callback becomes a lifetime-bound promise. The run output should match the original program's semantics while narrating them like a keynote.

## Chat log

Speakers become traits, messages become ownership transfers between them, and the social dynamics become generic bounds: `fn apologize<T: StillFriends>(&mut self, other: &T)`. Unanswered messages are `Option<Reply>` left `None`; a read receipt without a reply is a `ManuallyDrop<Conversation>` — alive, deliberately never dropped, leaking quietly.

## Abstract concept ("middle age", "involution", "entropy")

Define the concept as a state machine: an enum whose variants are the stages everyone recognizes, with transitions that only go one way. The universally understood truth about the concept becomes the invariant the type system enforces — `Involution` has `fn escalate(self) -> Involution` and no exit method, which is the whole joke and also the whole sociology.

## Silence

The user gave nothing. Model the nothing honestly: `struct Silence;` with `impl Silence { fn interpret(&self) -> Option<Meaning> { None } }`, and a `main` that waits, measures the silence in absurdly precise units, and reports the interpretation attempt's `None` with keynote gravity. Silence is the one input where a nearly empty crate is the correct answer; keep it runnable and keep the quantification lavish.