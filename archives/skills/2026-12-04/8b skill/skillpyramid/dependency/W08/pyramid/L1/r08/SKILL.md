---
name: dependency-w08-r08
description: |
  Sequential Processing for Product Delivery with Reused Core Operations
---

### Sequential Processing for Product Delivery with Reused Core Operations  
**Purpose**  
Execute a sequence of core operations including core formation, joint activation, and unit assembly, followed by calibration, tuning, and packaging to meet delivery requirements.

**When to Use**  
Valid for product delivery orders requiring the full sequence of core operations, calibration, tuning, and packaging as defined by the workflow.

**Inputs / Expected Context**  
- Starting stock may contain `output:treat_core`, `output:shape_joint`, or `output:activate_joint` (optional).  
- `form_core` is explicitly executed regardless of starting stock, indicating a mandatory step.  
- No prerequisites required for direct production of core operations.

**Workflow**  
1. [reuse skill: treat-core-production | when: treat_core required | provides: treat_core]  
2. [reuse skill: dependency-w08-r02 | when: form_core required | provides: form_core]  
3. [reuse skill: dependency-w08-r05 | when: assemble_unit required | provides: assemble_unit]  
4. [reuse skill: calibrate_bench | when: calibrate_bench required | provides: calibrate_bench]  
5. [reuse skill: tune_unit | when: tune_unit required | provides: tune_unit]  
6. [reuse skill: package_unit | when: package_unit required | provides: package_unit]  
7. Inspect available_outputs to confirm all required outputs are present.  
8. Submit via `deliver` to complete the work order.

**Verification**  
- Confirm `output:treat_core`, `output:form_core`, `output:assemble_unit`, `output:calibrate_bench`, `output:tune_unit`, and `output:package_unit` are in `available_outputs` post-processing.  
- Ensure no missing_processing_prerequisite errors occur.  

**Constraints / Guardrails**  
- Reusing `treat-core-production` ensures single-use compliance for `treat_core`.  
- Repeating any completed operation (e.g., `form_core`) causes `candidate_void` failure.  
- `package_unit` must occur before `deliver` to meet delivery acceptance rules.  

**Output**  
- Full sequence of core operations, calibration, tuning, and packaging completed to meet delivery requirements.
