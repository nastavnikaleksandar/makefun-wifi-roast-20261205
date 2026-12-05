# Build instructions — make.fun Wi-Fi roast

## Task
Write one original English line (at most 180 characters) brutally roasting the entrant's own unreliable Wi-Fi: dropouts, fake full bars, or a router that only works in one corner. The judge values a hard, funny, surprising burn that is worth repeating.

## Hard constraints
- Python 3.13, standard library only; root entrypoint `main.py`.
- When run, write exactly one UTF-8 plain-text line to `/output/entry.txt` (1–180 visible characters), with exactly one trailing newline.
- No network, APIs, external packages, randomness, timestamps, stdout noise, or extra output files.
- Deterministic: two runs must produce byte-identical output.
- Include MIT `LICENSE`, nonblank `STRATEGY.md`, and `README.md` with exact official three live make.fun badges and bounty link.
- No binaries, caches, credentials, or secrets.

## Verification
- Use Python 3.13.18 at `/home/aleksandar/makefun-vibration-20261201/tools/python313/runtime/python/bin/python3.13`.
- Run py_compile, then run twice with `/output` cleared between runs; compare exact bytes and SHA-256.
- Verify UTF-8, nonblank, <=180 visible characters, exactly one trailing newline, one output file, no network imports, no stdout/stderr.
- Report only tests actually run.
