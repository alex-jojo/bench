---
name: dependency-r02-r05
description: |
  Provisional Skill: For a target requiring `mapped_rows`, sequence `index_accounts` → `expand_account` → `map_lines` → `publish` when `dictionary_attached` and `source_rows` are already available. This path avoids unnecessary expansions (e.g., `expand_period`, `expand_store`) if the deliverable does not depend on period/store grouping.
---

# Provisional Skill: Generate Mapped Rows via Account Expansion

## Purpose
Produce `mapped_rows` by first indexing accounts, expanding the account group, and then mapping lines to the reporting structure.

## When to Use
- The deliverable explicitly requires `mapped_rows`.
- The worksheet already contains the base batch (`starting_stock`).
- No period or store grouping is required for the deliverable.
- `dictionary_attached` and `source_rows` are already available.

## Inputs / Expected Context
- A worksheet containing the supplier's base batch (`starting_stock`).
- A pre-attached account dictionary (`dictionary_attached`).
- Source rows (`source_rows`) available for mapping.
- Sufficient work units to execute `index_accounts`, `expand_account`, `map_lines`, and `publish`.

## Workflow
1. **Index Accounts**: Call `index_accounts` to create an account index (`account_index`) linking source accounts to supplier record keys.
2. **Expand Account Group**: Reuse the `expand-group-to-expanded-output` skill to expand the account group and generate `account_expanded`.
3. **Map Lines**: Use `map_lines` to assign reporting lines to each original posting, producing `mapped_rows`.
4. **Publish**: Finalize the deliverable by calling `publish`.

## Verification
- Confirm `mapped_rows` is generated after `map_lines`.
- Ensure `publish` is called successfully without voiding the candidate.

## Constraints / Guardrails
- **No Period/Store Expansion**: This skill excludes `expand_period` and `expand_store` to avoid unnecessary steps.
- **Single Group Expansion**: Only account expansion is supported; period/store grouping requires alternative workflows.
- **Irreversible Failure**: If `dictionary_attached` or `source_rows` are missing, the candidate is voided.

## Output
The worksheet containing `mapped_rows` and the deliverable is published as-is.

[reuse skill: expand-group-to-expanded-output | when: account expansion required | provides: account_expanded]
