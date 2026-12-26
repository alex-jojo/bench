---
name: dependency-w10-r20
description: |
  Ensure All Required Outputs Are Completed Before Submission
---

### Ensure All Required Outputs Are Completed Before Submission

**Purpose**  
Verify all outputs in the delivery acceptance rule are completed before submission to avoid rejection due to missing requirements.

**When to Use**  
- Before invoking `deliver` or `finish_work_order`  
- When the acceptance rule explicitly requires specific outputs (e.g., `package_unit`)  
- When inspection confirms incomplete outputs despite successful processing  

**Inputs / Expected Context**  
- `available_outputs` containing processed results  
- `starting_stock` for verifying direct tool applicability  
- A work order targeting delivery or local completion  

**Workflow**  
1. **Inspect** to confirm all required outputs (e.g., `package_unit`) are in `available_outputs`.  
   - [reuse skill: direct-tool-application | when: input in starting_stock | provides: tool output]  
2. **Check for missing prerequisites** (e.g., `package_unit`) that invalidate submission.  
3. **Submit** via `deliver` for product orders or `finish_work_order` for local targets only after verification.  

**Verification**  
- Confirm all outputs in the acceptance rule are present in `available_outputs`.  
- Ensure no unmet dependencies (e.g., missing `package_unit`) cause rejection.  

**Constraints / Guardrails**  
- Submission fails if any required output is missing, even with completed steps.  
- Reuse `direct-tool-application` only when inputs are confirmed in `starting_stock`.  
- Cannot bypass implicit dependencies (e.g., calibration before tuning).  

**Output**  
A validated workpiece meeting all delivery acceptance rules, ready for submission.
