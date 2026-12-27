// AMO Monitor IPC client in Go — newline-delimited JSON over Unix socket.
// Run: amo-monitor --daemon --socket /tmp/amo.sock &
//      go run examples/go_client.go /tmp/amo.sock
package main

import (
	"bufio"
	"encoding/json"
	"fmt"
	"net"
	"os"
)

func main() {
	path := "/run/amo-monitor/monitor.sock"
	if len(os.Args) > 1 {
		path = os.Args[1]
	}
	conn, err := net.Dial("unix", path)
	if err != nil {
		fmt.Println("connect failed (is amo-monitor --daemon running?):", err)
		os.Exit(1)
	}
	defer conn.Close()

	req := map[string]any{
		"action":  "get",
		"metrics": []string{"cpu.usage", "cpu.temperature", "gpu.usage", "ram.usage"},
	}
	data, _ := json.Marshal(req)
	conn.Write(append(data, '\n'))

	line, err := bufio.NewReader(conn).ReadBytes('\n')
	if err != nil {
		fmt.Println("read failed:", err)
		os.Exit(1)
	}
	var resp struct {
		Timestamp int64              `json:"timestamp"`
		Sensors   map[string]*float64 `json:"sensors"`
	}
	if err := json.Unmarshal(line, &resp); err != nil {
		fmt.Println("decode failed:", err)
		os.Exit(1)
	}
	for id, value := range resp.Sensors {
		if value == nil {
			fmt.Printf("%s: unavailable\n", id)
		} else {
			fmt.Printf("%s: %.2f\n", id, *value)
		}
	}
}
