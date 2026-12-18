---
name: dependency-r03-r20
description: |
  Prioritize Required Output Availability Before Aggregation
---

### Provisional Skill: **Prioritize Required Output Availability Before Aggregation**

**Purpose**  
Ensure required outputs (e.g., `source_rows`) are available before performing aggregation to avoid conflicts during publication.

**When to Use**  
Use this skill when the target deliverable (e.g., `source_rows`) is explicitly required and the workflow includes expansion steps that may implicitly generate it.  

**Inputs / Expected Context**  
- The worksheet must contain the base worksheet and any required preconditions (e.g., `dictionary_attached` for account expansion).  
- The group to expand must be specified (store, account, or period).  

**Workflow**  
1. [reuse skill: expand-group | when: expand period | provides: expanded period]  
2. Verify `source_rows` is available in `available_outputs` after expansion.  
3. If `source_rows` is present, proceed to publish directly.  
4. If `source_rows` is not present, perform mapping (`map_lines`) and aggregation (`aggregate`) as needed.  

**Verification**  
Confirm `source_rows` is present in `available_outputs` before aggregation. If it is, aggregation is skipped to prevent overwriting.  

**Constraints / Guardrails**  
- This skill depends on `expand-group` for group expansion and assumes expansion steps may generate `source_rows`.  
- Aggregation (`store_totals`) is only performed if `source_rows` is not available post-expansion.  

**Output**  
The worksheet meets the requested deliverable if `source_rows` is available; otherwise, mapped rows and totals are prepared for publication.
