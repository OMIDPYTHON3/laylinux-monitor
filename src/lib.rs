//! AMO Backend — hardware detection & monitoring for other applications.
//!
//! Two ways to consume it:
//! 1. **As a Rust library**: `let mut e = amo_backend::Engine::new();
//!    let snap = e.snapshot_value();`
//! 2. **As a daemon**: run `amo-backend` and call the REST/SSE API
//!    (see README.md / docs/openapi.json).
//!
//! Data comes from procfs/sysfs/hwmon directly. Unavailable sensors are
//! `null` with the section present — values are never fabricated.

pub mod engine;
pub mod registry;
pub use engine::{services_value, system_value, Engine, VERSION};
