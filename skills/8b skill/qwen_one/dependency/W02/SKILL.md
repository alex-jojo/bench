

### Reusable Skill: Sequential Processing with Prerequisite Checks

**Supported Rules and Applicability:**
1. **Direct Output Production**  
   - If the required output is already in the starting stock (e.g., `output:treat_core` in R02), skip intermediate steps and proceed to submission.  
   - *Applicability:* Trajectories like R01, R02, R03, and R04 demonstrate direct production when prerequisites are met.

2. **Sequential Processing Chain**  
   - Follow a fixed sequence of operations to ensure dependencies are met:  
     **Core Preparation → Joint Activation/Shape → Calibration → Assembly → Final Submission**  
     (e.g., R05, R07, R08, R10).  
   - *Dependency Logic:*  
     - `form_core` requires `treat_core` (R02, R05).  
     - `assemble_unit` depends on `calibrate_bench`, `form_core`, and `shape_joint` (R05, R08).  
     - `finish_work_order` or `deliver` is final only after all required outputs are achieved.

3. **Inspection-Driven Progression**  
   - Use `inspect` to verify available outputs and completed operations (e.g., R01, R05, R10).  
   - *Critical Check:* Ensure no missing prerequisites (e.g., R11, R12 fail due to missing `form_core` or `shape_joint`).

4. **Product Acceptance Workflow**  
   - For product targets (e.g., `product-nova` in R05, R07, R09), complete all required sub-steps:  
     `treat_core → activate_joint → form_core → shape_joint → assemble_unit → tune_unit → finish_work_order`.  
   - *Unresolved Case:* Some trajectories (R18, R19) fail due to incomplete sub-steps or submission timing.

**Unresolved Alternatives:**  
- **Order Flexibility:** While most workflows follow a fixed sequence, some steps (e.g., `calibrate_bench`) might be reordered if dependencies allow (e.g., R07 skips `treat_core` but includes `calibrate_bench`).  
- **Submission Timing:** For product acceptance, the exact step to trigger `finish_work_order` (e.g., R05 vs. R18) depends on whether all acceptance rule outputs are met.  

**Skill Summary:**  
Always inspect starting stock for existing outputs. Proceed sequentially through core preparation, joint shaping/activation, calibration, assembly, and final submission. Verify prerequisites at each step to avoid failures. For product targets, ensure all sub-components are processed before submission.