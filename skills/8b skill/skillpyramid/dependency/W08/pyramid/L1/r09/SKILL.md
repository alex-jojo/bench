---
name: dependency-w08-r09
description: |
  Sequential Processing for Product Delivery with Core Treatment
---

### Sequential Processing for Product Delivery with Core Treatment  
**Purpose**  
Execute a standardized workflow to produce deliverable outputs through sequential processing of core components and assembly steps.

**When to Use**  
Valid for work orders requiring sequential execution of core formation, joint shaping, unit assembly, calibration, tuning, and packaging to satisfy delivery acceptance rules.

**Inputs / Expected Context**  
- Starting stock may contain `output:form_core` (optional) and `output:activate_joint` (optional).  
- No prerequisites required for direct production of `treat_core` (now produced via dedicated skill).  

**Workflow**  
1. [reuse skill: treat-core-production | when: treat_core needed | provides: treat_core]  
2. [reuse skill: form-core-production | when: form_core needed | provides: form_core]  
3. [reuse skill: shape-joint-production | when: shape_joint needed | provides: shape_joint]  
4. [reuse skill: assemble-unit-production | when: assemble_unit needed | provides: assemble_unit]  
5. [reuse skill: calibrate-bench | when: calibrate_bench needed | provides: calibrate_bench]  
6. [reuse skill: tune-unit | when: tune_unit needed | provides: tune_unit]  
7. [reuse skill: package-unit | when: package_unit needed | provides: package_unit]  
8. [reuse skill: deliver | when: deliver needed | provides: deliver]  

**Verification**  
- Confirm all required outputs (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) and `treat_core` are in `available_outputs` post-processing.  
- Ensure no missing_processing_prerequisite errors occur during sequential execution.  

**Constraints / Guardrails**  
- Reusing dedicated production skills ensures single-use compliance and avoids candidate_void failures.  
- Reordering steps (e.g., tuning before assembly) disrupts dependencies and causes workflow failure.  
- Skipping `package_unit` prevents delivery acceptance due to explicit requirement.  

**Output**  
- Fully assembled and packaged product ready for delivery via `deliver` tool.
