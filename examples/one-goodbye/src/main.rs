use std::mem::ManuallyDrop;

struct Us<'promise> {
    promise: &'promise str,
    years: u32,
}

struct Goodbye {
    years: u32,
    effective: bool,
}

impl<'promise> Us<'promise> {
    fn say_goodbye(self) -> Goodbye {
        Goodbye {
            years: self.years,
            effective: true,
        }
    }
}

struct TheChatWeNeverDeleted {
    unread_count: u32,
}

struct Grief {
    weight_kg: f64,
}

impl Grief {
    fn zero_cost() -> Self {
        Grief { weight_kg: 21.0 }
    }
}

#[cfg(any())]
mod take_us_back {
    include!("../refuted/take_us_back.rs");
}

fn main() {
    let promise = "until the heat death of the universe";
    let us = Us {
        promise,
        years: 7,
    };

    println!("A promise was annotated with a lifetime of: {}.", us.promise);
    println!("The compiler checked it. The compiler does not enforce it.");

    let goodbye = us.say_goodbye();

    println!(
        "Goodbye moved {} years out of scope. Effective: {}. Cost at runtime: 0 ns.",
        goodbye.years, goodbye.effective
    );
    println!("The binding `us` no longer compiles. This is the fastest loss ever shipped.");

    let chat = ManuallyDrop::new(TheChatWeNeverDeleted { unread_count: 0 });
    println!(
        "The chat is never dropped. {} unread messages leak quietly, forever.",
        chat.unread_count
    );

    let grief = Grief::zero_cost();
    println!(
        "Grief weighs {} kg. We did not invent loss. We made it zero-cost.",
        grief.weight_kg
    );
}