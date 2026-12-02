---
name: dependency-r11-r17
description: |
  Ensure correct operation ordering for aggregation workflows requiring mapped_rows and expanded group outputs.
---

### Dependency Ordering for Aggregation

**Purpose**  
Enforce the correct sequence of operations to ensure `aggregate` can proceed by validating prerequisite outputs like `mapped_rows` and expanded group outputs.

**When to Use**  
Use this skill when the target deliverable requires `store_totals` via `aggregate`, which depends on `mapped_rows` from `map_lines` and expanded group outputs from `expand-group-output`.

**Inputs / Expected Context**  
- The worksheet must contain the supplier's batch and any prerequisite outputs (e.g., `dictionary_attached`).  
- A reuse reference to `expand-group-output` must be available to materialize expanded group outputs (e.g., `account_expanded`, `store_expanded`, `period_expanded`).  
- `map_lines` must be executed before `aggregate` to ensure `mapped_rows` is available.  

**Workflow**  
1. **Validate Prerequisites**:  
   [reuse skill: expand-group-output | when: expand_group_required | provides: expanded_group_output]  
   [reuse skill: map_lines | when: map_postings | provides: mapped_rows]  
2. **Execute Aggregate**:  
   Apply `aggregate` to produce `store_totals` only after confirming `mapped_rows` and expanded group outputs are available.  
3. **Verify Completion**:  
   Confirm `store_totals` is generated and publication succeeds with no missing prerequisites.  

**Verification**  
- Check that `mapped_rows` and expanded group outputs (e.g., `store_expanded`) are present in `available_outputs`.  
- Confirm `aggregate` produces `store_totals` and publication succeeds.  

**Constraints / Guardrails**  
- `aggregate` cannot proceed without `mapped_rows` or expanded group outputs.  
- This skill does not handle workflows requiring multiple expansions or intermediate steps beyond `map_lines` and `aggregate`.  

**Output**  
- `store_totals` generated via `aggregate` with validated prerequisites.  
- Worksheet published with deliverable fulfilled.
