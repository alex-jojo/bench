---
name: dependency-cu06-cu06-r16
description: |
  Ensures component installation order and prerequisite validation through delegated atomic operations
---

### Provisional Skill: **Component Installation Order and Prerequisite Validation**

**Supported Rules:**  
1. **Install Only Required Components:** Focus on installing components directly tied to the `required_output` (e.g., `raster_ready`). Avoid installing unrelated components (e.g., `print_ready`) unless their dependencies are explicitly confirmed.  
2. **Prerequisite Validation:** Ensure all prerequisites for a component are met before installation. Installing a component with missing prerequisites (e.g., `print_ready`) voids the image and fails the task.  
3. **Independent Installations:** While some installations (e.g., `font_ready`, `text_ready`) may be reordered, prioritize components critical to the final output (e.g., `raster_ready`) to avoid unnecessary steps.  

**Applicability:**  
- **Validates:** The trajectory confirms that installing non-essential components (e.g., `print_ready`) without their prerequisites leads to task failure.  
- **Rules Out:** The failure in Step 6 (installing `print_ready`) was not due to the `raster_ready` dependency chain but rather an invalid prerequisite, unrelated to the target output.  
- **Unresolved Cases:** The absence of `raster_ready` in the trajectory suggests the task’s failure was due to an incorrect installation sequence, not a missing prerequisite for `raster_ready`. Alternative explanations (e.g., hidden dependencies between `print_ready` and `raster_ready`) remain untested.  

**Preserved Alternatives:**  
- The `print_ready` installation might have had an unmet prerequisite unrelated to `raster_ready`.  
- The `raster_ready` component could have been installed after other steps but was omitted in the trajectory.  
- The failure might stem from a misordered installation sequence, not the absence of `raster_ready`.  

**Workflow**  
1. [reuse skill: prerequisite-validation-installation | when: installing components with prerequisites | provides: validated dependency chain and sequential installation]  
   - Delegates prerequisite validation and sequential installation to the atomic skill  
   - Maintains focus on required outputs while relying on shared validation logic  

**Verification**  
- Confirms `available_outputs` includes all required components before installation  
- Validates submission occurs only after all dependencies are satisfied  

**Constraints / Guardrails**  
- Installing a component with missing prerequisites voids the image  
- Reordering independent installations is allowed only if dependencies are satisfied  
- Work units are consumed per installation; insufficient units prevent further steps  

**Output**  
- `available_outputs` with installed components (e.g., `raster_ready`)  
- Validated dependency chain ensuring no irreversible failures
