---
name: dependency-w07-r08
description: |
  Provisional Skill: Product Delivery Workflow
---

### Provisional Skill: Product Delivery Workflow

**Established Rules:**  
- To deliver the product, the sequence **form_core → assemble_unit → calibrate_bench → tune_unit → package_unit** must be completed, with all outputs available before submission.  
- Pre-existing starting_stock outputs (`output:treat_core`, `output:activate_joint`, `output:shape_joint`) are prerequisites for the workflow, as they were already present and used in the process.  
- The `deliver` tool is valid only after all required outputs (`output:form_core`, `output:assemble_unit`, `output:calibrate_bench`, `output:tune_unit`, `output:package_unit`) are generated.  

**Applicability:**  
- The steps are necessary for delivery, but their order may be flexible (as independent operations can be reordered per instructions).  
- Work units and calls are conserved by avoiding redundant steps (e.g., no repeated processing).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `calibrate_bench` be performed earlier (e.g., before `assemble_unit`) without failure? The evidence does not rule this out.  
- **Ruled Out:** Repeating a completed operation (e.g., `form_core` again) would scrap the workpiece, as observed in the rules.  

**Alternative Explanations Preserved:**  
- The order of independent steps (e.g., `tune_unit` vs. `package_unit`) might vary in other valid workflows.  
- Other starting_stock combinations might bypass `form_core` if `treat_core` suffices, but this case required it.  

This skill reflects the observed dependencies and constraints without overgeneralizing beyond the single example.
