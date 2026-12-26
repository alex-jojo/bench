---
name: dependency-r06-r06
description: |
  Provisional Skill: **Account Mapping Workflow**
---

### Provisional Skill: **Account Mapping Workflow**

**Supported Rules**  
- To produce `mapped_rows` (required for publication), the sequence **load_dictionary → index_accounts → map_lines** is necessary.  
  - *Observations from R06*: `load_dictionary` attaches the account dictionary, enabling `index_accounts` to link source accounts to supplier keys, which `map_lines` uses to assign reporting lines.  
  - *Applicability*: This sequence is required when the worksheet lacks `account_index` and `mapped_rows` initially, as in R06.  

**Untested Possibilities**  
- **Alternative pathways**: Could `expand_account` or `expand_store` precede `load_dictionary`? Unconfirmed—R06 did not test this.  
- **Redundancy**: Is `index_accounts` always needed after `load_dictionary`? R06 assumes yes, but no evidence rules out skipping it if `account_index` already exists.  

**Evidence-Ruled-Out Cases**  
- **Skipping steps**: Attempting `map_lines` without `account_index` (produced by `index_accounts`) would fail, as seen in R06’s initial missing outputs.  
- **Reordering**: Applying `publish` before `map_lines` would fail, as `mapped_rows` is explicitly required for delivery.  

**Reservations**  
- This skill applies only to work orders requiring `mapped_rows` with no pre-existing `account_index`. Other configurations (e.g., preloaded dictionaries) may bypass steps.  
- Trajectory R06 does not test whether `load_dictionary` is strictly necessary if `account_index` already exists.  

**Cited Evidence**  
- Trajectory R06: Steps 1–4 confirm the sequence `load_dictionary` → `index_accounts` → `map_lines` → `publish` succeeds with no voided candidates.
