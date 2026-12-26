---
name: dependency-r11-r09
description: |
  Attach dictionary and reuse group expansion from shared skill
---

### Provisional Skill: Dictionary Attachment with Group Expansion  
**Purpose**  
Attach the account dictionary and leverage the shared group expansion capability to fulfill deliverables requiring both dictionary handoff and group materialization.  

**When to Use**  
Use this skill when the deliverable requires `dictionary_attached` and a single group expansion (account, store, or period). It is applicable for workflows needing dictionary attachment as a prerequisite for group expansion.  

**Inputs / Expected Context**  
- The worksheet must contain the supplier's batch and `base_worksheet`.  
- The required output must include `dictionary_attached` and one of `account_expanded`, `store_expanded`, or `period_expanded`.  
- No intermediate steps (e.g., mapping, indexing, aggregation) are required.  

**Workflow**  
1. **Reuse Group Expansion**:  
   [reuse skill: expand-group-output | when: group expansion needed | provides: expanded group output]  
2. **Attach Dictionary**:  
   - If `dictionary_attached` is missing, apply `load_dictionary` to attach the account dictionary.  
3. **Verify Outputs**: Confirm both `dictionary_attached` and the target expanded group output are in `available_outputs`.  
4. **Publish Worksheet**: Finalize the deliverable by publishing the worksheet.  

**Verification**  
- Check that `dictionary_attached` and the required expanded group output (e.g., `account_expanded`) are in `available_outputs`.  
- Confirm publication succeeds with no missing prerequisites or errors.  

**Constraints / Guardrails**  
- Only supports one group expansion per deliverable.  
- Dictionary attachment is mandatory for group expansion workflows.  
- The expanded group must be the sole deliverable; additional outputs are not supported.  

**Output**  
- The `dictionary_attached` output materialized on the worksheet.  
- The specified expanded group output (`account_expanded`, `store_expanded`, or `period_expanded`) materialized.  
- The worksheet published with the deliverable fulfilled.
