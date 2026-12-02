---
name: dependency-r11-r08
description: |
  Expand account, store, and period groups to unlock source_rows for publication using the shared expand-group-output skill.
---

### Expand Groups for Source Rows

**Purpose**  
Unlock `source_rows` for publication by sequentially expanding `account`, `store`, and `period` groups using the shared `expand-group-output` skill.

**When to Use**  
Use this skill when the deliverable requires `source_rows` with period, store, and source account metadata, and no intermediate mapping or aggregation is needed.

**Inputs / Expected Context**  
- The worksheet must contain the supplier's batch and any prerequisite outputs (e.g., `dictionary_attached`).  
- No intermediate steps (e.g., mapping, indexing, or aggregation) are required for the deliverable.  

**Workflow**  
1. **Expand Account Group**:  
   [reuse skill: expand-group-output | when: expand account | provides: account_expanded]  
2. **Expand Store Group**:  
   [reuse skill: expand-group-output | when: expand store | provides: store_expanded]  
3. **Expand Period Group**:  
   [reuse skill: expand-group-output | when: expand period | provides: period_expanded]  
4. **Verify Outputs**: Confirm `account_expanded`, `store_expanded`, and `period_expanded` appear in `available_outputs`.  
5. **Publish Worksheet**: Immediately publish the worksheet to fulfill the deliverable, as no further processing is required.  

**Verification**  
- Check that `account_expanded`, `store_expanded`, and `period_expanded` are in `available_outputs`.  
- Confirm publication succeeds with no missing prerequisites or errors.  

**Constraints / Guardrails**  
- Only applicable when expanding all three groups (`account`, `store`, `period`) to unlock `source_rows`.  
- Relies on the `expand-group-output` skill for individual group expansions.  
- Does not handle workflows requiring mapping, aggregation, or partial expansions.  

**Output**  
- The expanded group outputs (`account_expanded`, `store_expanded`, `period_expanded`) materialized on the worksheet.  
- The worksheet published with the deliverable fulfilled.
