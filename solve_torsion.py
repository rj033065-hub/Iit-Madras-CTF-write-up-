#!/usr/bin/env python3
# Solver for misc/Torsion (Shaastra CTF) - Team AV3NG3RS.exe - Parag Patel
# Run inside the challenge folder (needs torsion.bf and befunge.py):  python3 solve_torsion.py
import math, befunge

src = open('torsion.bf').read()
G0 = befunge.load(src)                       # the 80x25 grid (code is also used as data!)

# target bytes: rows 2 and 3 hold them as hex nibbles encoded as letters 'A'..'P'
TARGET = [(G0[2][i+1]-65)*16 + (G0[3][i+1]-65) for i in range(32)]

tdiv = lambda a, b: int(a / b)               # truncating division (as the interpreter)
tmod = lambda a, b: int(math.fmod(a, b))

def key_stream():
    """K_0..K_128. Independent of the input: K' = (7K + code[row][S%79]) % 251"""
    K, ks = 137, [137]
    for j in range(128):
        i = j % 32
        S = K + 3*i + tdiv(j, 32)
        t = tmod(K, 3); t += tdiv(t, 2)      # selects code row 6 / 7 / 9
        K = tmod(7*K + G0[t + 6][tmod(S, 79)], 251)
        ks.append(K)
    return ks
KS = key_stream()

def forward(inp):
    """128 in-place steps over the 32-byte ring buffer (4 rounds)."""
    B, m, plus = list(inp), 3, True          # m = self-modified digit, plus = self-modified +/-
    for j in range(128):
        i = j % 32
        pn = B[(i-1) % 32] * B[(i+1) % 32]
        W = tmod(m*B[i] + (pn if plus else -pn) + KS[j+1] + 63001, 251)
        B[i] = W
        m, plus = tmod(W, 9) + 1, tmod(W, 2) == 0
    return B

def inverse(out):
    """Undo the 128 steps backwards: c = (W - s) * m^-1 mod 251"""
    B = list(out)
    for j in range(127, -1, -1):
        i = j % 32
        prev, nxt = B[(i-1) % 32], B[(i+1) % 32]
        m, plus = (3, True) if j == 0 else (tmod(prev, 9) + 1, tmod(prev, 2) == 0)
        pn = prev * nxt
        s = (pn if plus else -pn) + KS[j+1] + 63001
        B[i] = ((B[i] - s) * pow(m, -1, 251)) % 251
    return B

flag = bytes(inverse(TARGET))
assert forward(list(flag)) == TARGET
print(flag.decode())
