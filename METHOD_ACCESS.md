# Method access

This repository reports what was found when the outputs of AI research agents
(Ai2's Theorizer, AutoDiscovery and CodeScientist, and the SciArena and
DiscoveryBench data) were checked. Under The Consilience's protect-first policy
(3 December 2026), the method and code that produced these findings are withheld
from the public repository. They are available to reviewers and collaborators on
request.

## What is withheld

- the package code (`consilience_ai2/`);
- the analysis scripts and their working outputs (`analyses/`, `scripts/`);
- the tests, examples and planted fixtures (`tests/`, `examples/`);
- the plugin (`plugins/`, `.claude-plugin/`);
- the design and how-to documents (`docs/SPEC.md`, `docs/audit.md`,
  `docs/reproduce.md`, `docs/INTEGRATION.md`, `docs/receipts.md`);
- the raw per-report receipts, which carry the per-item check fields and the quoted
  report excerpts (`docs/codescientist-reviewer/receipts/`);
- the packaging, build and continuous-integration files.

## What stays public here

- the results page (`docs/RESULTS.md`) and the full metrics table
  (`docs/tables/results.md`), each number with its value, interval, n, label and
  source;
- the CodeScientist report and its numbers
  (`docs/codescientist-reviewer/REPORT.md`, `NUMBERS.md`);
- the limitations (`docs/LIMITATIONS.md`);
- the preregistrations (`prereg/`);
- the numbers registries (`results/registry.json`, `results/NUMBERS_LOCK.json` and
  the per-component `results/*.json`), which hold the metric values and their
  sha256 lock, with no prompts or report excerpts;
- the third-party notices (`NOTICE`).

The published findings name the public artifacts that were checked and carry the
numbers with the limits stated.

## Commitment hash

The removed bundle for this pass is committed to:

```
sha256 = 8469c71f8d4a3e929f31cf7dec792047326df6031b176952872605d243314943
```

The hash is SHA-256 over the sorted `path␠␠sha256(file)` list of the removed files
(two spaces between path and hash), the same form used across the other Consilience
repositories. The per-file list is held privately in
`consilience-docs/docs/ip-protection/REMOVED_MANIFEST.md`. Anyone holding the
originals can recompute it and confirm exactly what was withheld.

## Contact

Anuja Khatri, anuja@theconsilience.io

Method details are available to reviewers and collaborators on request.
