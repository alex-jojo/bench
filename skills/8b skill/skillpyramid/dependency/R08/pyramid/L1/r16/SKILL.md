---
name: dependency-r08-r16
description: |
  Provisional Skill: **Precedence of `load_dictionary` Before `map_lines` with Group Expansion**
---

### Provisional Skill: **Precedence of `load_dictionary` Before `map_lines` with Group Expansion**

**Purpose**  
Ensure `load_dictionary` is executed before `map_lines` to prevent failures, while incorporating group expansion as a prerequisite for dictionary attachment.

**When to Use**  
When `map_lines` is required for reporting line assignment, and group expansion (e.g., `account_expanded`, `period_expanded`) is necessary to unlock prerequisites for dictionary attachment.

**Inputs / Expected Context**  
- A group name (e.g., `account`, `period`, `store`) to expand.  
- The worksheet must contain the supplier's batch and prerequisite outputs like `account_index`.  
- No prior expansion of the same group by the supplier or during this order.  

**Workflow**  
1. [reuse skill: expand-group-to-materialize-key | when: group expansion required | provides: expanded group key]  
   Expand the target group (e.g., `account`, `period`, `store`) to materialize its key output (e.g., `account_expanded`).  
2. Execute `load_dictionary` to attach the account dictionary.  
3. Verify `dictionary_attached` is present in `available_outputs`.  
4. Proceed to `map_lines` to assign reporting lines, ensuring prerequisites are met.  

**Verification**  
Confirm `dictionary_attached` is available after `load_dictionary` and that the expanded group key (e.g., `account_expanded`) is present in `available_outputs`.  

**Constraints / Guardrails**  
- **Single-use**: Reusing the same group expansion voids the candidate.  
- **Prerequisites**: Ensure group expansion and `account_index` are completed before `load_dictionary`.  
- **Irreversibility**: Failed expansions or missing prerequisites permanently void the candidate.  

**Output**  
A validated workflow ensuring `load_dictionary` precedes `map_lines` and group expansion is completed to unlock dictionary attachment.
