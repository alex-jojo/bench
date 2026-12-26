---
name: dependency-r04-r19
description: |
  Provisional Skill: Dictionary Attachment Requirement
---

### Provisional Skill: Dictionary Attachment Requirement

**Observations:**
- Trajectory **R19** failed publication because the required output `dictionary_attached` was never produced.
- The `load_dictionary` tool, which produces `dictionary_attached`, was not called during the episode.
- Inspection steps confirmed the absence of `dictionary_attached` in available outputs until termination.

**Supported Rule:**
- To satisfy a work order targeting `dictionary_attached`, the `load_dictionary` tool **must** be applied. This is the only way to generate the required output.

**Applicability:**
- This rule applies when the target deliverable explicitly requires `dictionary_attached` and the starting_stock does not already include it.

**Unresolved Cases:**
- The trajectory does not test whether `load_dictionary` requires prerequisites (e.g., prior expansions or mappings). Alternative explanations (e.g., needing `account_expanded` first) remain possible but unverified.

**Key Evidence:**
- In R19, the final publication attempt failed despite completing `expand_period` and inspecting the worksheet. The missing `dictionary_attached` directly caused the rejection.
