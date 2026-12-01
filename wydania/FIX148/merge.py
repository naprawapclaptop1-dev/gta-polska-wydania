"""Replace selected Godot 4.7 resources while retaining locally built release assets."""
import hashlib
import json
import base64
import struct
import zlib
import sys
from pathlib import Path

def records(data):
    if data[:4] != b'GDPC' or struct.unpack_from('<I',data,4)[0] != 4:
        raise ValueError('Unsupported package')
    base,table = struct.unpack_from('<QQ',data,24)
    pos = table+4
    entries = []
    for _ in range(struct.unpack_from('<I',data,table)[0]):
        length, = struct.unpack_from('<I',data,pos)
        start = pos+4
        name = data[start:start+length].rstrip(b'\0').decode()
        pos = start+length
        offset,size,digest,flags = struct.unpack_from('<QQ16sI',data,pos)
        if flags or base+offset+size>table: raise ValueError(name)
        entries.append((name,pos,base+offset,size))
        pos += 36
    if pos != len(data): raise ValueError('Unexpected index')
    return base,table,entries

def main():
    path = Path(sys.argv[1])
    changes = json.loads(zlib.decompress(base64.b64decode(b''.join(p.read_bytes() for p in sorted(Path(sys.argv[2]).parent.glob('part*.txt'))))))
    data = path.read_bytes()
    base,table,entries = records(data)
    index = bytearray(data[table:])
    payload = bytearray(data[:table])
    for name,pos,offset,size in entries:
        if name not in changes: continue
        chunk = base64.b64decode(changes.pop(name))
        payload.extend(bytes((-len(payload))%16))
        struct.pack_into('<QQ16s',index,pos-table,len(payload)-base,len(chunk),hashlib.md5(chunk).digest())
        payload.extend(chunk)
    if changes: raise ValueError(list(changes))
    payload.extend(bytes((-len(payload))%16))
    struct.pack_into('<Q',payload,32,len(payload))
    path.write_bytes(payload+index)

if __name__ == '__main__': main()
