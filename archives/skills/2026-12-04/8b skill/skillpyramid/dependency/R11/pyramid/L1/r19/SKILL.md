---
name: dependency-r11-r19
description: |
  Provisional Skill: **Account Index Generation Requires Explicit Tool Invocation and Group Expansion**
---

### Provisional Skill: **Account Index Generation Requires Explicit Tool Invocation and Group Expansion**

**Purpose**  
Produce the `account_index` output by first expanding the account group via the shared `expand-group-output` skill and then invoking the `index_accounts` tool, ensuring all prerequisites are met before publication.

**When to Use**  
Use this skill when the deliverable requires the `account_index` output, which depends on the `account_expanded` intermediate state. It is applicable when the workflow explicitly demands the batch index linking source accounts to supplier record keys.

**Inputs / Expected Context**  
- The worksheet must contain the supplier's batch and any prerequisite outputs (e.g., `dictionary_attached`).  
- The deliverable explicitly requires the `account_index` output.  
- No intermediate steps (e.g., mapping, aggregation) are required for the deliverable.  

**Workflow**  
1. **Expand Account Group**:  
   [reuse skill: expand-group-output | when: need to expand account group | provides: account_expanded]  
   - Materialize `account_expanded` through the shared group expansion capability.  
2. **Validate Prerequisites**:  
   - Confirm `dictionary_attached` is present (if required) to ensure data readiness.  
3. **Generate Index**:  
   - Explicitly invoke `index_accounts` to produce `account_index`.  
4. **Verify Output**:  
   - Confirm `account_expanded` and `account_index` appear in `available_outputs`.  
5. **Publish Worksheet**:  
   - Immediately publish the worksheet to fulfill the deliverable.  

**Verification**  
- Check that `account_expanded` and `account_index` appear in `available_outputs`.  
- Confirm publication succeeds with no missing prerequisites or errors.  

**Constraints / Guardrails**  
- Requires explicit invocation of `index_accounts` to generate `account_index`.  
- Depends on `expand-group-output` to materialize `account_expanded` before indexing.  
- Does not handle workflows requiring multiple expansions or intermediate steps (e.g., mapping, aggregation).  

**Output**  
- The `account_index` materialized on the worksheet.  
- The worksheet published with the deliverable fulfilled.
