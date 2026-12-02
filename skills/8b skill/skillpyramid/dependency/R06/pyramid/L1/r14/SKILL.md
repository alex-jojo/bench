---
name: dependency-r06-r14
description: |
  Provisional Skill: Order of Operations for Dictionary and Group Expansion
---

### Provisional Skill: Order of Operations for Dictionary and Group Expansion  
**Supported Rule**: Loading the dictionary (`load_dictionary`) must precede group expansion operations to avoid irreversible failure.  
**Applicability**: This rule applies when the workflow requires both `load_dictionary` and a direct group expansion (account, period, or store) in the same order, and the dictionary attachment is a prerequisite for expansion.  
**Unresolved Cases**: The failure in trajectory R14 could stem from other dependencies (e.g., missing prerequisites for expansion tools or conflicting state changes). The sequence here is a provisional fix, but alternative explanations (e.g., resource constraints, tool-specific constraints) remain possible.  
**Cited Evidence**: Trajectory R14 (step 4) shows that attempting `load_dictionary` after expansion caused a candidate void, ruling out this order. The example does not establish a universal "always" rule, as other contexts might require different sequences.

## Purpose
Ensure dictionary attachment precedes direct group expansion to maintain workflow integrity.

## When to Use
When the workflow requires both dictionary attachment and direct group expansion (account, period, or store) in sequence, and the dictionary is a prerequisite for expansion.

## Inputs / Expected Context
- A worksheet containing the base batch and required prerequisites (e.g., `base_worksheet`).
- A specified group type (account, period, or store) to expand.

## Workflow
1. Apply `load_dictionary` to attach the account dictionary to the worksheet.  
2. [reuse skill: direct-group-expansion | when: account expansion needed | provides: account_expanded]  
   - This delegates the direct expansion of the account group using the canonical `direct-group-expansion` skill.  
3. Verify the expanded group output (e.g., `account_expanded`) is available in `available_outputs`.  
4. Publish the worksheet if the deliverable is satisfied by the expanded group alone.

## Verification
Confirm the expanded group output (e.g., `account_expanded`) is present in `available_outputs` and matches the required deliverable.

## Constraints / Guardrails
- **Single-use processing**: Applying the expansion tool again after the output is available voids the candidate.  
- **Prerequisites**: Ensure the group is not already expanded; expansions are irreversible.  
- **No intermediate steps**: This operation bypasses indexing, mapping, or aggregation unless explicitly required by the deliverable.  
- **Dependency order**: `load_dictionary` must precede group expansion to avoid irreversible failure.

## Output
The expanded group output (e.g., `account_expanded`, `period_expanded`, `store_expanded`) directly satisfying the deliverable.
