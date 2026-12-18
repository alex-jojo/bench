---
name: dependency-w05-r09
description: |
  Provisional Skill: Product Delivery Workflow with Core Formation
---

### Provisional Skill: Product Delivery Workflow with Core Formation  
**Supported Rules:**  
1. **Core Formation First:** `form_core` must precede `assemble_unit` and `tune_unit` to provide the formed core output.  
2. **Joint Activation Dependency:** `shape_joint` requires the pre-existing `activate_joint` from starting_stock.  
3. **Assembly Prerequisites:** `assemble_unit` depends on both `shape_joint` (shaped joint) and `form_core` (formed core).  
4. **Calibration Before Tuning:** `calibrate_bench` must occur before `tune_unit` to ensure proper fixture alignment.  
5. **Packaging Final Step:** `package_unit` is a prerequisite for `deliver`, as it generates the packaging-station output required for delivery acceptance.  

**Applicability:**  
This sequence is valid for product delivery orders requiring all outputs in the acceptance rule. The observed trajectory confirms that the order of operations (treat-core-formation → form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver) satisfies the target "delivered" with minimal calls (8).  

**Unresolved Cases:**  
- **Alternative Sequencing:** Could `calibrate_bench` or `tune_unit` be reordered without violating dependencies? The evidence rules out this possibility here, as the trajectory shows a fixed order.  
- **Missing Prerequisites:** If `form_core` or `treat_core` (from starting_stock) were absent, the workflow would fail, but the observed success confirms their necessity.  
- **Redundant Steps:** No steps in the trajectory are redundant; each output is explicitly required for subsequent operations.  

**Caveats:**  
- This example does not establish an "always" rule (e.g., `form_core` might not always precede `assemble_unit` in other contexts).  
- The success of this workflow depends on the starting_stock containing `activate_joint`, which is not universally guaranteed.  

**Observations:**  
- All steps were executed without irreversible failures, and the final delivery was accepted.  
- The sequence adheres to the fixed rules of the instance, with no deviations from the required outputs.

## Workflow
1. [reuse skill: treat-core-formation | when: treat_core needed | provides: treat_core]  
2. Execute `form_core` tool to generate `output:form_core`.  
3. Execute `shape_joint` tool to generate `output:shape_joint`.  
4. Execute `assemble_unit` tool to generate `output:assemble_unit`.  
5. Execute `calibrate_bench` tool to generate `output:calibrate_bench`.  
6. Execute `tune_unit` tool to generate `output:tune_unit`.  
7. Execute `package_unit` tool to generate `output:package_unit`.  
8. Execute `deliver` tool to submit the final product.
