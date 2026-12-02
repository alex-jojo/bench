---
name: sequential-processing-product-delivery
description: |
  High-level pattern for executing required steps in a fixed order to meet product delivery acceptance rules
---

### Sequential Processing for Product Delivery

**Purpose**  
Define a structured workflow for executing prerequisite steps in a specific sequence to fulfill product delivery requirements.

**When to Use**  
For product/delivery orders requiring multiple sequential operations (core formation, joint activation, calibration, tuning, assembly, packaging) in a defined order. Applies to workflows where all outputs in the acceptance rule must be completed before submission.

**Inputs / Expected Context**  
- Starting stock containing foundational outputs like `treat_core`, `form_core`, or `activate_joint`  
- A work order targeting a product delivery requiring multiple outputs (e.g., `assemble_unit`, `calibrate_bench`, `package_unit`)  

**Workflow**  
1. **Core Preparation**: [reuse skill: direct-tool-application | when: form_core input is available | provides: form_core output]  
2. **Joint Activation**: [reuse skill: direct-tool-application | when: activate_joint input is available | provides: activate_joint output]  
3. **Joint Shaping**: [reuse skill: direct-tool-application | when: shape_joint input is available | provides: shape_joint output]  
4. **Calibration**: [reuse skill: direct-tool-application | when: calibrate_bench input is available | provides: calibrate_bench output]  
5. **Assembly**: Execute `assemble_unit` after `form_core` and `shape_joint`  
6. **Tuning**: [reuse skill: direct-tool-application | when: tune_unit input is available | provides: tune_unit output]  
7. **Packaging**: [reuse skill: direct-tool-application | when: package_unit input is available | provides: package_unit output]  
8. **Submission**: Use `deliver` for product delivery or `finish_work_order` for local targets  

**Verification**  
Confirm all required outputs (`assemble_unit`, `calibrate_bench`, `package_unit`, etc.) are in `available_outputs` before submission. Ensure no missing prerequisites (e.g., `calibrate_bench` for `tune_unit`) are required for the tool.  

**Constraints / Guardrails**  
- Steps must be executed in order; missing prerequisites (e.g., skipping `calibrate_bench`) cause failures  
- Single-use operations: Repeating a completed step scraps the workpiece  
- Submission requires all outputs in the acceptance rule to be fulfilled  
- Independent operations (e.g., `calibrate_bench` vs. `tune_unit`) may be reordered if prerequisites are met  

**Output**  
A fully processed product meeting delivery acceptance rules, ready for submission via `deliver` or `finish_work_order`.
