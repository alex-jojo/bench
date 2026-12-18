---
name: dependency-r04-r08
description: |
  Provisional Skill: Group Expansion Sequence for Source Rows Availability
---

### Provisional Skill: Group Expansion Sequence for Source Rows Availability

**Purpose**  
Expand the outermost groups (`store`, `account`, `period`) in sequence to enable `source_rows` availability, ensuring prerequisites are met before publication.

**When to Use**  
- When the target deliverable requires `source_rows` and the initial worksheet includes `base_worksheet`, `account_index`, and `dictionary_attached`.  
- When the sequence of group expansions (`store → account → period`) is critical for prerequisite fulfillment.  

**Inputs / Expected Context**  
- `base_worksheet` with initial supplier batch data.  
- `account_index` for account mapping.  
- `dictionary_attached` for terminology alignment.  

**Workflow**  
1. **Expand Store**:  
   [reuse skill: expand-group | when: expand store | provides: store_expanded]  
   Verify `store_expanded` is available in `available_outputs`.  

2. **Expand Account**:  
   [reuse skill: expand-group | when: expand account | provides: account_expanded]  
   Verify `account_expanded` is available in `available_outputs`.  

3. **Expand Period**:  
   [reuse skill: expand-group | when: expand period | provides: period_expanded]  
   Verify `period_expanded` is available in `available_outputs`.  

4. **Confirm Source Rows**:  
   Check if `source_rows` emerge from the expanded group outputs.  

5. **Publish**:  
   Submit the worksheet if `source_rows` meet deliverable criteria.  

**Verification**  
- Confirm `store_expanded`, `account_expanded`, and `period_expanded` are present in `available_outputs`.  
- Ensure `source_rows` are accessible for publication.  

**Constraints / Guardrails**  
- **Order Dependency**: Expansions must occur in `store → account → period` sequence; deviations may invalidate prerequisites.  
- **Single-Step Reuse**: Each `expand-group` call is atomic and cannot be combined with other steps.  
- **Irreversible Failure**: Missing prerequisites (e.g., unexpanded groups) void the candidate.  

**Output**  
- `source_rows` available for publication, satisfying the deliverable.
