---
name: dependency-r09-r15
description: |
  Ensure mapping requires source rows generated via group expansion
---

# Mapping Requires Source Rows

## Purpose
Guarantee that `map_lines` can execute by verifying `source_rows` availability through prior group expansion.

## When to Use
When the deliverable depends on `mapped_rows`, which requires `source_rows` to be present in the worksheet.

## Inputs / Expected Context
The worksheet must contain the base supplier batch and any necessary prerequisites for group expansion. The group must be the outermost remaining group.

## Workflow
1. [reuse skill: expand-group | when: group expansion required | provides: expanded group output]
2. Apply `map_lines` to assign reporting lines to original postings, ensuring `source_rows` is available from prior expansion steps.

## Verification
Check that `source_rows` is present in `available_outputs` after group expansion and before `map_lines` execution.

## Constraints / Guardrails
- Group expansion must precede `map_lines` to ensure `source_rows` availability.
- This operation is single-use and voids the candidate if reapplied without proper prerequisites.

## Output
The mapped rows (`mapped_rows`) as required by the deliverable, contingent on successful source row generation.
