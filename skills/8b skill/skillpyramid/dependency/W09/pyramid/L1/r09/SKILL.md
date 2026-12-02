---
name: dependency-w09-r09
description: |
  Sequential Processing for Product Delivery with Core Treatment
---

### Sequential Processing for Product Delivery with Core Treatment  
**Purpose**  
Execute a sequence of operations to produce a deliverable product, including core treatment as a prerequisite for core formation.  

**When to Use**  
- When producing a product requiring sequential processing of core treatment, joint shaping, assembly, calibration, tuning, and packaging.  

**Inputs / Expected Context**  
- Starting stock must include `activate_joint` and `treat_core` (or have access to the `treat-core-operation` skill to generate `treat_core`).  
- No prior `output:treat_core` in starting stock unless explicitly allowed.  

**Workflow**  
1. [reuse skill: treat-core-operation | when: form_core prerequisite | provides: treat_core]  
2. **Core Formation**: Run `form_core` to produce the formed core.  
3. **Joint Shaping**: Run `shape_joint` to generate the shaped joint.  
4. **Assembly**: Run `assemble_unit` using the formed core and shaped joint.  
5. **Bench Calibration**: Run `calibrate_bench` to produce the calibrated fixture.  
6. **Unit Tuning**: Run `tune_unit` using the calibrated bench and assembled unit.  
7. **Packaging**: Run `package_unit` with all prior outputs.  
8. **Delivery**: Submit the final product via `deliver`.  

**Verification**  
- Confirm `output:treat_core` is in `available_outputs` after the `treat-core-operation` step.  
- Ensure all subsequent steps depend on prior outputs and complete successfully.  

**Constraints / Guardrails**  
- Single-use: Repeating any operation after success scraps the workpiece.  
- Prerequisite dependency: `treat_core` must be available before `form_core`.  

**Output**  
- A fully packaged product meeting delivery acceptance rules.
