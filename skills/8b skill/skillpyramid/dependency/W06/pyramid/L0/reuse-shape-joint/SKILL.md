---
name: reuse-shape-joint
description: |
  Reuse the shape-joint skill to produce shape_joint output when activate_joint is available
---

### Purpose
Produce the shaped joint output by reusing the shape-joint skill when an activated joint is available.

### When to Use
When the target output is `output:shape_joint` and the `output:activate_joint` is available in starting_stock.

### Inputs / Expected Context
- `output:activate_joint` must be present in starting_stock.

### Workflow
1. [reuse skill: shape-joint | when: `output:activate_joint` is available | provides: `output:shape_joint`]

### Verification
Check that `output:shape_joint` is available in `available_outputs` after execution.

### Constraints / Guardrails
- This operation is single-use; repeating it after success will scrap the workpiece.
- Requires `output:activate_joint` to be present in starting_stock.

### Output
- `output:shape_joint` produced by the joint-shaping station.
