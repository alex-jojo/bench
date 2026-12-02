---
name: dependency-w08-r19
description: |
  Deliver a product requiring the packaging-station output and treat_core production
---

### Deliver Product with Packaging and Core Treatment
**Purpose**  
Ensure delivery requires packaging-station output and incorporates treat_core production as a foundational step.

**When to Use**  
Valid for product delivery orders where `output:package_unit` is mandatory and `output:treat_core` is a prerequisite.

**Inputs / Expected Context**  
- Starting stock may contain `output:treat_core` (optional).  
- `output:assemble_unit` must be available for packaging.  
- Sufficient work units for all operations.  

**Workflow**  
1. [reuse skill: treat-core-production | when: treat_core required | provides: treat_core]  
2. [reuse skill: dependency-w08-r05 | when: assemble_unit required | provides: assemble_unit]  
3. [reuse skill: dependency-w08-r02 | when: form_core required | provides: form_core]  
4. [reuse skill: dependency-w08-r03 | when: activate_joint required | provides: activate_joint]  
5. [reuse skill: dependency-w08-r04 | when: shape_joint required | provides: shape_joint]  
6. [reuse skill: dependency-w08-r07 | when: calibrate_bench required | provides: calibrate_bench]  
7. [reuse skill: dependency-w08-r08 | when: tune_unit required | provides: tune_unit]  
8. [reuse skill: dependency-w08-r09 | when: package_unit required | provides: package_unit]  
9. Inspect available_outputs to confirm `output:package_unit` is present.  
10. Submit via `deliver` to complete the work order.  

**Verification**  
- Confirm `output:package_unit` is in `available_outputs` post-processing.  
- Ensure all prerequisite outputs (`treat_core`, `assemble_unit`, etc.) are present.  
- No missing_processing_prerequisite errors during execution.  

**Constraints / Guardrails**  
- Reusing `treat-core-production` ensures single-use compliance for core treatment.  
- Work-unit exhaustion or missing inspections will cause permanent failure.  
- Repeating any operation after completion scraps the workpiece.  

**Output**  
- `output:package_unit` produced via packaging-station, fulfilling delivery requirements.
