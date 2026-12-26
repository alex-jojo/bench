---
name: dependency-w04-r06
description: |
  Provisional Skill: Calibrate Fixture for Target Output with Core Prerequisites
---

### Provisional Skill: Calibrate Fixture for Target Output with Core Prerequisites

**Observed Rule:**  
The `calibrate_bench` tool directly produces the required `output:calibrate_bench` when no prior processing exists (starting_stock is empty). This satisfies the target "Produce the calibrated fixture output" in 1 processing step and 1 inspection, ending the order via `finish_work_order`.

**Applicability:**  
- **Required Input:** No prior outputs (starting_stock is empty).  
- **Dependencies:** None. The calibration operation is independent and does not require other tools.  
- **Submission:** `finish_work_order` confirms acceptance of the calibrated fixture output.  

**Unresolved Cases:**  
- **Untested Possibility:** Could other operations (e.g., `form_core`, `treat_core`) be part of an alternative pathway? *Not ruled out by this evidence.*  
- **Evidence Rules Out:** No need for assembly, tuning, or packaging steps in this specific target.  

**Constraints:**  
- Repeating `calibrate_bench` after success would scrap the workpiece.  
- This example does not generalize to targets requiring combined outputs (e.g., delivery orders).  

**Cited Steps:**  
1. `inspect` confirmed no prior outputs.  
2. [reuse skill: core-processing | when: core prerequisites needed | provides: foundational core outputs]  
3. `calibrate_bench` produced the required output.  
4. `inspect` verified completion.  
5. `finish_work_order` submitted the result.

## Workflow
1. Execute [reuse skill: core-processing | when: core prerequisites needed | provides: foundational core outputs] to ensure foundational core outputs are available  
2. Execute `calibrate_bench` to produce `output:calibrate_bench`  
3. Execute `inspect` to verify completion  
4. Execute `finish_work_order` to submit the result

## Inputs / Expected Context
- Starting stock with raw core material (no prior processing)
- No pre-existing `output:form_core` or `output:treat_core`

## Verification
- Confirm `output:calibrate_bench` is present in available_outputs
- Ensure no repeated processing attempts (would scrap workpiece)
- Validate `output:form_core` and `output:treat_core` are available via the core-processing reuse
