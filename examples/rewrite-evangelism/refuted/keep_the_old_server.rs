use crate::{AdventFaction, WorkingJavaServer};

pub fn keep_the_old_server(server: WorkingJavaServer) -> WorkingJavaServer {
    let masterpiece = match AdventFaction::rewrite(server) {
        Ok(masterpiece) => masterpiece,
        Err(server_that_still_works) => return server_that_still_works,
    };
    let _ = masterpiece;
    server
}