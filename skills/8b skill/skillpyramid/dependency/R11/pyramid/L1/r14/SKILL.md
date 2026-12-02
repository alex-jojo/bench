---
name: dependency-r11-r14
description: |
  Prevent redundant tool application by reusing expand-group-output for group expansion checks
---

### Provisional Skill: **Avoid Redundant Tool Application When Outputs Are Already Available**

**Purpose**  
Prevent irreversible failures by checking if required outputs (like `dictionary_attached`) are already present in `available_outputs` or `starting_stock` before applying tools. When outputs are missing, delegate to the shared `expand-group-output` skill to handle group expansions.

**When to Use**  
Use this skill when verifying prerequisite outputs for workflows that rely on group expansions (account, store, or period). It ensures tools like `load_dictionary` are only applied when necessary.

**Inputs / Expected Context**  
- The worksheet's `available_outputs` or `starting_stock` must be inspected for required outputs.  
- The workflow must involve group expansions that could be handled by `expand-group-output`.  

**Workflow**  
1. **Inspect Outputs**: Use `inspect` to confirm if the target output (e.g., `dictionary_attached`) is already in `available_outputs` or `starting_stock`.  
2. **Conditional Expansion**:  
   - If the output is missing, invoke `[reuse skill: expand-group-output | when: group expansion needed | provides: expanded group output]` to generate it.  
   - If the output is present, skip redundant tool application.  
3. **Verify State**: Confirm no irreversible failures occur by ensuring prerequisites are met before applying tools.  

**Verification**  
- Check that no redundant tool calls (e.g., `load_dictionary`) are made when outputs are already available.  
- Validate that `expand-group-output` is used only when necessary to generate missing expanded group outputs.  

**Constraints / Guardrails**  
- Only applies to outputs that can be generated via `expand-group-output` (e.g., `account_expanded`, `store_expanded`, `period_expanded`).  
- Does not handle tools unrelated to group expansions (e.g., `map_lines`, `aggregate`).  
- Requires explicit inspection of `available_outputs` before tool application.  

**Output**  
- The worksheet state remains consistent without redundant tool failures.  
- Missing expanded group outputs are generated via `expand-group-output` when needed.
