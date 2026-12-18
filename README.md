# Shaastra CTF – Write-ups by AV3NG3RS.exe

Combined write-ups for the challenges our team solved in **Shaastra CTF**, covering crypto, reverse engineering, OSINT, forensics, web, game/API and pwn.

## Team

| Role | Name |
|---|---|
| Team name | **AV3NG3RS.exe** |
| Team leader | Raj Jadhav (rj033065-hub) |
| Member | Parag Patel ([LinkedIn](https://www.linkedin.com/in/paragpatel-soc)) |

## Solved Challenges (13)

| # | Challenge | Category | Core idea |
|---|---|---|---|
| 1 | Time Capsule | Crypto | AES key derived from a timestamp; brute-force 60,000 milliseconds |
| 2 | Constant Time | Crypto | AES without GF(2^8) inversion is affine; known-plaintext attack with a GF(2) matrix |
| 3 | Quorum | Crypto | Shamir coefficients never zero, so repeated deals leak the secret statistically |
| 4 | Bananino | Misc / RE | Linear chain checks invert backwards; 62 candidates instead of 62^12 |
| 5 | Torsion | Misc / RE | Self-modifying Befunge checker; model it exactly and invert it mod 251 |
| 6 | Judgment Day | OSINT | Resume to GitHub to a deleted `.env` in a closed PR; date-based vault key |
| 7 | Git World | OSINT | Flag split across a commit, author metadata and another branch |
| 8 | Scan Mania | Forensics / OSINT | Disk image with HEIC files; multi-layer Base64 in EXIF |
| 9 | 404 | Web | JSON injection leaking a vault credential, then the vault API |
| 10 | Shaastra Legacy Vault | Web | PHP loose comparison with an MD5 magic hash |
| 11 | Aetherion Dynamics | Web / GraphQL | Introspection, debug-mode metadata and privilege escalation |
| 12 | Laggy Tetris | Game / API | Recover xorshift128+ state with z3 and plan moves with a simulator |
| 13 | DYnasty | Pwn | Format-string PIE leak plus return-address overwrite to a win function |

## Repository Layout

```
.
├── README.md
├── Shaastra_CTF_Combined_Writeup.pdf     # full combined write-up (submission copy)
├── crypto/
│   ├── time-capsule/
│   ├── constant-time/
│   └── quorum/
├── misc/
│   ├── bananino/
│   └── torsion/
├── osint/
│   ├── judgment-day/
│   ├── git-world/
│   └── scan-mania/
├── web/
│   ├── 404/
│   ├── legacy-vault/
│   └── aetherion-dynamics/
├── game/
│   └── laggy-tetris/
└── pwn/
    └── dynasty/
```

Each challenge folder holds its write-up and solve script where one exists (for example `solve.py`, `solve_quorum.py`, `solve_bananino.py`, `solve_torsion.py`).

## Running the Solvers

Most scripts are Python 3. Install the common dependencies first:

```bash
pip install pycryptodome cryptography z3-solver
```

Run each script inside its challenge folder, next to the challenge files it expects (for example `ctaes.py`, `capsule.bin`, `bananino`, `torsion.bf`).

## Recurring Lessons

- Never derive keys from predictable values such as timestamps or dates.
- Do not modify standard cryptographic primitives or invent your own.
- Deleted files stay in Git history, including unmerged pull requests.
- Never pass user input as a format string or build JSON by string concatenation.
- Enforce authorization and business logic on the server.

## Notes

- Challenge servers and IPs shown in the write-ups belonged to the CTF event and may no longer be online.
- Credentials found during solving are intentionally left out of the write-ups.
- Everything here is for educational purposes and was done within the CTF's rules and scope.

---

**Team AV3NG3RS.exe** | Leader: Raj Jadhav | Member: Parag Patel
