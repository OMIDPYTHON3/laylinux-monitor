//! Two ways for Rust apps to consume AMO Backend.
//!
//! 1. As a library (no daemon needed) — add to your Cargo.toml:
//!    amo-backend = { path = "backend" }
//!    then:
//!    let mut engine = amo_backend::Engine::new();
//!    let snap = engine.snapshot_value();
//!    println!("CPU {}%", snap["cpu"]["usage"]);
//!
//! 2. Over HTTP against the daemon (std only, run with:
//!    rustc examples/rust_client.rs -o /tmp/client && /tmp/client)

use std::io::{Read, Write};
use std::net::TcpStream;

fn main() {
    let mut stream = TcpStream::connect("127.0.0.1:9777")
        .expect("amo-backend daemon is not running");
    stream
        .write_all(b"GET /api/v1/snapshot HTTP/1.0\r\nHost: localhost\r\n\r\n")
        .unwrap();
    let mut resp = String::new();
    stream.read_to_string(&mut resp).unwrap();
    let body = resp.split("\r\n\r\n").nth(1).unwrap_or("");
    println!("{}", &body[..body.len().min(400)]);
}
