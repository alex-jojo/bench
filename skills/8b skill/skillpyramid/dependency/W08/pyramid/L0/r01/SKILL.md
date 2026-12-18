---
name: dependency-w08-r01
description: |
  Provisional Skill: Direct Treated Core Production
---

### Provisional Skill: Direct Treated Core Production  
**Supported Rule**: For work orders requiring `output:treat_core`, the `treat_core` tool can be applied directly if no prior processing steps are needed.  
**Applicability**: Valid when the starting stock does not require intermediate steps (e.g., core forming or calibration) and the target output is explicitly `output:treat_core`.  
**Observed Validity**: The trajectory confirms that executing `treat_core` alone suffices to produce the required output, as evidenced by the immediate availability of `output:treat_core` after the tool was applied.  
**Unresolved Cases**:  
- **Untested Possibility**: Could a dependency on `form_core` or `calibrate_bench` exist in other instances? The evidence here rules this out, as those tools were not used.  
- **Alternative Explanation**: The target might require additional steps (e.g., assembly or packaging) in other contexts, but this case explicitly only needed `treat_core`.  
**Caveat**: This skill applies only to work orders with the exact target `output:treat_core` and no hidden prerequisites. A single successful example does not confirm universal applicability.  

**Key Observations**:  
- `inspect` initially showed no outputs, confirming no pre-existing materials.  
- `treat_core` produced the required output without intermediate steps.  
- Submission via `finish_work_order` succeeded, validating the output.
