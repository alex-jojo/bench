---
name: dependency-w01-r12
description: |
  Provisional Skill: Shaped Joint Production Dependency
---

### Provisional Skill: Shaped Joint Production Dependency  
**Supported Rules:**  
- **Required Inputs for `shape_joint`:** `activate_joint` (previously unobserved but inferred from failure).  
- **Execution Order:** `calibrate_bench` → `activate_joint` → `form_core` → `shape_joint`.  
- **Acceptance Rule for Target:** A product order requires `output:shape_joint` and all prerequisites (e.g., `activate_joint`, `form_core`).  

**Observations:**  
- The failed attempt to execute `shape_joint` (step 4) was due to a **missing prerequisite** (`activate_joint` not completed).  
- Starting stock included `treat_core` (not used in this trajectory), but `form_core` was produced, suggesting `form_core` is a separate prerequisite.  
- `calibrate_bench` and `form_core` were completed but insufficient for `shape_joint`.  

**Unresolved Cases:**  
- Whether `treat_core` or `form_core` is a direct input to `shape_joint` (e.g., `shape_joint` might require both).  
- If `activate_joint` is always required for `shape_joint` (this case supports it) or if it’s context-dependent.  

**Alternative Explanations:**  
- The failure could stem from an untested interaction between `form_core` and `shape_joint` (e.g., `form_core` might need prior calibration).  
- The `treat_core` in starting stock might be a redundant input, or it could be a prerequisite for `form_core` (not observed here).  

**Applicability:**  
This skill applies to work orders targeting `output:shape_joint` where `activate_joint` and `form_core` are prerequisites. It does not establish an "always" rule but highlights a critical dependency in this instance.
