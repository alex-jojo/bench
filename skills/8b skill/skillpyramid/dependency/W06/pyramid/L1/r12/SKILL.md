---
name: dependency-w06-r12
description: |
  Provisional Skill: Shaped Joint Output Requires Activated Joint Prerequisite
---

### Provisional Skill: Shaped Joint Output Requires Activated Joint Prerequisite

**Purpose**  
Produce the shaped joint output by reusing the `reuse-shape-joint` skill when an activated joint is available.

**When to Use**  
When the target output is `output:shape_joint` and the `output:activate_joint` is available in starting_stock.

**Inputs / Expected Context**  
- `output:activate_joint` must be present in starting_stock.  
- The `reuse-shape-joint` skill must be available for reuse.

**Workflow**  
1. [reuse skill: reuse-shape-joint | when: `output:activate_joint` is available | provides: `output:shape_joint`]  
   Delegate the joint-shaping operation to the canonical `reuse-shape-joint` skill, which produces `output:shape_joint` using the activated joint prerequisite.

**Verification**  
Check that `output:shape_joint` is available in `available_outputs` after the reuse operation completes.

**Constraints / Guardrails**  
- This operation is single-use; repeating it after success will scrap the workpiece.  
- Requires `output:activate_joint` to be present in starting_stock.  
- The `reuse-shape-joint` skill must be properly implemented and accessible for reuse.

**Output**  
- `output:shape_joint` produced via the reusable joint-shaping operation.
