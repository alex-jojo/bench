

### Reusable Skill: Sequential Processing with Dependency Checks

**Supported Rules:**
1. **Prerequisite-Driven Processing:**  
   - If a required output is already present in starting_stock, execute the next dependent step immediately.  
   - Example: If "treated_core" is pre-existing (R02, R05), proceed to "form_core" without redundant treatment.  
   - **Counterexample:** Attempting to "form_core" without "treated_core" fails (R11, R12).  

2. **Ordered Dependency Chain:**  
   - Follow the sequence:  
     **Core Preparation → Joint Activation → Joint Shaping → Assembly → Calibration → Tuning → Packaging → Submission.**  
     - *Core Preparation:* `treat_core` → `form_core` (R02, R05).  
     - *Joint Workflow:* `activate_joint` → `shape_joint` (R03, R04).  
     - *Final Steps:* `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit` (R05, R08).  
   - **Unresolved Case:** Variability in optional steps (e.g., `calibrate_bench` in R06 vs. R05).  

3. **Inspection as a Control Mechanism:**  
   - Use `inspect` after each step to validate available_outputs and episode_completed_operations (R01, R02).  
   - Avoid proceeding to submission until all required outputs are confirmed (R01, R18).  

4. **Submission Conditions:**  
   - For product delivery: Complete all assembly/tuning steps before `deliver` (R08, R10).  
   - For local outputs: Submit immediately after producing the target (R01, R03).  

**Unresolved Alternatives:**  
- **Optional Calibration/Tuning:** Some workflows skip `calibrate_bench` (R03) or `tune_unit` (R04), but these steps are critical in others (R05, R08).  
- **Product Acceptance Rules:** Ambiguity in "product-orion" acceptance criteria (R05, R07) may require additional validation steps.  

**Applicability:**  
This skill works for tasks requiring sequential processing with clear dependencies, such as core/joint assembly, product packaging, or calibration workflows. It prioritizes prerequisite checks and avoids redundant operations.