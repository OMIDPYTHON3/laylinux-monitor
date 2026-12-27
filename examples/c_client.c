/* AMO Monitor IPC client in C — newline-delimited JSON over Unix socket.
 * Build: gcc -O2 examples/c_client.c -o /tmp/amo-c-client
 * Run:   amo-monitor --daemon --socket /tmp/amo.sock &
 *        /tmp/amo-c-client /tmp/amo.sock
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>
#include <sys/un.h>
#include <unistd.h>

int main(int argc, char **argv) {
    const char *path = argc > 1 ? argv[1] : "/run/amo-monitor/monitor.sock";
    int fd = socket(AF_UNIX, SOCK_STREAM, 0);
    struct sockaddr_un addr = {0};
    addr.sun_family = AF_UNIX;
    strncpy(addr.sun_path, path, sizeof(addr.sun_path) - 1);
    if (connect(fd, (struct sockaddr *)&addr, sizeof(addr)) < 0) {
        perror("connect (is amo-monitor --daemon running?)");
        return 1;
    }
    const char *req =
        "{\"action\":\"get\",\"metrics\":[\"cpu.usage\",\"cpu.temperature\","
        "\"gpu.usage\",\"ram.usage\"]}\n";
    write(fd, req, strlen(req));
    char buf[8192];
    ssize_t n;
    while ((n = read(fd, buf, sizeof(buf) - 1)) > 0) {
        buf[n] = 0;
        fputs(buf, stdout);
        if (strchr(buf, '\n')) break;
    }
    close(fd);
    return 0;
}
