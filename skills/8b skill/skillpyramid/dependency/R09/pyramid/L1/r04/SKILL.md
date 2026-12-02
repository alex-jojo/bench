---
name: dependency-r09-r04
description: |
  Attach dictionary and publish after group expansion
---

### Skill: Dictionary Attachment with Group Expansion

**Purpose**  
Attach the account dictionary to the worksheet after ensuring the account group is expanded, then publish the completed worksheet.

**When to Use**  
- When the deliverable requires `dictionary_attached`  
- After confirming `account_expanded` is available via group expansion  
- When `base_worksheet` is present as a prerequisite  

**Inputs / Expected Context**  
- `base_worksheet` (supplied as starting stock)  
- Optional: `account_index` (if missing, triggers group expansion)  

**Workflow**  
1. **Check prerequisites**: Use `inspect` to confirm `base_worksheet` is available.  
2. **Expand account group**: If `account_expanded` is missing, apply:  
   ```text  
   [reuse skill: expand-group | when: account expansion needed | provides: account_expanded]  
   ```  
3. **Load dictionary**: Execute `load_dictionary` to produce `dictionary_attached`.  
4. **Publish**: Confirm `dictionary_attached` is achieved, then call `publish` to finalize.  

**Verification**  
- Validate `dictionary_attached` appears in available outputs.  
- Ensure `publish` completes without voiding the worksheet.  

**Constraints / Guardrails**  
- Requires `base_worksheet` to function; fails without it.  
- Group expansion is mandatory for `dictionary_attached` workflows.  
- Does not handle intermediate steps like `mapped_rows` or `store_totals`.  

**Output**  
- `dictionary_attached` (final deliverable)  
- `account_expanded` (intermediate output from group expansion)
