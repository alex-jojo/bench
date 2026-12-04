---
name: CO-co03-h02
description: |
  Use ordered path evaluation to determine team ownership for v2 files
---

# Team Ownership for v2 Files

## Purpose
Delegate to the ordered path evaluation system to determine team ownership for files in the `v2` directory, ensuring consistent application of conditions a-f.

## When to Use
When evaluating file paths that contain the `v2` directory component and do not end with `.py` (i.e., non-Python files in `v2` directories).

## Inputs / Expected Context
- A file path to evaluate
- The ordered-path-evaluation skill must be available for reuse

## Workflow
1. [reuse skill: ordered-path-evaluation | when: file path evaluation | provides: team ownership determination]

## Verification
- Confirm that the ordered-path-evaluation skill correctly identifies `v2` directory components in the file path.
- Validate that the evaluation order (a → b → c → d → e → f) is preserved in the reused skill.
- Ensure that non-Python files in `v2` directories are correctly routed to `@example/sdk-tooling` via condition d.

## Constraints / Guardrails
- Only applicable to files with `v2` in their path and non-Python extensions.
- Relies on the ordered-path-evaluation skill's correct implementation of condition prioritization.

## Output
- Team label (`@example/sdk-tooling` or other applicable team) based on the ordered evaluation of conditions a-f.
