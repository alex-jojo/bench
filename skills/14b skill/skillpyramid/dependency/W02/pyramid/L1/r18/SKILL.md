---
name: dependency-w02-r18
description: |
  Provisional Skill: Product-Luma Assembly Requirements
---

### Provisional Skill: Product-Luma Assembly Requirements

**Observed Conditions**  
The trajectory shows that completing `treat_core`, `shape_joint`, `calibrate_bench`, and `form_core` (4 steps) with available outputs `[output:activate_joint, output:treat_core, output:shape_joint, output:calibrate_bench, output:form_core]` did **not** satisfy the product-luma acceptance rule. Submission via `finish_work_order` failed with `publication_rejected`, indicating missing prerequisites for qualification.

**Established Rules**  
- **Required Outputs**: At least 5 distinct outputs are needed for product-luma (per `new_required_outputs_total:5` in terminal state). The 4 completed steps (`treat_core`, `shape_joint`, `calibrate_bench`, `form_core`) plus the pre-existing `output:activate_joint` account for 5 outputs, but submission still failed. This suggests **additional dependencies** beyond mere output count.  
- **Order of Operations**: The sequence of steps executed (`treat_core` → `shape_joint` → `calibrate_bench` → `form_core`) may not align with the required processing order for acceptance.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Ruled Out**: The assumption that `output:activate_joint` (pre-existing) + 4 processed outputs suffice for product-luma is invalid. The failure implies **missing or misordered steps** (e.g., `assemble_unit`, `package_unit`, or `tune_unit` may be required).  
- **Untested**: Whether reordering steps (e.g., calibrating the bench before shaping the joint) or adding unexecuted tools (e.g., `assemble_unit`) would resolve the rejection.  

**Alternative Explanations**  
- The product-luma acceptance rule may require **specific combinations** of outputs (e.g., `form_core` + `tune_unit`), not just their presence.  
- The `finish_work_order` tool might require a **distinct output** (e.g., `output:assemble_unit`) that was never produced in this trajectory.  

**Actionable Insight**  
To qualify a product-luma, ensure all required outputs are both present **and** processed in a valid sequence. The failure here highlights the need to verify both completeness and order of operations, particularly for tools not yet executed (e.g., `assemble_unit`, `package_unit`).

[reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation]
