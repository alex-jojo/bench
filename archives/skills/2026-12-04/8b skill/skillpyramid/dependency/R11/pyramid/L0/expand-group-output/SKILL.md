---
name: expand-group-output
description: |
  Expand a specified group (account, store, or period) by reusing the appropriate expand tool and publishing the worksheet.
---

### Expand Group Output

**Purpose**  
Produce the expanded group output (`account_expanded`, `store_expanded`, or `period_expanded`) by reusing the corresponding `expand_*` tool and publishing the worksheet.

**When to Use**  
Use this skill when the required deliverable explicitly demands the materialization of a single group (account, store, or period) without intermediate steps. It is applicable when the target output is one of the three expanded group outputs.

**Inputs / Expected Context**  
- The required output must be one of: `account_expanded`, `store_expanded`, or `period_expanded`.  
- The worksheet must contain the supplier's batch and any prerequisite outputs (e.g., `dictionary_attached` if needed).  
- No intermediate steps (e.g., mapping, indexing, or aggregation) are required for the deliverable.  

**Workflow**  
1. **Identify Target Group**: Determine which group (account, store, or period) is required for the deliverable.  
2. **Apply Expansion Tool**:  
   - If `account_expanded` is needed, execute `[reuse skill: expand_account | when: account expansion required | provides: account_expanded]`.  
   - If `store_expanded` is needed, execute `[reuse skill: expand_store | when: store expansion required | provides: store_expanded]`.  
   - If `period_expanded` is needed, execute `[reuse skill: expand_period | when: period expansion required | provides: period_expanded]`.  
3. **Verify Output**: Confirm the specified expanded output is added to `available_outputs`.  
4. **Publish Worksheet**: Immediately publish the worksheet to fulfill the deliverable, as no further processing is required.  

**Verification**  
- Check that the target expanded output (e.g., `account_expanded`) appears in `available_outputs`.  
- Confirm publication succeeds with no missing prerequisites or errors.  

**Constraints / Guardrails**  
- Only supports direct expansion of one group at a time (account, store, or period).  
- Does not handle workflows requiring multiple expansions or intermediate steps (e.g., mapping, aggregation).  
- The expanded output must be the sole deliverable; additional outputs are not supported.  

**Output**  
- The expanded group output (`account_expanded`, `store_expanded`, or `period_expanded`) materialized on the worksheet.  
- The worksheet published with the deliverable fulfilled.
