# tscircuit PR conventions

These come from repeated review comments. The [tscircuit handbook](https://github.com/tscircuit/handbook) is the source of truth for code style; read `guides/code.md` when writing code.

## Reproductions

- Write them as real TSX source, not hand-written Circuit JSON, unless the user asks otherwise. TSX exercises the same path users hit.
- Make the board show the bug or feature clearly. Random shapes don't demonstrate anything.
- Tests must run in CI, so don't depend on files that exist only on your machine.

## Tooling and dependencies

- Use Bun, `bun test` and Biome. Take shared config and CI files from `tscircuit/plop` instead of writing new ones.
- Import from the `tscircuit` package where possible instead of its individual packages, to avoid version conflicts.
- Don't depend on URLs or tarballs, and don't bump packages the change doesn't need.

## Code

- Functions take at most two parameters: a named-params object, or `(params, ctx)`.
- Move helpers to module level instead of defining named closures.
- Avoid `as any` and `Map<string, …>`. Key maps by a specific ID type.
- Query Circuit JSON with `cju(circuitJson)` from `circuit-json-util`, and use the `circuit-json` types instead of redefining them.
- Split very large files.

## Evidence

- Rendering or geometry changes need before and after images, plus a link to the relevant fixture in the preview deployment.
- For numeric, physics or rendering correctness, compare side by side with an established external tool such as KiCad or ngspice. Another tscircuit renderer is not independent evidence.
- Give a source or derivation for each constant.
- New drawing features go to `circuit-to-canvas` and `circuit-to-svg` first, then WebGPU and `pcb-viewer`.
- On an output type, a field means the computed value. Put requested values on input types.

## Review replies

Check any AI-generated review yourself before acting on it, and don't paste it into the PR.
