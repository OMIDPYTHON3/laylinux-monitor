# Architecture

```
          Hardware Sensors (procfs / sysfs / hwmon / nvidia-smi)
                             |
                   Rust Monitoring Engine  (src/engine.rs)
                             |
                    Sensor Registry        (src/registry.rs)
                             |
                      Shared Data Cache    (daemon sampler thread)
              +--------------+--------------+
              v              v              v
             CLI        Unix IPC       HTTP/WebSocket (optional, --web-on)
              |              |              |
           Scripts     Python SDK     External apps
                       Rust / C / Go
```

One engine, one registry, one cache. The daemon collects hardware data
once per interval; every client reads the cached snapshot, so N clients
never cause N hardware reads. HTTP is never mandatory and is off unless
`--web-on` is given. No GUI, no web frontend, no browser.
