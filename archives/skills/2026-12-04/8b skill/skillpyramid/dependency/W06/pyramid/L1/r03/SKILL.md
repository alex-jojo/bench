---
name: activate-joint
description: |
  Produce the activated joint output using the joint-activation station after shaping the joint.
---

### Purpose
Generate the activated joint output by executing the `activate_joint` tool, which requires a pre-shaped joint from the `reuse-shape-joint` skill.

### When to Use
When the target output is `output:activate_joint` and a shaped joint (`output:shape_joint`) is available in starting_stock.

### Inputs / Expected Context
- `output:shape_joint` must be present in starting_stock from prior processing.

### Workflow
1. [reuse skill: reuse-shape-joint | when: `output:shape_joint` is needed | provides: `output:shape_joint`]
2. Execute the `activate_joint` tool to generate `output:activate_joint`.

### Verification
Check that `output:activate_joint` is available in `available_outputs` after step 2.

### Constraints / Guardrails
- This operation is single-use; repeating it after success will scrap the workpiece.
- Requires `output:shape_joint` to be present in starting_stock.

### Output
- `output:activate_joint` produced by the joint-activation station.
