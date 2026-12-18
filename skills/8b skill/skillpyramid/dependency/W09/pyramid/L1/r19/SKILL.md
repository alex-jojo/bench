---
name: dependency-w09-r19
description: |
  Provisional Skill: Core and Joint Preparation for Product-Vela
---

### Provisional Skill: Core and Joint Preparation for Product-Vela

**Supported Rules:**  
[reuse skill: direct-tool-execution | when: form_core prerequisites are met | provides: form_core output]  
[reuse skill: direct-tool-execution | when: activate_joint prerequisites are met | provides: activate_joint output]  
[reuse skill: direct-tool-execution | when: assemble_unit prerequisites are met | provides: assemble_unit output]  
[reuse skill: direct-tool-execution | when: shape_joint prerequisites are met | provides: shape_joint output]  
[reuse skill: direct-tool-execution | when: tune_unit prerequisites are met | provides: tune_unit output]  

**Applicability:**  
These steps are necessary if the `product-vela` acceptance rule requires all outputs from `form_core`, `activate_joint`, `assemble_unit`, `shape_joint`, and `tune_unit`. The starting stock already provides `treat_core`, but this is not explicitly tied to the `product-vela` rule here.  

**Observed Constraints:**  
- The trajectory failed at submission (`publication_rejected`) after completing steps 1–4 (excluding `tune_unit`).  
- The `available_outputs` after step 4 included `form_core`, `activate_joint`, `assemble_unit`, `shape_joint`, and `treat_core`, but **not** `tune_unit`.  
- This suggests the `product-vela` rule may require `tune_unit` as a mandatory output, which was untested in this case.  

**Unresolved Cases:**  
- **Alternative Explanation:** The `product-vela` rule might accept fewer steps if `treat_core` (already present) and `form_core` (produced) are sufficient. However, the rejection implies this is insufficient.  
- **Untested Possibility:** Could `tune_unit` be optional in some configurations, or is it strictly required? The evidence here rules out the possibility that steps 1–4 alone suffice.  

**Recommendation:**  
Ensure all outputs in the `product-vela` acceptance rule are completed before submission. If `tune_unit` is required, include it as a mandatory step.
