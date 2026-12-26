---
name: dependency-r02-r09
description: |
  Ensure dictionary is attached before publication by reusing expand-group-to-expanded-output
---

# Provisional Skill: Dictionary Attachment Requirement

## Purpose
Ensure the account dictionary is attached to the worksheet before publication by reusing the expand-group-to-expanded-output skill to fulfill deliverables that require expanded group outputs.

## When to Use
- The deliverable requires `dictionary_attached` and `expand_period`, `expand_store`, or `expand_account` as a prerequisite.
- The worksheet contains the base batch (`starting_stock`) but lacks the dictionary attachment.
- No additional preprocessing (e.g., mapping, indexing) is required for the deliverable.

## Inputs / Expected Context
- A worksheet containing the supplier's base batch (`starting_stock`).
- A specified group type (period, store, or account) to expand.
- Sufficient work units to execute the `expand_*` tool, `load_dictionary`, and `publish`.

## Workflow
1. **Reuse Expand Group**: [reuse skill: expand-group-to-expanded-output | when: group expansion needed | provides: period_expanded/store_expanded/account_expanded]
2. **Verify Dictionary**: Use `inspect` to confirm `dictionary_attached` is not already present.
3. **Attach Dictionary**: Apply `load_dictionary` to attach the account dictionary.
4. **Publish**: Call `publish` to submit the worksheet as the deliverable, ensuring all prerequisites are met.

## Verification
- Confirm the expanded output (`period_expanded`, `store_expanded`, or `account_expanded`) is present after reusing the expand-group skill.
- Ensure `dictionary_attached` is successfully applied before `publish`.
- Validate `publish` completes without voiding the candidate.

## Constraints / Guardrails
- **Prerequisite Dependency**: Requires the expand-group-to-expanded-output skill to be available for group expansion.
- **Single Use**: The `expand_*` tool must be applied exactly once per group type.
- **Irreversible Failure**: Missing group expansion or dictionary attachment voids the candidate.

## Output
The worksheet with `dictionary_attached` and the deliverable published, fulfilling the requirement through reused expand-group-to-expanded-output logic.
