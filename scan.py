"""Compute the exact unrestricted least-witness maxima via bitsets."""
from math import isqrt
import json


def benchmark(limit, cap):
    squares = [x*x for x in range(isqrt(limit)+1)]
    encoded = bytearray(limit//8+1)
    for i, x in enumerate(squares):
        for y in squares[i:]:
            s = x+y
            if s > limit:
                break
            encoded[s//8] |= 1 << (s%8)
    two_squares = int.from_bytes(encoded, "little")
    phi = list(range(cap+1))
    for p in range(2, cap+1):
        if phi[p] == p:
            for z in range(p, cap+1, p):
                phi[z] -= phi[z]//p
    unseen = {b: (1 << (b+1))-2 for b in (1_000_000, limit)}
    results = []
    for z in range(1, cap+1):
        reached = two_squares << (z*phi[z])
        for b in list(unseen):
            matched = unseen[b] & reached
            unseen[b] ^= matched
            if unseen[b]:
                continue
            maximizers = []
            while matched:
                low = matched & -matched
                maximizers.append(low.bit_length()-1)
                matched ^= low
            results.append(dict(limit=b, maximum=z, maximizers=maximizers))
            del unseen[b]
        if not unseen:
            return results
    raise ValueError(f"Uncovered inputs up to {sorted(unseen)}")


if __name__ == "__main__":
    print(json.dumps(benchmark(10_000_000, 347), indent=2))
