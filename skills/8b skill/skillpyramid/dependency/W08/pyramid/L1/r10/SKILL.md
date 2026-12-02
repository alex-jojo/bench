---
name: dependency-w08-r10
description: |
  Provisional Skill: Product Delivery Workflow with treat_core Production
---

### Provisional Skill: Product Delivery Workflow with treat_core Production  
**Purpose**  
Execute the product delivery workflow by producing required outputs and reusing the treat_core production skill for core treatment.

**When to Use**  
Valid for product delivery orders requiring `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit`, with `treat_core` generated via the treat_core production skill.

**Inputs / Expected Context**  
- No prerequisites for `treat_core` (now produced via skill).  
- Starting stock may contain `form_core`, `shape_joint`, `activate_joint`, and `assemble_unit` (optional).  
- Requires `calibrate_bench`, `tune_unit`, and `package_unit` to be available for delivery.

**Workflow**  
1. [reuse skill: treat-core-production | when: treat_core required | provides: treat_core]  
2. [reuse skill: dependency-w08-r05 | when: assemble_unit required | provides: assemble_unit]  
3. [reuse skill: dependency-w08-r06 | when: calibrate_bench required | provides: calibrate_bench]  
4. [reuse skill: dependency-w08-r07 | when: tune_unit required | provides: tune_unit]  
5. [reuse skill: dependency-w08-r11 | when: package_unit required | provides: package_unit]  
6. [reuse skill: deliver | when: delivery confirmed | provides: delivery acceptance]  

**Verification**  
- Confirm `treat_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit` are in `available_outputs`.  
- Ensure no missing_processing_prerequisite errors occur during steps.  

**Constraints / Guardrails**  
- `treat_core` is now produced via `treat-core-production` instead of starting stock.  
- Reusing `dependency-w08-r05` (assemble_unit) ensures single-use compliance.  
- Repeating any step when already present causes `candidate_void` failure.  

**Output**  
- Full delivery-ready product with `treat_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit` outputs.
