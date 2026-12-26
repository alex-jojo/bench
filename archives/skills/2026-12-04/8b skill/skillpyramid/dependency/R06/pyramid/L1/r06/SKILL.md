---
name: dependency-r06-r06
description: |
  Generate mapped rows through a standardized expansion and mapping workflow.
---

### Generate Mapped Rows

## Purpose
Produce mapped reporting rows by first expanding a required group and then applying standard mapping procedures.

## When to Use
When the deliverable requires both group expansion and line mapping, and the expanded group output (e.g., `account_expanded`) is needed as input for mapping.

## Inputs / Expected Context
- A worksheet containing the base batch and required prerequisites (e.g., `base_worksheet`, `dictionary_attached`).
- A specified group type (account, period, or store) to expand before mapping.

## Workflow
1. [reuse skill: direct-group-expansion | when: expand group | provides: expanded group]
2. Load the account dictionary (`load_dictionary`) to attach metadata.
3. Build the account index (`index_accounts`) linking source accounts to keys.
4. Map lines to reporting rows (`map_lines`) using the index.
5. Publish the final `mapped_rows` output.

## Verification
Confirm `mapped_rows` is published and matches the required deliverable structure.

## Constraints / Guardrails
- **Single-use processing**: Expansion and mapping steps are irreversible once applied.
- **Prerequisites**: Ensure the group is not already expanded; expansions are irreversible.
- **Order dependency**: Expansion must precede dictionary loading and indexing.

## Output
The final mapped rows (`mapped_rows`) satisfying the deliverable, with all intermediate group expansions and mappings applied.
