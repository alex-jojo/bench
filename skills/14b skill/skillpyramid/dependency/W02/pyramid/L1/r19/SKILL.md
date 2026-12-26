---
name: dependency-w02-r19
description: |
  Provisional Skill: Product-Nova Assembly Workflow
---

### Provisional Skill: Product-Nova Assembly Workflow

**Established Rules from Observations:**
- **Required Outputs for Product-Nova:** The trajectory shows that completing `treat_core`, `form_core`, `shape_joint`, `calibrate_bench`, and `assemble_unit` is **insufficient** for product acceptance (submission failed at step 6). The `finish_work_order` tool requires all outputs in the product-nova acceptance rule, which likely includes additional steps not yet executed.
- **Available Outputs at Submission:** At the time of submission, the workpiece had `output:assemble_unit` and other intermediate outputs, but lacked the final `product-nova` output. This implies missing dependencies (e.g., `package_unit`, `tune_unit`, or `deliver`-specific outputs) or unmet acceptance criteria.

**Untested Possibilities vs. Ruled-Out Cases:**
- **Ruled Out:** The sequence of steps up to `assemble_unit` (steps 1–5) does **not** satisfy the product-nova acceptance rule. Repeating these steps or reordering them would not resolve the failure without addressing missing dependencies.
- **Untested:** The trajectory does not confirm whether adding `package_unit`, `tune_unit`, or `deliver` would fulfill the acceptance rule. It also does not rule out the need for `inspect` to validate intermediate outputs before submission.

**Alternative Explanations Preserved:**
- The product-nova acceptance rule might require **all** outputs from `form_core` → `treat_core` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `package_unit` → `tune_unit`, with `deliver` or `finish_work_order` as the final step.
- The failure could stem from **missing prerequisites** (e.g., `calibrate_bench` not being required for `assemble_unit`) or **incorrect sequencing** of operations (e.g., `assemble_unit` before `treat_core`).

**Actionable Insight:**  
To achieve product-nova acceptance, ensure all outputs in the acceptance rule are completed in the correct order, and validate with `inspect` before final submission. The current trajectory suggests at least one additional processing step (e.g., `package_unit` or `tune_unit`) is required. Before executing any tool, [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation] to confirm required inputs are present.
