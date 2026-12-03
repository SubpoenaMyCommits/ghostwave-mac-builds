"""Exit 0 if the UF2 file's payload (not its block headers) contains the text."""
import sys

raw = open(sys.argv[1], 'rb').read()
data = b''.join(raw[i + 32:i + 32 + int.from_bytes(raw[i + 16:i + 20], 'little')] for i in range(0, len(raw), 512))
sys.exit(0 if sys.argv[2].encode() in data else f'{sys.argv[1]} does not embed {sys.argv[2]}')
