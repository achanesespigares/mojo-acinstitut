"""Chapter 22, section 1: where each point that doesn't escape ends up (every how many turns it repeats)."""
for c in (-0.5+0j, 0.3+0.5j, -1+0j, 0.36+0.1j):
    z, path = 0, []
    for _ in range(3000):
        z = z * z + c; path.append(z)
    print(c, "repeats every", next(p for p in range(1, 60) if abs(path[-1] - path[-1 - p]) < 1e-6))
