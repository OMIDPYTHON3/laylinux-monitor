# Hardware Support

Sources: procfs (/proc/stat, meminfo, diskstats, net/dev, per-process),
sysfs (cpufreq, powercap RAPL PL1/PL2, drm/amdgpu gpu_busy_percent +
VRAM, power_supply battery, thermal zones), hwmon (temperature, fan,
power, voltage), nvidia-smi when present (usage/temp/power/VRAM/fan/
driver). Intel/AMD CPU, NVIDIA/AMD/Intel GPU, NVMe/SATA disks, wired/
Wi-Fi interfaces, batteries, fans.

Known limitations, stated honestly:
- Disk temperature/health (SMART/NVMe) need privileged device access and
  are reported unavailable rather than guessed.
- GPU hotspot/fan RPM appear only when hwmon exposes them.
- Per-process network/GPU usage is not exposed by the kernel without
  eBPF/vendor tooling; process CPU/RAM/disk I/O are real.
- Ping uses the system ping utility against the configured host.
- ARM64 works the same; no discrete GPU is assumed.
