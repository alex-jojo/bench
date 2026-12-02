---
name: dependency-w06-r10
description: |
  Sequential Processing for Product Delivery using reuse-shape-joint
---

### Purpose
Produce the final product by sequentially executing required operations, including the reuse of shape-joint skill for joint shaping.

### When to Use
When the target output is `output:deliver` and the `output:activate_joint` is available in starting_stock.

### Inputs / Expected Context
- `output:activate_joint` must be present in starting_stock.

### Workflow
1. Execute the `treat_core` tool to generate `output:treat_core`.
2. Execute the `form_core` tool to generate `output:form_core`.
3. [reuse skill: reuse-shape-joint | when: `output:activate_joint` is available | provides: `output:shape_joint`]
4. Execute the `calibrate_bench` tool to generate `output:calibrate_bench`.
5. Execute the `assemble_unit` tool to generate `output:assemble_unit`.
6. Execute the `tune_unit` tool to generate `output:tune_unit`.
7. Execute the `package_unit` tool to generate `output:package_unit`.
8. Execute the `deliver` tool to complete the product delivery.

### Verification
Check that `output:treat_core`, `output:form_core`, `output:shape_joint`, `output:calibrate_bench`, `output:assemble_unit`, `output:tune_unit`, and `output:package_unit` are available in `available_outputs`.

### Constraints / Guardrails
- This operation is single-use; repeating steps after success will scrap the workpiece.
- Requires `output:activate_joint` to be present in starting_stock.

### Output
- `output:deliver` produced by the delivery tool.
