---
name: dependency-r11-r04
description: |
  Provisional Skill: Direct Indexing with Pre-Attached Dictionary and Group Expansion
---

### Provisional Skill: Direct Indexing with Pre-Attached Dictionary and Group Expansion  
**Purpose**  
Produce the `account_index` output by directly calling `index_accounts` when the `dictionary_attached` output is present, optionally using `expand-group-output` for group expansion if required.  

**When to Use**  
Use this skill when the `dictionary_attached` output is already present and the `base_worksheet` exists. It supports direct indexing or group expansion (account, store, or period) depending on the deliverable's requirements.  

**Inputs / Expected Context**  
- The `dictionary_attached` output must be present.  
- The `base_worksheet` must exist.  
- Optionally, a target group (account, store, or period) may be specified to trigger expansion via `expand-group-output`.  

**Workflow**  
1. **Check for Group Expansion**:  
   [reuse skill: expand-group-output | when: group expansion required | provides: expanded group output]  
   - If a target group (e.g., `account`, `store`, or `period`) is specified, invoke `expand-group-output` to generate the corresponding expanded output (e.g., `account_expanded`).  
2. **Index Accounts**:  
   - Call `index_accounts` to produce the `account_index` output, leveraging the pre-attached dictionary.  
3. **Verify Output**:  
   - Confirm `account_index` appears in `available_outputs`.  
4. **Publish Worksheet**:  
   - Immediately publish the worksheet to fulfill the deliverable, as no further processing is required.  

**Verification**  
- Ensure `account_index` is generated and published.  
- Validate that group expansion (if required) produces the correct expanded output (e.g., `account_expanded`).  

**Constraints / Guardrails**  
- Only supports direct indexing or single-group expansion.  
- Does not handle workflows requiring multiple expansions or intermediate steps.  
- The expanded output (e.g., `account_expanded`) must be the sole deliverable if expansion is used.  

**Output**  
- The `account_index` output materialized on the worksheet.  
- The worksheet published with the deliverable fulfilled.
