---
name: group-expansion-for-output-unlocking
description: |
  Unlock required outputs by expanding specific groups (account, store, period) to enable downstream operations or publication.
---

# Group Expansion for Output Unlocking

## Purpose  
Identify and apply the correct group expansion (`expand_account`, `expand_store`, or `expand_period`) to unlock a required output (e.g., `account_expanded`, `store_expanded`, `period_expanded`, or `source_rows`) as a prerequisite for subsequent steps or publication.  

## When to Use  
- When a deliverable explicitly requires a group-specific output (e.g., `account_expanded`, `source_rows`).  
- When a tool like `map_lines`, `aggregate`, or `publish` depends on an output that is not present in `starting_stock` or `available_outputs`.  

## Inputs / Expected Context  
- A work order specifying the required output (e.g., `account_expanded`).  
- A worksheet with `base_worksheet` in `starting_stock` but missing the target output.  
- No prior expansions or outputs that would conflict with the group expansion.  

## Workflow  
1. **Identify the target group** based on the required output:  
   - `account_expanded` → `expand_account`  
   - `store_expanded` → `expand_store`  
   - `period_expanded` → `expand_period`  
   - `source_rows` → Expand `store` and/or `period` groups (depending on configuration).  
2. **Apply the corresponding `expand_*` tool** to unlock the output.  
3. **Verify the output** is now available in `available_outputs`.  
4. **Proceed with downstream operations** (e.g., `map_lines`, `aggregate`, `publish`) that depend on the unlocked output.  

## Verification  
- Confirm the required output (e.g., `account_expanded`) is present in `available_outputs` after expansion.  
- Ensure no prior expansions or outputs conflict with the group expansion (e.g., `load_dictionary` or `index_accounts` may be prerequisites in some cases).  

## Constraints / Guardrails  
- Expansions are single-use: applying an `expand_*` tool after it has already produced its output will void the candidate.  
- Group expansion requires the group to be "exposed" (e.g., via prior processing like `load_dictionary` or `index_accounts` in some cases).  
- Avoid applying `map_lines` or `aggregate` before the required output is available (e.g., `source_rows` or `mapped_rows`).  

## Output  
- The required output (e.g., `account_expanded`, `source_rows`) made available in `available_outputs` to enable subsequent steps or publication.
