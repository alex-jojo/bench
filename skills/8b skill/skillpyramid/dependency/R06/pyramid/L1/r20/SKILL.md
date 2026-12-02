---
name: dependency-r06-r20
description: |
  Provisional Skill: Sequence of Expansions and Mapping for Source Postings with Direct Expansion Reuse
---

### Provisional Skill: Sequence of Expansions and Mapping for Source Postings with Direct Expansion Reuse

**Supported Rules:**  
1. **Direct Expansion Reuse:** Begin by reusing the `direct-group-expansion` skill to expand the store group, as this is the shared atomic operation. This replaces the original `expand_store` step while preserving subsequent workflows.  
2. **Mapping Requires Indexing:** The `map_lines` tool depends on `account_index` (produced by `index_accounts`) and `dictionary_attached` (preloaded in `starting_stock`). The trajectory confirms `mapped_rows` is available after `map_lines`.  
3. **Aggregation Precedes Publication:** `aggregate` produces `store_totals`, which may be a prerequisite for publication. However, the terminal outcome shows publication was rejected, suggesting additional requirements (e.g., `period_expanded` or `store_expanded`).  

**Applicability:**  
- Valid for workflows requiring `source_rows` and `store_totals` as deliverables.  
- Assumes `dictionary_attached` and `account_expanded` are preloaded.  

**Unresolved Cases:**  
- **Publication Rejection:** The trajectory’s terminal feedback indicates publication failed (`task_success`: false), but the exact cause is unclear. Possible untested possibilities include:  
  - Missing `period_expanded` (available in Step 2) or `store_expanded` (available in Step 3) as prerequisites.  
  - Incorrect ordering of `aggregate` relative to `map_lines`.  
- **Single Example Limitation:** This trajectory cannot confirm whether `aggregate` is always required before publication or if it’s context-dependent.  

**Citations:**  
- Trajectory ID: `R20` (Step 3: `source_rows` appears after `expand_store`).  
- Terminal observation: `publication_rejected` with `store_totals` and `mapped_rows` present.  

**Preserved Alternatives:**  
- The rejection might stem from unmet legal operation dependencies (e.g., unexpanded groups).  
- The `publish` tool may require explicit validation of `source_rows` formatting, not just its existence.

## Workflow
1. [reuse skill: direct-group-expansion | when: expand store | provides: store_expanded]  
2. Apply `map_lines` using `account_index` and `dictionary_attached` to produce `mapped_rows`.  
3. Use `aggregate` to generate `store_totals` from `mapped_rows`.  
4. Publish the worksheet if deliverables (`source_rows`, `store_totals`) are satisfied.  

## Constraints / Guardrails
- **Single-use processing**: Reusing `direct-group-expansion` ensures expansion is atomic and irreversible.  
- **Prerequisites**: Ensure `dictionary_attached` and `account_expanded` are preloaded before expansion.  
- **No intermediate steps**: This operation bypasses unnecessary expansions unless explicitly required by the deliverable.
