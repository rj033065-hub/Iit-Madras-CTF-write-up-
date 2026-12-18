#!/usr/bin/env python3
"""
Maze solver for Shaastra CTF - misc/Maze_puzzle
Usage:
    python3 maze_solver.py            # auto DFS solver
    python3 maze_solver.py manual     # manual mode (logs every response to maze_log.txt)

The server protocol is unknown, so the keyword lists below are guesses.
Run manual mode first, look at real responses for a wall / a trap / a normal
move, then edit WALL_WORDS and DEAD_WORDS so they match.
"""
import socket, sys, time

HOST, PORT = "34.100.195.217", 5002
WALL_WORDS = ["wall", "blocked", "can't", "cannot", "bump", "no way", "solid"]
DEAD_WORDS = ["dead", "died", "die", "trap", "fall", "game over", "pit", "you lost", "killed"]
OPP = {"w": "s", "s": "w", "a": "d", "d": "a"}
DELTA = {"w": (0, -1), "s": (0, 1), "a": (-1, 0), "d": (1, 0)}
LOG = open("maze_log.txt", "a")


def log(s):
    LOG.write(s + "\n"); LOG.flush()


def recv_all(sock, wait=0.6):
    sock.settimeout(wait)
    data = b""
    try:
        while True:
            chunk = sock.recv(4096)
            if not chunk:
                return data.decode(errors="replace"), True   # closed
            data += chunk
    except socket.timeout:
        pass
    return data.decode(errors="replace"), False


def connect():
    s = socket.create_connection((HOST, PORT), timeout=10)
    banner, _ = recv_all(s, 1.0)
    log("[banner] " + banner)
    return s


def check_flag(text):
    if "shaastra{" in text.lower():
        print("\n[+] FLAG FOUND:\n" + text)
        log("[FLAG] " + text)
        sys.exit(0)


def step(sock, key):
    sock.sendall(key.encode() + b"\n")
    resp, closed = recv_all(sock)
    log(f"> {key}\n{resp}" + ("\n[connection closed]" if closed else ""))
    check_flag(resp)
    return resp, closed


def classify(resp, closed):
    low = resp.lower()
    if closed or any(w in low for w in DEAD_WORDS):
        return "dead"
    if any(w in low for w in WALL_WORDS):
        return "wall"
    return "move"


def replay(path):
    s = connect()
    for k in path:
        step(s, k)
    return s


def solve():
    sock = connect()
    path = []                 # keys from start to the current cell
    pos = (0, 0)
    visited = {pos}
    tried = {pos: set()}      # directions already tried from each cell
    traps = set()             # (pos, key) that kill

    while True:
        options = [k for k in "wasd" if k not in tried[pos]]
        if not options:
            if not path:
                print("[-] Exhausted the maze without a flag. Check keyword lists / logs.")
                return
            back = OPP[path[-1]]               # backtrack
            step(sock, back)
            dx, dy = DELTA[back]
            pos = (pos[0] + dx, pos[1] + dy)
            path.pop()
            continue

        k = options[0]
        tried[pos].add(k)
        resp, closed = step(sock, k)
        kind = classify(resp, closed)
        print(f"{pos} {k} -> {kind}: {resp.strip()[:70]!r}")

        if kind == "wall":
            continue
        if kind == "dead":
            traps.add((pos, k))
            sock.close()
            sock = replay(path)                # restart and walk back to pos
            continue

        # normal move
        dx, dy = DELTA[k]
        new = (pos[0] + dx, pos[1] + dy)
        if new in visited:                     # already seen: step back, don't recurse
            step(sock, OPP[k])
            continue
        visited.add(new); tried[new] = {OPP[k]}
        path.append(k); pos = new


def manual():
    sock = connect()
    print(recv_all(sock, 0.2)[0])
    while True:
        k = input("move (w/a/s/d, q quits): ").strip()
        if k == "q":
            break
        resp, closed = step(sock, k)
        print(resp)
        if closed:
            print("[connection closed - reconnecting]")
            sock = connect()


if __name__ == "__main__":
    manual() if len(sys.argv) > 1 and sys.argv[1] == "manual" else solve()
