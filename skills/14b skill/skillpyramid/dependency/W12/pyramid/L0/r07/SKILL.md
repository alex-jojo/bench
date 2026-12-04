---
name: dependency-w12-r07
description: |
  Provisional Skill: Product-orion Assembly Workflow
---

### Provisional Skill: Product-orion Assembly Workflow

**Established Rules**  
- To produce a qualified `product-orion`, the sequence **tune_unit → treat_core → form_core → assemble_unit** is required, followed by submission via `finish_work_order`.  
- The starting stock must include `output:shape_joint`, `output:activate_joint`, and `output:calibrate_bench` (preloaded, not reprocessed).  
- Successful completion of these four processing steps generates all required outputs for product acceptance.  

**Applicability**  
- This sequence is valid for this instance, as observed in the trajectory.  
- Independent operations (e.g., `inspect`, `deliver`) were not needed here, as the target was a local product-order, not a delivery.  

**Unresolved Cases**  
- **Untested possibility**: Could `calibrate_bench` or `package_unit` be omitted if starting stock or alternative dependencies are modified?  
- **Evidence rules out**: Repeating steps (e.g., re-running `form_core`) would scrap the workpiece, as confirmed by the "single-use" processing rule.  

**Alternative Explanations**  
- The order of `tune_unit`, `treat_core`, and `form_core` might be reordered if dependencies allow (not tested here).  
- Other tools (e.g., `shape_joint`) were preloaded but not reprocessed, suggesting they are optional for this target.  

**Preserved Constraints**  
- Processing steps are irreversible; failure at any step would end the order.  
- Submission requires all outputs in the acceptance rule (implied by successful `finish_work_order`).
