---
name: dependency-w10-r10
description: |
  Provisional Skill: Product Delivery Workflow with Direct Tool Application
---

### Provisional Skill: Product Delivery Workflow  
**Supported Rules**:  
- **Core Formation**: `form_core` must be executed to produce the formed core, even if a treated core is present in starting stock.  
- **Assembly**: `assemble_unit` requires the formed core and other components to create the assembly-station output.  
- **Calibration**: `calibrate_bench` is mandatory to ensure the fixture is ready for subsequent steps.  
- **Tuning**: `tune_unit` adjusts the assembled unit to meet quality standards.  
- **Packaging**: `package_unit` prepares the product for delivery.  
- **Delivery**: `deliver` requires all outputs from prior steps (formed core, assembled unit, calibrated bench, tuned unit, packaged unit) to satisfy the product delivery acceptance rule.  

**Observations**:  
- The trajectory confirms that executing `form_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit` in sequence produces the necessary outputs for delivery.  
- The initial stock included `treat_core`, `shape_joint`, and `activate_joint`, but these were not used in the successful workflow, suggesting they may be irrelevant or part of a different order.  

**Untested Possibility**:  
- Could `calibrate_bench` or `tune_unit` be omitted if the fixture is pre-calibrated? The evidence does not address this, as the workflow included calibration and tuning.  

**Evidence Rules Out**:  
- Skipping `form_core` or `package_unit` would prevent delivery, as the terminal step failed to accept the product without these outputs.  

**Alternative Explanations**:  
- The presence of `treat_core` in starting stock might imply it is a prerequisite for `form_core`, but the trajectory executed `form_core` independently, suggesting it is a separate requirement.  
- The sequence of steps may not be unique; other valid orderings (e.g., tuning before calibration) could also work, but this instance confirms the provided sequence.

**Workflow**  
1. [reuse skill: direct-tool-application | when: treat_core is available in starting_stock | provides: form_core output]  
2. Execute `assemble_unit` using the formed core and other components.  
3. Execute `calibrate_bench` to ensure the fixture is ready.  
4. Execute `tune_unit` to adjust the assembled unit.  
5. Execute `package_unit` to prepare the product for delivery.  
6. Submit via `deliver` to complete the product delivery.  

**Verification**  
- Confirm the `form_core` output is in `available_outputs` after direct tool application.  
- Ensure all required outputs (assembled unit, calibrated bench, tuned unit, packaged unit) are present before delivery.  

**Constraints / Guardrails**  
- `form_core` must be executed even if `treat_core` is present in starting_stock.  
- Direct tool application via `direct-tool-application` is only applicable for `form_core` when `treat_core` is available.  
- Other steps (assemble_unit, calibrate_bench, tune_unit, package_unit) must follow their defined workflows.
