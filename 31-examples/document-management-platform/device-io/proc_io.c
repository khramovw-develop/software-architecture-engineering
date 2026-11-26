#include <libproc.h>
#include <sys/resource.h>
#include <inttypes.h>
#include <stdio.h>
#include <stdlib.h>

int main(int argc, char **argv) {
    if (argc != 2) return 2;
    struct rusage_info_v2 usage = {0};
    if (proc_pid_rusage(atoi(argv[1]), RUSAGE_INFO_V2, (rusage_info_t *)&usage) != 0) {
        perror("proc_pid_rusage");
        return 1;
    }
    printf("[%" PRIu64 ",%" PRIu64 "]\n", (uint64_t)usage.ri_diskio_bytesread,
           (uint64_t)usage.ri_diskio_byteswritten);
    return 0;
}
