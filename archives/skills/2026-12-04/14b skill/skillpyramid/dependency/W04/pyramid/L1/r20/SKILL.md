---
name: dependency-w04-r20
description: |
  Packaging Required for Delivery with Core-Processing Reuse
---

### Packaging Required for Delivery with Core-Processing Reuse

**Observed Conditions:**  
The trajectory completed [reuse skill: core-processing | when: core processing required | provides: output:form_core and output:treat_core], `activate_joint`, `shape_joint`, `tune_unit`, and `assemble_unit`, but delivery failed. The `package_unit` step was never executed, and the delivered product lacked its output in available_outputs. The rejection (`publication_rejected`) suggests the delivery acceptance rule required `output:package_unit` or another unmet prerequisite.

**Supported Rules:**  
- **Delivery dependency:** The `deliver` tool requires all outputs in the product's acceptance rule. The trajectory's failure implies `package_unit` (or another untested step) was missing from the completed outputs.  
- **Processing order:** Core processing (via [reuse skill: core-processing | when: core processing required | provides: output:form_core and output:treat_core]), joint shaping/activation, tuning, and assembly are valid prerequisites for packaging and delivery.  

**Untested Possibility:**  
The acceptance rule might require additional steps beyond packaging (e.g., calibration or tuning validation), but the evidence rules out delivering without `package_unit` output.  

**Alternative Explanations Preserved:**  
- The acceptance rule could involve a different unexecuted step (e.g., `calibrate_bench` was already present in starting_stock but might need revalidation).  
- The `assemble_unit` output might have been insufficient for delivery, requiring further processing.  

**Actionable Insight:**  
To qualify for delivery, execute `package_unit` after `assemble_unit` to ensure all required outputs are present before calling `deliver`.
