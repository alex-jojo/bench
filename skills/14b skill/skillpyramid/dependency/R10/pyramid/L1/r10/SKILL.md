---
name: dependency-r10-r10
description: |
  Provisional Skill: `map_lines` requires `source_rows` from `expand_account` to produce `mapped_rows` for deliverables needing reporting-line assignment, with prerequisite validation.
---

### Provisional Skill: `map_lines` requires `source_rows` from `expand_account` to produce `mapped_rows` for deliverables needing reporting-line assignment.

**Observations from Trajectory R10:**
- `expand_account` (Step 3) generated `source_rows`, a prerequisite for `map_lines` (Step 4) to produce `mapped_rows`, which fulfilled the deliverable.
- `index_accounts` (Step 2) and `expand_period` (Step 1) were performed but not required for this specific deliverable (their outputs were unused).
- `publish` succeeded only after `mapped_rows` was available, confirming it as the final required output.

**Untested Possibilities vs. Ruled-Out Cases:**
- **Untested:** Whether `expand_store` or `aggregate` could indirectly contribute to `mapped_rows` (not tested here).
- **Ruled Out:** Expanding `period` or indexing accounts was unnecessary for this task, as their outputs were not used in the successful path.

**Applicability:**
- This rule applies when the deliverable explicitly requires `mapped_rows` and `source_rows` are not already present in `starting_stock`.
- Alternative paths (e.g., using pre-indexed accounts) remain untested and should not be assumed.

## Workflow
1. [reuse skill: inspect-and-validate-prerequisites | when: before executing map_lines | provides: validate that source_rows is available]
2. Execute `expand_account` to generate `source_rows` if not already present in `starting_stock`.
3. Apply `map_lines` to produce `mapped_rows` for deliverables requiring reporting-line assignment.
4. Confirm `mapped_rows` is available before proceeding to `publish`.

## Verification
- Confirm that `inspect-and-validate-prerequisites` was executed before `map_lines`.
- Ensure `source_rows` was validated as a prerequisite for `map_lines`.
- Verify `mapped_rows` was generated and used as the final deliverable output.

## Constraints / Guardrails
- Skip `map_lines` if `source_rows` is not available to avoid voiding the candidate.
- Avoid redundant operations like `index_accounts` or `expand_period` unless explicitly required for the deliverable.
