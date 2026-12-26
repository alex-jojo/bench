---
name: dependency-w01-r03
description: |
  Provisional Skill: Direct Activation for Target Output
---

### Provisional Skill: Direct Activation for Target Output

**Supported Rule**:  
When the target is to produce `output:activate_joint` and the starting stock contains no prior processing outputs, the `activate_joint` operation can be executed directly without prerequisites. This satisfies the delivery requirement in one step (processing + submission), consuming 1 work unit and 2 calls.

**Applicability**:  
- **Observed Conditions**:  
  - Starting stock had no completed operations.  
  - `inspect` confirmed no available outputs before `activate_joint`.  
  - `finish_work_order` accepted the result after `activate_joint` completed.  

- **Unruled-Out Possibilities**:  
  - Other workflows (e.g., involving `calibrate_bench` or `shape_joint`) might be valid for different targets or starting stocks.  
  - This example does not test whether `activate_joint` could fail if preceded by conflicting operations.  

- **Evidence-Ruled-Out Cases**:  
  - No need for intermediate steps (e.g., `form_core`, `treat_core`) when the target is solely `output:activate_joint` and starting stock is unprocessed.  
  - Repeating `activate_joint` would scrap the workpiece, as confirmed by the "single-use" rule in `common_instructions`.  

**Alternative Explanations Preserved**:  
- The success here might depend on the starting stock’s initial state (e.g., no pre-existing fixtures or cores).  
- Other instances might require calibration or assembly if the starting stock includes dependencies not present here.  

**Conclusion**:  
This trajectory confirms a direct path for the specific target but does not generalize to all cases. Always verify starting stock and target alignment before applying this rule.
