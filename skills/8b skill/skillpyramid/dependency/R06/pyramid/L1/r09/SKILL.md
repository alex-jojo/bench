---
name: dependency-r06-r09
description: |
  Attach dictionary after ensuring source rows via group expansion
---

### Provisional Skill: Dictionary Attachment Dependency  
**Rule:** To achieve `dictionary_attached`, reuse the `direct-group-expansion` skill to generate `source_rows` via `store_expanded`, then apply `load_dictionary`. This sequence is critical for deliverables requiring the dictionary attachment.  
**Applicability:** Validates when `dictionary_attached` is the target and `source_rows` are missing initially.  
**Observation:** The terminal publication confirms the necessity of this sequence for the deliverable.

## Purpose
Attach the account dictionary after ensuring source rows via store expansion.

## When to Use
When the deliverable explicitly requires `dictionary_attached` and `source_rows` are missing initially.

## Inputs / Expected Context
- A worksheet containing the base batch.
- A specified group type (store) to expand.

## Workflow
1. [reuse skill: direct-group-expansion | when: expand_store | provides: store_expanded]
2. Apply `load_dictionary` tool to attach the dictionary.
3. Publish the worksheet if the deliverable is satisfied by `dictionary_attached`.

## Verification
Confirm `dictionary_attached` is present in `available_outputs` and matches the required deliverable.

## Constraints / Guardrails
- **Single-use processing**: Reusing `direct-group-expansion` again after `store_expanded` voids the candidate.
- **Prerequisites**: Ensure the group is not already expanded; expansions are irreversible.
- **No intermediate steps**: This operation bypasses indexing or aggregation unless explicitly required.

## Output
The dictionary attachment (`dictionary_attached`) directly satisfying the deliverable.
