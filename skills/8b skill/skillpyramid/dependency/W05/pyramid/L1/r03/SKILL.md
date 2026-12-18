---
name: dependency-w05-r03
description: |
  Provisional Skill: Activated Joint Output Production with Core Formation Reuse
---

### Provisional Skill: Activated Joint Output Production with Core Formation Reuse  
**Purpose**  
Produce the `output:activate_joint` output while reusing the `treat-core-formation` skill for core treatment as part of shared processing steps.

**When to Use**  
When a work order requires `output:activate_joint` as a deliverable, optionally integrated with core formation workflows that need `output:treat_core`.

**Inputs / Expected Context**  
- Starting stock must include any required prerequisites (none for this atomic step).  
- Work units available for processing (`treat_core` consumes 2 work units, `activate_joint` consumes 1 work unit).

**Workflow**  
1. [reuse skill: treat-core-formation | when: core treatment required | provides: output:treat_core]  
2. Execute `activate_joint` tool to generate `output:activate_joint`.  
3. Perform `inspect` to confirm output availability and validate processing.  
4. Use `finish_work_order` to submit `output:activate_joint` if no further steps are required.  

**Verification**  
- `inspect` confirms both `output:treat_core` (from reused skill) and `output:activate_joint` are added to `available_outputs`.  
- `finish_work_order` succeeds if `output:activate_joint` is the sole target.  

**Constraints / Guardrails**  
- Cannot be repeated; repeating scrapes the workpiece.  
- Requires 3 work units (2 for `treat_core`, 1 for `activate_joint`); insufficient units prevent processing.  
- Only valid for workflows targeting `output:activate_joint` directly or as part of integrated core-joint workflows.  

**Output**  
`output:activate_joint` produced via the `activate_joint` tool, with `output:treat_core` reused from the `treat-core-formation` skill.
