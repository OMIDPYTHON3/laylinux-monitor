# Sensor Registry

Stable IDs (discover all at runtime: `amo-monitor --sensors --json`):

cpu.usage, cpu.temperature, cpu.power, cpu.frequency, cpu.voltage,
cpu.pl1, cpu.pl2, cpu.cores, cpu.core<N>.usage
gpu.usage, gpu.temperature, gpu.hotspot, gpu.power, gpu.frequency,
gpu.vram.used, gpu.vram.total, gpu.fan (per-device: gpu<N>.*)
ram.usage, ram.total, ram.used, ram.free, ram.available, ram.cached,
ram.buffers, ram.swap.total, ram.swap.used
disk.read, disk.write, disk.iops, disk.temperature, disk.health
network.download, network.upload, network.total.rx, network.total.tx,
network.ping, network.packet_loss
battery.level, battery.voltage, battery.power
fan.rpm, temperature.max, power.total, system.uptime, system.load1
hwmon.<N> — every raw hwmon/thermal sensor, dynamically discovered

Every entry: id, name, device_id, value, unit, available, timestamp,
source. Unavailable = value null + available false. Units: percent,
celsius, watt, megahertz, volt, bytes, bytes_per_second, rpm,
milliseconds, seconds, count, operations_per_second.
