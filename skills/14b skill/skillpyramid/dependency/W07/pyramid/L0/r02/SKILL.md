---
name: dependency-w07-r02
description: |
  Provisional Skill: Form Core Output Production
---

### Provisional Skill: Form Core Output Production

**Established Rules:**
- The `form_core` tool is required to produce the `output:form_core` when it is not present in the starting stock. This was confirmed by the successful execution of `form_core` in Step 2, which added the required output to `available_outputs`.
- Inspection (`inspect`) is necessary to verify the presence of required outputs and completed operations before submission. This was done in Steps 1 and 3 to confirm the availability of `output:form_core` and track progress.
- The `finish_work_order` tool is the correct submission method for local orders targeting a single named output (e.g., `output:form_core`), as demonstrated in Step 4.

**Untested Possibilities vs. Ruled-Out Cases:**
- **Untested:** Whether other tools (e.g., `treat_core`, `assemble_unit`) could be omitted in this scenario. The starting stock already included `output:treat_core`, but its relevance to the target (`output:form_core`) was not evaluated here.
- **Ruled Out:** The need to repeat `form_core` or use `deliver` for submission. Repeating `form_core` would scrap the workpiece, and `deliver` was unnecessary since the target was a local order, not a product requiring full acceptance rules.

**Unresolved Cases:**
- This single example does not confirm whether `form_core` is universally required for all instances targeting `output:form_core` (e.g., if starting stock already includes it). Alternative explanations (e.g., prior processing steps) remain plausible in other contexts.
