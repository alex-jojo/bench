---
name: dependency-r11-r12
description: |
  Provisional Skill: Account Index Creation Dependency Chain with Reused Group Expansion
---

### Provisional Skill: Account Index Creation Dependency Chain

**Supported Rule:**  
To produce the required `account_index`, the sequence **[reuse skill: direct-group-expansion | when: store | provides: store_expanded] → [reuse skill: direct-group-expansion | when: period | provides: period_expanded] → load_dictionary → map_lines → index_accounts** must be executed in order. Skipping any step in this chain risks voiding the candidate, as demonstrated in trajectory R12.

**Applicability:**  
This rule applies when the deliverable requires mapping source accounts to supplier keys, and the worksheet contains `base_worksheet` as starting output. The prerequisites for `index_accounts` include `source_rows` (generated via `expand_period`), `dictionary_attached` (via `load_dictionary`), and `mapped_rows` (via `map_lines`). 

**Unresolved Cases:**  
- The trajectory R12 failed at `index_accounts` due to missing `dictionary_attached` and `mapped_rows`, but the observation incorrectly listed `source_rows` as available after `expand_period`. This suggests ambiguity in how `source_rows` is generated (possibly via an unmodeled dependency).  
- The tool `load_dictionary` and `map_lines` were not executed in R12, leaving alternative explanations for why `index_accounts` failed (e.g., incomplete prerequisites, tool-specific constraints).  

**Citation:**  
Trajectory R12 (step 4) voided the candidate when `index_accounts` was applied without `dictionary_attached` and `mapped_rows`, confirming that these steps are prerequisites. The failure rules out the possibility of skipping them.

## Purpose
Create an account index by first expanding store and period groups, then mapping lines and attaching a dictionary to source rows.

## When to Use
When the target deliverable requires mapping source accounts to supplier keys, and the worksheet contains `base_worksheet` as starting output. This skill assumes the deliverable requires `account_index` as the final output.

## Inputs / Expected Context
- A worksheet containing the supplier's batch and `base_worksheet` as starting output.
- No prerequisites like `dictionary_attached` or `mapped_rows` unless explicitly required by the deliverable.

## Workflow
1. **Expand Store Group**: [reuse skill: direct-group-expansion | when: store | provides: store_expanded] to generate `store_expanded`.
2. **Expand Period Group**: [reuse skill: direct-group-expansion | when: period | provides: period_expanded] to generate `period_expanded`.
3. **Load Dictionary**: Attach the supplied account dictionary using `load_dictionary` to produce `dictionary_attached`.
4. **Map Lines**: Assign reporting lines to original postings via `map_lines` to generate `mapped_rows`.
5. **Index Accounts**: Execute `index_accounts` with `source_rows` (from `expand_period`), `dictionary_attached`, and `mapped_rows` to produce `account_index`.

## Verification
- Confirm the worksheet contains `store_expanded` and `period_expanded` from group expansions.
- Ensure `dictionary_attached`, `mapped_rows`, and `account_index` are present as outputs.
- Validate that no intermediate steps (e.g., `aggregate`) were performed, as they are unnecessary for this chain.

## Constraints / Guardrails
- **Requires Sequential Execution**: All steps must be performed in order; skipping any step voids the candidate.
- **No Parallel Processing**: Group expansions and mapping must occur sequentially.
- **Group-Specific Behavior**: Assumes `store_expanded` and `period_expanded` are required for `source_rows` generation.

## Output
The `account_index` directly satisfying the deliverable, ready for publication.
