#include <stdio.h>
int main() {
    int buf;
    int core;
    core = rand();
    fflush(stdout);
    scanf("%llx", &buf);
    if (core == 233) system("/bin/sh");
    return 0;
}
