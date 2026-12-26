---
name: dependency-w11-r01
description: |
  Provisional Skill: Direct Core Treatment for Treated Core Output
---

### Provisional Skill: Direct Core Treatment for Treated Core Output

**Supported Rule**:  
When the target is to produce `output:treat_core` and the starting stock contains no prior processing, the core-treatment station (`treat_core`) alone suffices to complete the work order. This is confirmed by the trajectory where `treat_core` was executed directly after initial inspection, producing the required output without intermediate steps.

**Applicability**:  
- **Inputs**: Unprocessed stock (as indicated by `starting_stock` stating "No listed processing operation has been performed").  
- **Operations**: `treat_core` is the only required processing step.  
- **Submission**: Use `finish_work_order` after confirming `output:treat_core` is available via inspection.  

**Unresolved Cases**:  
- **Untested Possibility**: Whether `treat_core` requires prior steps (e.g., `form_core`) in other contexts. The evidence here does not rule this out but also does not confirm it, as the starting stock was unprocessed.  
- **Alternative Explanation**: If the core-forming station (`form_core`) were a prerequisite in this instance, the trajectory would have included it. However, the successful outcome with only `treat_core` suggests it is not required here.  

**Observations**:  
- The trajectory confirms that `treat_core` produces the target output directly.  
- Reusing outputs or calibrating fixtures (`calibrate_bench`) was unnecessary in this case.  
- A single example cannot establish universal dependencies, so this rule applies to this specific configuration.
