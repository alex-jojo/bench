---
name: dependency-r01-r19
description: |
  Ensure dictionary attachment precedes publication to avoid rejection
---

### Provisional Skill: **Dictionary Attachment Precedence**

**Purpose**  
Guarantee the `load_dictionary` tool is called before `publish` to prevent publication rejection due to missing `dictionary_attached` output.

**When to Use**  
Apply this skill when the deliverable requires `dictionary_attached` as a prerequisite for publication. It ensures the dictionary is attached before any publish operation, avoiding workflow failures.

**Inputs / Expected Context**  
- The worksheet must contain the supplier's batch (`base_worksheet`).  
- The deliverable must explicitly require `dictionary_attached` (e.g., "dictionary handoff" work orders).  
- No additional grouping or mapping steps are required for the deliverable.  

**Workflow**  
1. **Load Dictionary**: Call `load_dictionary` to attach the dictionary and produce `dictionary_attached`.  
2. **Reuse Group Expansion**: [reuse skill: expand-group-publish | when: group expansion required | provides: expanded group + publication]  
   - This step ensures the expanded group (e.g., `period_expanded`, `store_expanded`, or `account_expanded`) is materialized and the worksheet is published.  
3. **Verify Prerequisites**: Confirm `dictionary_attached` is in `available_outputs` before invoking `publish`.  

**Verification**  
- Check `available_outputs` contains `dictionary_attached` after `load_dictionary`.  
- Validate publication succeeds with `task_success`: `true` and `publication_accepted`: `true`.  

**Constraints / Guardrails**  
- **Prerequisite Enforcement**: This skill must be used only when `dictionary_attached` is a mandatory output for publication.  
- **No Redundancy**: Avoid calling `load_dictionary` outside this skill's workflow to prevent unnecessary steps.  
- **Group Expansion Dependency**: The `expand-group-publish` skill must be used in conjunction with this skill to ensure correct sequencing.  

**Output**  
- The `dictionary_attached` output is available in `available_outputs`.  
- The worksheet is published, fulfilling the deliverable with all required prerequisites met.
