---
name: dependency-r11-r06
description: |
  Provisional Skill: Reporting-Line Assignment Workflow with Group Expansion
---

# Dependency-R11-R06: Reporting-Line Assignment Workflow

## Purpose
Assign reporting lines to source accounts by expanding the account group, loading the dictionary, indexing accounts, and mapping lines to generate mapped rows for publication.

## When to Use
When the deliverable requires assigning reporting lines to source accounts, and the starting_stock includes `source_rows` and other expanded groups. This skill expands the account group using `direct-group-expansion` as a foundational step.

## Inputs / Expected Context
- A worksheet containing the supplier's batch and available outputs.
- `source_rows` for mapping.
- No pre-expanded account group (requires expansion via `direct-group-expansion`).
- No prerequisites like dictionary attachment or line mapping, unless explicitly required by the deliverable.

## Workflow
1. **Expand Account Group**: [reuse skill: direct-group-expansion | when: expand account group | provides: account_expanded]  
   Use the `direct-group-expansion` skill to expand the account group, generating `account_expanded` as needed.
2. **Load Dictionary**: Apply `load_dictionary` to attach the account dictionary, establishing the mapping framework.
3. **Index Accounts**: Execute `index_accounts` to link source accounts to reporting lines using the dictionary.
4. **Map Lines**: Run `map_lines` to assign reporting lines to each original posting.
5. **Publish**: Execute `publish` once `mapped_rows` is generated, confirming the deliverable is complete.

## Verification
- Confirm `account_expanded` is generated via `direct-group-expansion` before proceeding.
- Validate that `mapped_rows` exists and matches the deliverable requirements.
- Ensure no intermediate steps (e.g., `expand_period`, `expand_store`) are performed, as they are unnecessary for this workflow.

## Constraints / Guardrails
- **Mandatory Group Expansion**: Requires `direct-group-expansion` to expand the account group, even if it exists in starting_stock.
- **No Cross-Group Expansion**: Does not handle period or store expansions; focuses solely on account-related workflows.
- **Dependent on Dictionary**: Assumes the dictionary is attached and valid for account mapping.

## Output
The `mapped_rows` output directly satisfying the deliverable, ready for publication.
