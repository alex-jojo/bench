---
name: dependency-r11-r05
description: |
  Provisional Skill: **Reuse Index, Expand Period, Map Lines, Publish**
---

### Provisional Skill: **Reuse Index, Expand Period, Map Lines, Publish**

**Supported Rules and Observations**  
- **Local reuse of apply-index-accounts-tool** [reuse skill: apply-index-accounts-tool | when: account-index needed | provides: account_index] to generate `account_index`, a prerequisite for mapping lines.  
- **Expanding the period** (`expand_period`) unlocks access to `source_rows`, a prerequisite for `map_lines` to assign reporting lines to original postings.  
- **Mapping lines** (`map_lines`) directly generates the required output `mapped_rows`, fulfilling the work order's target.  
- **Publish** completes the order once `mapped_rows` is available, confirmed by the terminal `task_success` status.  

**Applicability**  
This sequence applies when the required output is `mapped_rows`, starting_stock includes `account_expanded` and `dictionary_attached`, and `source_rows` is initially missing. The trajectory (ID: **R05**) confirms that expanding the period (not account or store) is necessary to access `source_rows` for mapping.  

**Unresolved Cases**  
- Whether alternative expansions (e.g., `expand_account` or `expand_store`) could also unlock `source_rows` is untested.  
- The necessity of `index_accounts` before `map_lines` is supported here but not universally proven (single-example limitation).  

**Evidence**  
- [reuse skill: apply-index-accounts-tool | when: account-index needed | provides: account_index] → `account_index` (Step 1).  
- `expand_period` → `source_rows` (Step 2).  
- `map_lines` → `mapped_rows` (Step 3).  
- `publish` succeeds after `mapped_rows` is available (Step 4).  

**Excluded Possibilities**  
- Reordering steps (e.g., mapping before indexing or expanding) would fail due to missing prerequisites, as evidenced by the irreversible failure rule in the interface.

## Inputs / Expected Context
- `account_expanded` (supplier batch structure)
- `dictionary_attached` (account dictionary file)
- `base_worksheet` (supplier batch data, implicitly provided via starting_stock)
- No prior expansions or mappings

## Workflow
1. [reuse skill: apply-index-accounts-tool | when: account-index needed | provides: account_index]  
2. Apply `expand_period` to unlock `source_rows`  
3. Apply `map_lines` to generate `mapped_rows`  
4. Publish when `mapped_rows` is available and `task_success` is confirmed  

## Verification
- Check that `account_index` is present in available outputs via the reused skill  
- Confirm `source_rows` is accessible after `expand_period`  
- Validate `mapped_rows` generation and successful publication  

## Constraints / Guardrails
- Requires `dictionary_attached` and `base_worksheet` to be present in starting_stock  
- Fails if applied without the supplier batch data or dictionary  
- Cannot be reused if already completed in this worksheet  

## Output
`mapped_rows` (reporting lines assigned to original postings)
