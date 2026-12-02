---
name: dependency-r04-r11
description: |
  Expand Account Requires Mapped Rows and Store Expansion
---

### Provisional Skill: Expand Account Requires Mapped Rows and Store Expansion  
**Applicability**: The `expand_account` operation cannot be applied unless `mapped_rows` is available on the worksheet. Additionally, ensure `store_expanded` is available by reusing `expand-store` before proceeding.  

**Workflow**  
1. [reuse skill: expand-store | when: store grouping required | provides: store_expanded]  
2. Execute `expand_account` to open the exposed account group.  
3. Verify `account_expanded` is available in `available_outputs`.  
4. Publish the worksheet if `account_expanded` meets the deliverable criteria.  

**Constraints / Guardrails**  
- Requires `map_lines` to produce `mapped_rows` before `expand_account`.  
- Must reuse `expand-store` to ensure store grouping is expanded prior to account operations.  
- Processing is single-use: Reapplying `expand_account` voids the candidate.  

**Output**  
The `account_expanded` output, ready for publication if it matches the deliverable requirement.
