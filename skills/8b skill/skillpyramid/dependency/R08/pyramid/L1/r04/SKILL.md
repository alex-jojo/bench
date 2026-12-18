---
name: dependency-r08-r04
description: |
  Skill: Dictionary Attachment with Group Expansion
---

### Skill: Dictionary Attachment with Group Expansion  
**Purpose**  
Attach an account dictionary to the workbook and publish the deliverable, leveraging group expansion to ensure prerequisite outputs are available.

**When to Use**  
When the deliverable requires `dictionary_attached` and the worksheet contains the supplier's batch, `base_worksheet`, and `account_index`. This skill ensures group expansion is performed before dictionary attachment to satisfy prerequisites.

**Inputs / Expected Context**  
- `base_worksheet` with supplier's batch.  
- `account_index` to enable group expansion.  
- No prior expansion of the same group (e.g., `account_expanded`) applied by the supplier or during this order.  

**Workflow**  
1. [reuse skill: expand-group-to-materialize-key | when: account group needed | provides: account_expanded]  
2. Call `load_dictionary` to attach the account dictionary.  
3. Call `publish` to finalize the `dictionary_attached` deliverable.  

**Verification**  
Confirm `account_expanded` is available in `available_outputs` after expansion. Validate `dictionary_attached` is published successfully with minimal steps.  

**Constraints / Guardrails**  
- **Single-use**: Reapplying expansion on the same group voids the candidate.  
- **Prerequisites**: `account_index` must be present before expansion.  
- **Irreversibility**: Failed expansions or missing prerequisites permanently void the candidate.  

**Output**  
The `dictionary_attached` deliverable, produced via group expansion and dictionary attachment, satisfying the required task state.
