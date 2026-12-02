---
name: dependency-r09-r19
description: |
  Provisional Skill: Dictionary Attachment and Publication Timing with Group Expansion Reuse
---

### Provisional Skill: Dictionary Attachment and Publication Timing

**Purpose**  
Ensure `load_dictionary` is executed before `publish` and validate outputs via `inspect`, while reusing the `expand-group` skill for group expansion tasks.

**When to Use**  
- When dictionary attachment is required for publication.  
- When group expansion (store, period, or account) is part of the workflow.  

**Inputs / Expected Context**  
- A worksheet requiring `dictionary_attached` for publication.  
- A need to expand a group (store, period, or account) using the `expand-*` tool.  

**Workflow**  
1. **Inspect Worksheet**: Use `inspect` to confirm missing outputs like `dictionary_attached` or unexpanded groups.  
2. **Load Dictionary**: Execute `load_dictionary` to attach the dictionary if missing.  
3. **Expand Group (if needed)**:  
   [reuse skill: expand-group | when: group expansion required | provides: expanded group output]  
4. **Validate State**: Re-inspect to ensure prerequisites (e.g., `dictionary_attached`, expanded groups) are met.  
5. **Publish**: Call `publish` only after all dependencies are satisfied.  

**Verification**  
- Confirm `dictionary_attached` exists via `inspect`.  
- Validate expanded group outputs (e.g., `store_expanded`, `period_expanded`, `account_expanded`) if group expansion was performed.  
- Ensure `publish` succeeds without rejected trajectories.  

**Constraints / Guardrails**  
- `load_dictionary` is mandatory for publication; no indirect fulfillment via other tools.  
- Group expansion must use `expand-group` instead of direct `expand-*` tools.  
- Reuse `expand-group` only when group expansion is explicitly required.  

**Output**  
- `dictionary_attached` for publication readiness.  
- Expanded group outputs (e.g., `store_expanded`, `period_expanded`, `account_expanded`) if applicable.
