---
name: dependency-w01-r18
description: |
  Provisional Skill: **Core Treatment and Calibration Are Necessary But Insufficient for Product-Luma Acceptance**
---

### Provisional Skill: **Core Treatment and Calibration Are Necessary But Insufficient for Product-Luma Acceptance**

**Established Rules from Observations**  
1. **Required Processing Steps**: The trajectory confirms that `treat_core`, `shape_joint`, `calibrate_bench`, and `form_core` are completed before submission. These steps are necessary but not sufficient for product-luma acceptance, as the final `finish_work_order` attempt was rejected.  
2. **Resource Constraints**: The work order consumed 4 work units (via 4 processing steps) and ended with 20 units remaining. The rejection occurred despite completing 3 of 4 required outputs (per `new_required_outputs_total`), indicating incomplete fulfillment of product-luma criteria.  
3. **Submission Dependency**: The `finish_work_order` tool requires all outputs in the product-luma acceptance rule. The missing output(s) likely involve assembly, packaging, or tuning (e.g., `assemble_unit`, `package_unit`, `tune_unit`), which were not executed in this trajectory.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**: The trajectory does not confirm whether adding `assemble_unit` or `package_unit` would satisfy product-luma requirements. It also does not rule out the possibility that `calibrate_bench` must precede `form_core` (though this order was followed here).  
- **Ruled Out**: The current sequence of steps (treat_core → shape_joint → calibrate_bench → form_core → finish_work_order) is insufficient. The rejection implies that the acceptance rule for product-luma includes at least one additional required output or a different operational order.  

**Alternative Explanations**  
- The missing output could be `output:assemble_unit` or `output:package_unit`, which were not executed.  
- The `calibrate_bench` step may have failed to meet quality thresholds (despite reporting "processing_completed"), as its reward was 0.  
- The product-luma acceptance rule may require a combination of core-related outputs (`form_core`, `treat_core`) and joint-related outputs (`shape_joint`, `activate_joint`) plus an assembly or tuning step.  

**Preserved Scope**  
This skill applies only to the product-luma target in this instance. It does not generalize to other products or delivery orders, which may have distinct acceptance rules.
