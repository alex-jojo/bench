---
name: dependency-w04-r01
description: |
  Provisional Skill: Treated Core Production via Core-Processing
---

### Provisional Skill: Treated Core Production via Core-Processing

**Supported Rule**:  
The `core-processing` skill directly produces the required `output:treat_core` when executed on the initial stock, fulfilling the work order target without additional dependencies.  

**Applicability**:  
- **Observed Steps**: The trajectory confirms that executing `core-processing` (which includes `form_core` and `treat_core`) generates the required output, validated by inspection and submission.  
- **Resource Use**: Consumes 2 work units and 2 calls (via `core-processing`), aligning with minimal-efficiency goals.  

**Unresolved Cases**:  
- **Untested Possibilities**: Whether `core-processing` requires prerequisites (e.g., `calibrate_bench`) in other contexts is unconfirmed here. The starting stock had no prior outputs, so dependencies were not triggered.  
- **Alternative Explanations**: Success might depend on unstated initial conditions (e.g., pre-calibrated fixtures). However, the evidence rules out the need for intermediate steps in this specific instance.  

**Preserved Constraints**:  
- The `core-processing` skill is sufficient for this target.  
- Repeating `core-processing` would scrap the workpiece, as per the "single-use processing" rule.  

**Cited Observations**:  
- Step 1: [reuse skill: core-processing | when: core preparation | provides: treated core output]  
- Step 2: Confirm `output:treat_core` is available via inspection  
- Step 3: Submit via `finish_work_order`

## Workflow
1. [reuse skill: core-processing | when: core preparation | provides: treated core output]
2. Confirm `output:treat_core` is available via inspection
3. Submit via `finish_work_order`
