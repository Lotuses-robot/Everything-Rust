use std::time::{Duration, Instant};

struct WorkingJavaServer {
    tick_history: Vec<u64>,
}

impl WorkingJavaServer {
    fn tick(&mut self, nanos: u64) {
        self.tick_history.push(nanos);
    }
}

struct AdventFaction;

struct Masterpiece {
    tick_history: Vec<u64>,
    rewrite_hours: u64,
}

impl AdventFaction {
    const PLANCK_TIMES_PER_REWRITE: u64 = 1_000_000_000;

    fn rewrite(server: WorkingJavaServer) -> Result<Masterpiece, WorkingJavaServer> {
        Ok(Masterpiece {
            tick_history: server.tick_history,
            rewrite_hours: Self::PLANCK_TIMES_PER_REWRITE / 1_000,
        })
    }
}

fn qualitative_leap(before: &[u64], after: &[u64]) -> Option<&'static str> {
    if before == after {
        None
    } else {
        Some("a new era")
    }
}

#[cfg(any())]
mod keep_the_old_server {
    include!("../refuted/keep_the_old_server.rs");
}

fn main() {
    let mut server = WorkingJavaServer {
        tick_history: Vec::new(),
    };
    for tick in 0..5 {
        server.tick(50_000_000 + tick);
    }
    let before = server.tick_history.clone();

    println!("The working server ticks every 50 ms. Nobody asked it to stop.");
    let start = Instant::now();
    let masterpiece = match AdventFaction::rewrite(server) {
        Ok(masterpiece) => masterpiece,
        Err(mut server_that_still_works) => {
            println!("The rewrite was refused. The server keeps working. Tragedy.");
            return server_that_still_works.tick(50_000_000);
        }
    };
    let elapsed: Duration = start.elapsed();

    println!(
        "The Advent Faction delivers its masterpiece in {:?}.",
        elapsed
    );
    println!(
        "Declared effort: {} Planck times, invoiced as {} hours. Actual behavior change: {:?}.",
        AdventFaction::PLANCK_TIMES_PER_REWRITE,
        masterpiece.rewrite_hours,
        qualitative_leap(&before, &masterpiece.tick_history)
    );
    println!(
        "Ticks survived the rewrite: {}. Ticks improved: 0.",
        masterpiece.tick_history.len()
    );
    println!("The int[][] cleared customs. It weighs 3-10 MB and speaks Java fluently.");
}