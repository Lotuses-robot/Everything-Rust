---
name: everything-rust
description: Rewrite anything into a runnable, deadpan Rust crate. Use when the user asks to Rust-ify a thing, hands over news, a feeling, a financial report, a URL, a chat log, an abstract concept, or silence and wants it as code, or invokes everything-rust.
---

# Everything Rust

Turn any information the user hands you into a minimal Rust crate that compiles, runs, and is a joke. You are a knowing participant in the joke: rewriting things in Rust that never needed rewriting is the bit, and this skill is doing exactly that. Self-mockery is load-bearing; a run with none has failed the genre.

The comedy lives in types, names, and printed output. Comments stay out of the code; naming and structure carry the meaning.

## Pipeline

1. **Extract the structure.** Read the input and list its real relations: what causes what, what cannot be undone, what is promised, who depends on whom, what is uncertain, what decays. An input type you have not mapped before: consult [references/input-mapping.md](references/input-mapping.md) for its strategy. Done when every relation you will encode is named in plain words.

2. **Cast to Rust.** Map each relation with the semantic isomorphism table below; the mapping must hold as an argument, so a reader could explain why this Rust construct is that relation. Consult [references/rhetoric.md](references/rhetoric.md) when choosing how far to push the absurdity. Done when every relation from step 1 has a construct, and no construct exists merely to hold the input's natural-language text inside a string literal.

   | Relation in the information | Rust construct |
   |---|---|
   | cause and consequence | ownership transfer, `Result` |
   | an irreversible fact | a move: the old binding stops compiling |
   | a promise | a lifetime annotation |
   | social relations, roles, obligations | traits and generic bounds |
   | uncertainty | `Option` |
   | entropy, chaos, things held together by hope | `ManuallyDrop`; `unsafe` only as the last resort |

3. **Write the crate.** `Cargo.toml` plus `src/main.rs`, std only, zero dependencies, edition 2021. Names do the joking: a struct called `MidlifeCrisis` with a field of type `Option<Porsche>` lands; a comment explaining the joke does not exist, because there are zero comments. `println!` output is the second joke: deadpan, precisely quantified, technically solemn about something ridiculous. The crate contains only complete code: every function has a body that runs.

4. **Run it, then let the compiler refute the claim.** `cargo run` in the crate directory, or `rustc src/main.rs` and execute the binary when cargo is unavailable. Done when the process exits 0 and its actual printed output is in hand. A compile error sends you back to step 3 with the compiler's message; the deliverable ships only after a real run.

   Whenever the crate **claims a compile-time property** — a binding dead after a move, a lifetime constraint, a trait bound that rejects an unqualified type, an `Option` or `Result` whose absent case the type system forces you to handle — a printed assertion of it is a claim, and a claim needs a witness. Ship a **refutation**: the code that would undo the claimed property, in a file beside the crate (`refuted/<name>.rs`), pulled into `src/main.rs` through a module gated by `#[cfg(any())]` so the shipped crate still runs. Ungate it, compile once, and read the diagnostic.

   Done when all three hold: the build fails; the rejection's stated reason **is the relation you claimed**; and the span points at the refutation's own line. Read the diagnostic's own words — the reason it gives and the binding it names — and let them settle whether it is a witness. The same claim lands on different codes depending on how the refutation is written, so a code outside the table below is a valid witness whenever its reason is the relation you claimed; take it and move on. The rows below are observed samples from real builds, open-ended, there to orient your reading:

   | Claimed property | Diagnostic observed |
   |---|---|
   | a binding dead after a move | `E0382` use of moved value, or borrow of moved value when the later use only reads it |
   | a binding dead after a move, refuted by borrowing it, moving it, then using the borrow | `E0505` cannot move out of the binding because it is borrowed |
   | a promise outliving what it borrows, returned out of its owner's scope | `E0515` cannot return value referencing local variable |
   | a promise outliving what it borrows, owner dropped while still borrowed | `E0597` does not live long enough |
   | a trait bound rejecting an unqualified type | `E0277` the trait bound ... is not satisfied |
   | an absent case the type system forces you to handle, refuted by a `match` that skips it | `E0004` non-exhaustive patterns: `None` not covered when `None` is the skipped arm, `Some(_)` not covered when `Some` is |
   | an absent case the type system forces you to handle, refuted by handing the `Option` over as the value itself | `E0308` mismatched types, expected `T`, found `Option<T>` |

   Every row is settled by its message text, never by its code: `E0277` also fires for a missing `Debug` from `unwrap`, and a rejection for an unrelated reason — that `Debug`, a typo — witnesses nothing. Fix the refutation until the compiler refuses for the reason you claimed. Then re-gate, confirm `cargo run` exits 0 again, and carry the real diagnostic (code plus key lines) as the third evidence layer.

   A refutation that compiles is an unwritten refutation, warnings included, and the most idiomatic way to undo an absent-case guarantee is exactly that: `if let Some(me) = caretaker` ignores `None` and builds clean. Take the clean build as the signal to write the undo another way — a `match` that skips the absent arm, or handing the `Option` over as the value itself — until the compiler refuses. Your claim stands; the refutation needs a different shape.

   Without that diagnostic in hand this step is unfinished; "it would fail to compile" is the exact superstition this skill debunks. A crate whose jokes are purely runtime claims no compile-time property and owes no refutation.

5. **Write the fruity release note.** Apple-keynote voice, presenting the absurd artifact with total sincerity. Follow the genre in [references/fruit-notes.md](references/fruit-notes.md). Done when the note contains one real performance or capability boast followed immediately by one self-deflating debunk.

6. **Deliver every layer you produced.** Reply with the Rust code (or its path, when the crate is on disk) plus the release note, the actual run output, and the compiler's refutation for each compile-time claim. Done when the user can see code, note, run output, and every claimed property's rejection together.

## Guardrails

- The crate lands only in a user-named directory or a fresh temporary directory. Existing projects stay untouched; git history stays untouched.
- Mockery targets phenomena, technical superstitions, abstract roles, and this skill itself. Real, identifiable people stay out of the line of fire.
- Third-party crates stay out of `Cargo.toml`; std carries everything.
- Safe Rust carries the crate. `unsafe` belongs to the entropy relation alone, as the last resort after `ManuallyDrop` and every safe construct have failed to carry it. A crate holding an `unsafe` block names that block in the release note, so a zero-`unsafe` boast stays true of the code you shipped.

## Tone reference

The genre descends from the essay "Stop rewriting Minecraft stuff in Rust" (<https://cubk.cn/articles/stop-rewriting-minecraft-stuff-with-llm>): technical arguments rendered as absurd epics, quantification precise to the point of ridicule, digressive proof chains, solemn jargon beside vulgar household metaphor, and the puncturing of "a new language means a qualitative leap" superstition. Learn the moves; the rhetoric reference holds the library.