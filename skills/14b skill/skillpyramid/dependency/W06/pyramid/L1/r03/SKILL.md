---
name: dependency-w06-r03
description: |
  Provisional Skill: Direct Activation of Joint Output with Core Formation Reuse
---

### Provisional Skill: Direct Activation of Joint Output with Core Formation Reuse

**Observed Rule**:  
When the target is to produce the `output:activate_joint` and the starting stock contains no prior processing outputs, the `activate_joint` tool can be executed directly without prerequisites. This action consumes 1 work unit and completes the required output in a single step. The `form_core` operation is delegated to the narrower `form-core-output` skill when required in related workflows.  

**Applicability**:  
This rule applies to scenarios where the workpiece begins with no prior processing (as indicated by `starting_stock` listing no completed operations). The trajectory confirms that `activate_joint` alone suffices to meet the target, as evidenced by the successful submission after this operation. [reuse skill: form-core-output | when: core formation required | provides: output:form_core]

**Unresolved Cases**:  
- **Untested Possibilities**: The evidence does not rule out scenarios where additional steps (e.g., `calibrate_bench` or `shape_joint`) might be required if the starting stock included dependencies or if the target had secondary requirements.  
- **Alternative Explanations**: The success here may depend on the absence of prerequisites. If the starting stock had included, say, a `shaped_joint`, the workflow might have required `activate_joint` to follow `shape_joint` instead.  

**Evidence-Ruled-Out Cases**:  
- The trajectory explicitly rules out the need for intermediate steps (e.g., `form_core`, `treat_core`, or `assemble_unit`) in this specific instance, as they were neither performed nor required for success.  

**Constraints**:  
- A single example cannot establish an "always" rule. This skill is provisional and context-dependent on the initial state of the workpiece.  
- Repeating `activate_joint` after completion would scrap the workpiece, as per the "single-use processing" rule.  

**Preserved Dependencies**:  
- The `inspect` tool confirmed availability of `output:activate_joint` post-processing, validating the operation’s correctness.  
- The `finish_work_order` tool was correctly used to submit the target, aligning with the acceptance rule for local orders.
