# Build

```sh
cargo build --release          # binary: target/release/amo-monitor
cargo test --release           # unit tests
python3 python/tests/test_sdk.py
```

Targets: Linux x86_64 (amd64) and aarch64 (arm64); CI builds and tests
both. Only dependency: serde_json. Optional hardware tools are probed at
runtime (nvidia-smi) and never required to compile or run.
