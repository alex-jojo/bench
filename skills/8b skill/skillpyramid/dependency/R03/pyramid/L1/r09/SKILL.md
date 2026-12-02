---
name: dependency-r03-r09
description: |
  Skill: Dictionary Attachment with Account Expansion via reusable expand-account
---

### Skill: Dictionary Attachment with Account Expansion  
**Supported Rule**: [reuse skill: expand-account | when: account expansion required | provides: account_expanded], then use `load_dictionary` to attach the account dictionary. Once `dictionary_attached` is available, publish the worksheet to fulfill the work order.  

**Applicability**:  
- **Required when**: The work order demands `dictionary_attached` as the deliverable (e.g., "Dictionary handoff").  
- **Triggers**: `dictionary_attached` is not in `available_outputs` initially or after prior operations.  
- **Validation**: The trajectory confirms `expand_account` (step 1) and `load_dictionary` (step 2) produce `dictionary_attached` (step 3), enabling publication (step 4) with a successful outcome.  

**Unresolved Cases**:  
- **Alternative Paths**: If `dictionary_attached` is already present (e.g., from supplier input), `load_dictionary` would void the worksheet (per tool rules). This case is not tested here.  
- **Order Dependencies**: Expanding groups like `period_expanded` or `store_expanded` may be prerequisites for other tools, but this trajectory does not require them for the dictionary task.  

**Evidence Rules Out**:  
- Using `load_dictionary` after `dictionary_attached` is already present would void the worksheet.  
- Publishing before `dictionary_attached` is available would fail (not tested here but implied by tool constraints).  

**Caveat**: This rule applies to work orders explicitly requiring `dictionary_attached`. Other deliverables (e.g., `store_totals`) may need different steps.  

**Trajectory Reference**: `R09` (synthetic, optimal calls: 3, actual calls: 5).
