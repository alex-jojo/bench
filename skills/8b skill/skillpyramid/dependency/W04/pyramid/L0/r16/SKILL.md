---
name: dependency-w04-r16
description: |
  Provisional Skill: **Assembly-Unit Prerequisite for Packaging**
---

### Provisional Skill: **Assembly-Unit Prerequisite for Packaging**

#### **Supported Rules**  
- **Rule 1:** The `package_unit` tool requires the `assemble_unit` output as a prerequisite.  
- **Rule 2:** Completion of `assemble_unit` must occur before attempting `package_unit`.  

#### **Observations**  
1. **Failure Cause:** The `package_unit` step failed with a `missing_processing_prerequisite` error, indicating an unmet requirement.  
2. **Available Outputs at Failure:** `output:activate_joint`, `calibrate_bench`, `form_core`, `shape_joint`, `treat_core`, `tune_unit` were present.  
3. **Missing Output:** `assemble_unit` was not completed, as it was not listed in available outputs at step 4.  

#### **Distinguished Cases**  
- **Tested Possibility:** The failure was directly tied to the absence of `assemble_unit`, confirmed by the terminal cause.  
- **Eliminated Possibilities:**  
  - `calibrate_bench` was completed (already in available outputs).  
  - Other steps (e.g., `tune_unit`, `shape_joint`) were completed but unrelated to `package_unit`'s prerequisites.  

#### **Unresolved Cases**  
- **Alternative Explanation:** Could `package_unit` require additional outputs (e.g., `tune_unit` or `shape_joint`)? The evidence does not confirm this, as those outputs were present but the error persisted.  
- **Scope Limitation:** The skill applies to this instance only; other workflows may have different dependencies.  

#### **Applicability**  
- **Valid For:** Work orders targeting `output:package_unit` where `assemble_unit` is not pre-supplied.  
- **Invalid For:** Work orders where `assemble_unit` is already completed or bypassed via alternative rules.  

This skill highlights the necessity of verifying prerequisite outputs before initiating downstream processes, ensuring alignment with the fixed acceptance rules.
