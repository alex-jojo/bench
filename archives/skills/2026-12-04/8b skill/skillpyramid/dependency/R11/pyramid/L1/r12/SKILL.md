---
name: dependency-r11-r12
description: |
  Ensure dictionary attachment and group expansion prerequisites for indexing
---

### Dependency on Dictionary and Group Expansion for Indexing

**Purpose**  
Guarantee that both the dictionary is attached and the required group expansion is completed before executing `index_accounts`.

**When to Use**  
Use this skill when the target deliverable requires `account_index` and the workflow depends on group expansion (account, store, or period) as a prerequisite. It ensures both dictionary attachment and group expansion are fulfilled before indexing.

**Inputs / Expected Context**  
- The worksheet must contain the supplier's batch and any prerequisite outputs.  
- The required output must be `account_index`, and the workflow must involve group expansion (account, store, or period).  
- The `expand-group-output` skill must be available for group expansion.  

**Workflow**  
1. **Reuse Group Expansion**:  
   [reuse skill: expand-group-output | when: group expansion required | provides: expanded group output]  
2. **Attach Dictionary**:  
   - Execute `load_dictionary` to ensure `dictionary_attached` is present in the worksheet.  
3. **Verify Prerequisites**:  
   - Confirm both `dictionary_attached` and the expanded group output are in `available_outputs`.  
4. **Proceed with Indexing**:  
   - Execute `index_accounts` only after all prerequisites are satisfied.  

**Verification**  
- Check that `dictionary_attached` and the expanded group output (e.g., `account_expanded`) are present in `available_outputs`.  
- Confirm `index_accounts` executes without voiding the candidate.  

**Constraints / Guardrails**  
- Requires explicit group expansion via `expand-group-output` before indexing.  
- Fails if dictionary is unattached or group expansion is incomplete.  
- Does not handle workflows requiring multiple expansions or intermediate steps.  

**Output**  
- The `account_index` output generated via `index_accounts` after fulfilling all prerequisites.  
- The worksheet with updated `available_outputs` and no voided candidates.
