// gcc ret2syscall.c -o ret2syscall -fno-stack-protector -no-pie -z execstack
#include <stdio.h>
#include <stdlib.h>
int main() {
    char buf[4]; 
    setvbuf(stdout, 0, 2, 0);
    gets(buf); 
    return 0; 
}
int syscall_func(){
    printf("/bin/sh\00");
    // lost /bin/sh can you ...
    //system("bin/sh can you")
    return system("echo hello-world");
}
void gadget() {
    __asm__("pop %rdi; ret");

}
// ROPgadget --binary 3_rop_function --only "pop|ret"
