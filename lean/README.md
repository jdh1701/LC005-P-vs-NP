# Lean certificates

Pinned toolchain: Lean 4.36.0, using only the bundled `Std` library.

The declarations in `LC005/RankCertificates.lean` verify exact finite
matrix identities. They certify support constraints and explicit
factorizations through dimensions 6 and 10. They do **not** establish
minimal rank, an asymptotic lower bound, or P != NP.

Build from this directory:

```bash
lake build
```

The source ends with `#print axioms` commands. CI also rejects `sorry`,
`admit`, and `axiom` declarations in the LC005 source.

Receipt: Lean 4.36.0 GitHub Actions run `48767904751` completed
successfully at commit `6a63c07bef6bae98be1bbe126f8f478cfb7388b5`;
all four declarations reported no axioms.
