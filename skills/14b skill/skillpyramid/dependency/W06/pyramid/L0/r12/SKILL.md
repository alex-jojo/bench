---
name: dependency-w06-r12
description: |
  Provisional Skill: **Activating the Joint is Required Before Shaping**
---

### Provisional Skill: **Activating the Joint is Required Before Shaping**

**Observations Established:**  
- The attempt to run `shape_joint` failed with a "missing_processing_prerequisite" error, even though `output:treat_core` and `output:form_core` were available.  
- This indicates that `shape_joint` requires an unmet prerequisite not present in the available outputs (e.g., `output:activate_joint` or another untested input).  

**Supported Rules:**  
- **Necessary Prerequisite:** `shape_joint` cannot be executed without fulfilling an untested dependency (e.g., `activate_joint` or another step).  
- **Resource Constraints:** The workpiece was scrapped due to invalid processing order, confirming that missing prerequisites invalidate subsequent steps.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** `shape_joint` can be executed independently of other steps (e.g., without `activate_joint`).  
- **Untested:** Whether `activate_joint` (or another untried tool) is the required prerequisite for `shape_joint`.  

**Alternative Explanations Preserved:**  
- The failure might stem from an untested dependency (e.g., `assemble_unit` or `tune_unit`) rather than `activate_joint`. However, the evidence definitively rules out executing `shape_joint` without addressing its missing prerequisite.  

**Applicability:**  
- Always check for unmet prerequisites before running `shape_joint`.  
- Avoid repeating failed steps (e.g., `shape_joint` without resolving its dependency).
