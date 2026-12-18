import string
data = open('bananino','rb').read()
T = list(data[0x2020:0x2020+11])      # .rodata @0x2020: constants for the chain check
R = list(data[0x2040:0x2040+32])      # .rodata @0x2040: encrypted reward
alnum = set(string.ascii_letters + string.digits)
inv3 = pow(3, -1, 256)

sols = []
for last in map(ord, alnum):
    k = [0]*12; k[11] = last
    for i in range(10, -1, -1):          # 3*k[i] + k[i+1] = T[i] (mod 256)
        k[i] = ((T[i] - k[i+1]) * inv3) & 0xFF
    if not all(chr(c) in alnum for c in k): continue
    x = 0
    for c in k: x ^= c
    if x != 9: continue
    sols.append(bytes(k))

print("valid keys:", [s.decode() for s in sols])
for key in sols:
    out = bytes(((R[i] ^ key[i % 12]) ^ ((7*i) & 0xFF)) & 0xFF for i in range(32))
    print(key.decode(), "->", out)
