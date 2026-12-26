---
name: dependency-w07-r10
description: |
  Provisional Skill: **Product Delivery Requires Full Processing Chain Completion**
---

### Provisional Skill: **Product Delivery Requires Full Processing Chain Completion**

**Supported Rules:**  
- **Observation:** The successful delivery in this trajectory required completing all processing steps (`treat_core`, `form_core`, `assemble_unit`, `tune_unit`, `calibrate_bench`, `package_unit`) in addition to the pre-existing `shaped_joint` and `activated_joint` from starting stock.  
- **Applicability:** For delivery acceptance, all outputs in the product's acceptance rule must be present. This includes both pre-existing starting stock outputs and newly processed outputs.  

**Unresolved Cases:**  
- **Untested Possibility:** Could some steps (e.g., `calibrate_bench`) be omitted if alternative dependencies exist?  
- **Ruled Out:** Repeating a completed operation (e.g., re-running `treat_core`) would irreversibly scrap the workpiece, as confirmed by the irreversible failure condition in the tool definitions.  

**Alternative Explanations Preserved:**  
- The order of independent operations (e.g., `tune_unit` vs. `calibrate_bench`) may vary, but this trajectory’s sequence was valid.  
- The acceptance rule’s exact composition (e.g., whether `calibrate_bench` is mandatory) is inferred from this case but not explicitly stated in the public context.  

**Key Constraint:**  
A single successful example does not confirm universal rules. Other trajectories may reveal exceptions (e.g., optional steps or different starting stock requirements).
