---
name: dependency-w06-r04
description: |
  Directly shape a joint from activated stock using the shape-joint skill
---

### Provisional Skill: Direct Joint Shaping from Activated Stock  
**Supported Rules**:  
- Reuse the `reuse-shape-joint` skill to produce `output:shape_joint` when `output:activate_joint` is available in starting_stock.  
- Use `finish_work_order` for local orders targeting `output:shape_joint` as it matches the acceptance rule.  

**Observations**:  
- Confirmed `shape_joint` completes successfully with `output:activate_joint` present, producing `output:shape_joint` via the reusable `reuse-shape-joint` skill.  
- Inspection validates `output:shape_joint` availability, and submission accepts the workpiece without further processing.  

**Unresolved Cases**:  
- No evidence addresses scenarios requiring calibration or tuning after joint shaping.  
- Role of `output:activate_joint` in other workflows (e.g., assembly) remains untested.  

**Applicability**:  
Applies to work orders targeting `output:shape_joint` with `output:activate_joint` in starting_stock. Does not generalize to product orders or workflows needing downstream steps.  

**Caveats**:  
Single successful trajectory does not account for potential resource constraints or tool-specific rules in alternative scenarios.  

### Workflow
1. [reuse skill: reuse-shape-joint | when: `output:activate_joint` is available | provides: `output:shape_joint`]

### Verification
Check that `output:shape_joint` appears in `available_outputs` after execution.

### Constraints / Guardrails
- Single-use operation: Repeating after success will scrap the workpiece.
- Requires `output:activate_joint` to be present in starting_stock.

### Output
- `output:shape_joint` produced by the joint-shaping station.
