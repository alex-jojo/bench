---
name: dependency-w03-r20
description: |
  Provisional Skill: Packaging as a Required Precondition for Delivery
---

### Provisional Skill: Packaging as a Required Precondition for Delivery  
**Supported Rules**:  
- **Delivery Acceptance Rule**: A product delivery requires all outputs in its acceptance rule, which includes packaging (`output:package_unit`).  
- **Processing Dependency**: Packaging must be completed before using the `deliver` tool.  

**Observations**:  
- The trajectory failed at the `deliver` step with a `publication_rejected` outcome.  
- The `package_unit` tool was never executed, and its output (`output:package_unit`) was absent from `available_outputs` at the time of delivery.  
- All prior steps (e.g., `treat_core`, `form_core`, `assemble_unit`) were completed, but the missing packaging step likely violated the delivery acceptance rule.  

**Untested Possibility**:  
- The acceptance rule for delivery might require additional outputs beyond those explicitly listed (e.g., calibration or tuning). However, the evidence rules out the possibility that packaging was unnecessary, as its absence directly correlates with the rejection.  

**Alternative Explanations**:  
- The `deliver` tool might have a hidden dependency not explicitly stated in the tool description.  
- The `package_unit` step could be optional in some configurations, but this instance’s outcome rules out skipping it for delivery.  

**Applicability**:  
This rule applies to trajectories where delivery is the target and the acceptance rule includes packaging. It does not establish an absolute "always" requirement but highlights a critical dependency in this case.
