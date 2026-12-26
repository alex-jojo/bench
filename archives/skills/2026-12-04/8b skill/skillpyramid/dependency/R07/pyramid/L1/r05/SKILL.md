---
name: dependency-r07-r05
description: |
  Assigns reporting lines using expanded groups and account index from prerequisite operations
---

### Reporting-Line Assignment Workflow with Group Expansion Prerequisites

**Purpose**  
Assigns reporting lines to original postings using expanded group data and an account index, relying on prerequisite operations to prepare the worksheet.

**When to Use**  
When the target output is `mapped_rows` and the worksheet includes `base_worksheet` with pre-attached dictionaries. Assumes prerequisite expansions and indexing are already completed.

**Inputs / Expected Context**  
- `base_worksheet` with supplier batch  
- Pre-attached dictionaries (if required)  
- Prerequisite outputs: `period_expanded`, `account_expanded`, `store_expanded`, `account_index` (provided by reused skill)  

**Workflow**  
1. [reuse skill: group-expansion-indexing-prerequisites | when: expand groups and index accounts | provides: period_expanded, account_expanded, store_expanded, account_index]  
2. Execute `map_lines` to assign reporting lines using `store_expanded` from prerequisite skill  
3. Complete workflow with `publish` once `mapped_rows` is generated  

**Verification**  
Confirm `mapped_rows` appears in `available_outputs` after `map_lines` execution. Ensure no missing prerequisites (e.g., unexpanded groups) cause workflow failure.

**Constraints / Guardrails**  
- Requires prerequisite skill to complete successfully (single-use processing)  
- Cannot be reused once applied  
- Work units must cover `map_lines` and `publish` operations  
- Assumes no conflicting data in `available_outputs`  

**Output**  
Provides `mapped_rows` as the final deliverable for reporting-line assignment tasks.
