// gcc ret.c -o ret -fno-stack-protector -no-pie -z execstack
#include <stdio.h>
#include <stdlib.h>
int main() {
    int core;
    core = rand();
    char buf[4]; 

    setvbuf(stdout, 0, 2, 0);
    gets(buf); 
    if (core == 233) system("/bin/sh");
    return 0; 
}
