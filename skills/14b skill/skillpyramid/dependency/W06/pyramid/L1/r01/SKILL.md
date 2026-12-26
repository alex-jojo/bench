---
name: dependency-w06-r01
description: |
  Provisional Skill: Direct Core Treatment for Treated Core Output with Form Core Reuse
---

### Provisional Skill: Direct Core Treatment for Treated Core Output with Form Core Reuse

**Observed Rule**:  
The `treat_core` operation, when executed on the initial stock (with no prior processing), directly produces the required `output:treat_core` and satisfies the work order target. This was confirmed by the successful submission after `treat_core` completion, with no other operations required. However, if `output:form_core` is required as a prerequisite (e.g., for joint shaping or assembly), it must be generated via the `form-core-output` skill.

**Applicability**:  
- **Supported**: In this instance, `treat_core` is sufficient to meet the target, as no other outputs or prerequisites were needed. The starting stock had no prior processing, and `treat_core` required no listed inputs.  
- **Untested Possibilities**: Whether `treat_core` might require intermediate steps (e.g., `form_core`) in other scenarios remains untested here. The tool’s description does not explicitly state input dependencies, but this does not rule out potential hidden prerequisites.  
- **Evidence-Ruled-Out**: The trajectory confirms that operations like `form_core`, `assemble_unit`, or `package_unit` were unnecessary for this specific target. Repeating `treat_core` would scrap the workpiece, as per the single-use processing rule.

**Unresolved Cases**:  
- Whether `treat_core` implicitly depends on prior steps (e.g., `form_core`) in other contexts is not confirmed by this data.  
- The absence of `form_core` in this case does not prove it is never required for `treat_core`—only that it was not needed here.  

**Preserved Alternatives**:  
- The possibility that `treat_core` might require calibration (`calibrate_bench`) or joint operations (`shape_joint`, `activate_joint`) in other configurations is not excluded.  
- The work order’s success here does not preclude scenarios where `treat_core` fails or requires additional steps.  

**Conclusion**:  
Directly applying `treat_core` to the initial stock meets the target. However, this does not establish a universal rule; dependencies may vary across instances. If `output:form_core` is required, it must be generated via the `form-core-output` skill before proceeding.

## Workflow
1. [reuse skill: form-core-output | when: output:form_core required | provides: output:form_core]
2. Execute the `treat_core` tool at the core-treatment station.
3. Confirm the production of `output:treat_core` via inspection.
