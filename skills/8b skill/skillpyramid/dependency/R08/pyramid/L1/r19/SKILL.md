---
name: dependency-r08-r19
description: |
  Ensures dictionary attachment before publication with group expansion prerequisite
---

### Provisional Skill: Dictionary Attachment Before Publication

**Purpose**  
Guarantees the `dictionary_attached` output is available before `publish` by first expanding required groups to unlock necessary keys.

**When to Use**  
When the deliverable requires `dictionary_attached` and group expansions (e.g., `period_expanded`, `account_expanded`) are prerequisites for dictionary attachment.

**Inputs / Expected Context**  
- A group name (e.g., `period`, `account`, `store`) to expand.  
- The worksheet must contain the supplier's batch and any prerequisite outputs (e.g., `account_index`).  
- No prior expansion of the same group may have been applied by the supplier or during this order.

**Workflow**  
1. [reuse skill: expand-group-to-materialize-key | when: group expansion required | provides: expanded group key]  
   - Apply the appropriate expansion tool (`expand_period`, `expand_account`, or `expand_store`) to materialize the group's key output.  
2. Verify the expanded output (e.g., `period_expanded`) is available in `available_outputs`.  
3. If `dictionary_attached` is missing, execute `load_dictionary` to attach the account dictionary.  
4. Confirm `dictionary_attached` is present before calling `publish`.

**Verification**  
Check that `dictionary_attached` and the expanded group key (e.g., `period_expanded`) are both in `available_outputs` before proceeding to publication.

**Constraints / Guardrails**  
- **Single-use**: Reapplying group expansion on the same group voids the candidate.  
- **Prerequisites**: Ensure prerequisite outputs (e.g., `account_index`) are available before expansion.  
- **Irreversibility**: Failed expansions or missing prerequisites permanently void the candidate.  

**Output**  
The `dictionary_attached` output and expanded group key, ensuring all prerequisites for publication are met.
