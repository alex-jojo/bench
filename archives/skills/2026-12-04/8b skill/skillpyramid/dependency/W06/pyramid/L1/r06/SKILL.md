---
name: dependency-w06-r06
description: |
  Provisional Skill: Product-Vela Acceptance via Joint Shaping and Bench Calibration
---

### Provisional Skill: Product-Vela Acceptance via Joint Shaping and Bench Calibration  

**Supported Rules:**  
- **Required Outputs for Product-Vela Acceptance:** The trajectory demonstrates that completing `shape_joint` and `calibrate_bench` suffices to meet the target `product-vela` acceptance rule. These two outputs are explicitly listed in the `available_outputs` after steps 1 and 3, respectively, and their completion triggers successful submission via `finish_work_order`.  
- **Submission Tool Applicability:** The `finish_work_order` tool is valid for product acceptance when the required outputs (`shape_joint`, `calibrate_bench`) are available, as confirmed by the terminal success and correct submission.  

**Observations Establish:**  
- The starting stock already includes `output:activate_joint`, which is not part of the required outputs for `product-vela`. This suggests that `activate_joint` is either redundant or used in a different context (e.g., a local order).  
- The sequence `shape_joint → inspect → calibrate_bench → finish_work_order` achieves the goal in 4 calls, exceeding the theoretical minimum of 3. This implies that the acceptance rule may not require all possible steps, and some operations (e.g., `form_core`, `treat_core`, `assemble_unit`) are optional or irrelevant to this specific target.  

**Untested Possibilities vs. Ruled Out Cases:**  
- **Untested Possibility:** The `product-vela` acceptance rule might allow alternative combinations of outputs (e.g., `calibrate_bench` alone or with other tools). However, the evidence here only confirms the success of `shape_joint` and `calibrate_bench`.  
- **Ruled Out Cases:** Steps like `form_core`, `treat_core`, or `assemble_unit` are not required for this trajectory, as their absence does not hinder success. Repeating completed operations (e.g., `shape_joint` again) would scrap the workpiece, but this was not attempted here.  

**Alternative Explanations:**  
- The `product-vela` rule might depend on implicit dependencies (e.g., `calibrate_bench` ensuring fixture readiness for `shape_joint`). However, the evidence does not confirm this.  
- The `inspect` step after `shape_joint` may have validated intermediate state compliance, but its exact role in the acceptance rule remains unspecified.  

**Applicability Scope:**  
This skill applies to product acceptance tasks where `product-vela` is the target and the starting stock includes `output:activate_joint`. It does not generalize to other targets (e.g., local orders) or scenarios requiring additional outputs like `form_core` or `package_unit`.

### Purpose
Produce the shaped joint and calibrated fixture outputs required for product-Vela acceptance.

### When to Use
When the target output is `product-vela` and the starting stock includes `output:activate_joint`.

### Inputs / Expected Context
- `output:activate_joint` must be present in starting_stock.

### Workflow
1. [reuse skill: reuse-shape-joint | when: shape_joint required | provides: shaped joint]
2. Run the `inspect` tool to verify intermediate state compliance.
3. Run the `calibrate_bench` tool to produce `output:calibrate_bench`.
4. Run the `finish_work_order` tool to submit the product for acceptance.

### Verification
Check that `output:shape_joint` and `output:calibrate_bench` are available in `available_outputs` before submitting.

### Constraints / Guardrails
- This operation is single-use; repeating any completed operation will scrap the workpiece.
- Requires `output:activate_joint` to be present in starting_stock.
- The `inspect` step is mandatory for state validation, though not explicitly required by the acceptance rule.

### Output
- `output:shape_joint` from the joint-shaping station
- `output:calibrate_bench` from the fixture calibration station
- Successful submission via `finish_work_order` for product-Vela acceptance
