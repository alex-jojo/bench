---
name: dependency-w06-r19
description: |
  Provisional Skill: Form core only if needed, then activate joint and shape it for unit assembly.
---

### Purpose
Produce a product-vela-ready unit by forming the core when necessary, activating and shaping the joint, and assembling the unit.

### When to Use
When starting_stock contains `treat_core` (optional), and `activate_joint` is required for joint shaping. Use `reuse-shape-joint` for the joint-shaping step.

### Inputs / Expected Context
- `treat_core` (optional) in starting_stock to skip `form_core`.
- `output:activate_joint` must be available for joint shaping.

### Workflow
1. [reuse skill: reuse-shape-joint | when: `output:activate_joint` is available | provides: `output:shape_joint`]
2. If `treat_core` is missing, run `form_core` to produce `output:form_core`.
3. Run `assemble_unit` to produce `output:assemble_unit`.
4. Run `tune_unit` to produce `output:tune_unit`.
5. Run `package_unit` to produce `output:package_unit`.
6. Submit via `deliver` when all product-vela acceptance outputs are available.

### Verification
Check `available_outputs` for `shape_joint`, `assemble_unit`, `tune_unit`, and `package_unit` before submission.

### Constraints / Guardrails
- `form_core` is optional; skip if `treat_core` is in starting_stock.
- `reuse-shape-joint` must succeed before `assemble_unit`.
- All product-vela acceptance outputs must be present for `deliver`.

### Output
- `output:package_unit` ready for delivery via `deliver`.
