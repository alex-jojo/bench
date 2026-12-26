---
name: dependency-cu02-cu02-r16
description: |
  Provisional Skill: Prerequisite Validation and Target Component Prioritization
---

### Provisional Skill: Prerequisite Validation and Target Component Prioritization  
**Supported Rules:**  
1. **Prerequisite Dependency Check:** Installing a component requires verifying that all prerequisite components are already installed. Failure to meet this condition voids the installation attempt (e.g., the failed `install_print` step in the trajectory).  
2. **Target Component Focus:** The work order’s required output (`raster_ready`) must be prioritized over unrelated components (e.g., `print_ready`). Installing non-target components (like `print_ready`) risks wasting work units and obscuring progress toward the goal.  
3. **Single-Use Installation Constraint:** Installing a component that is already available or installing with missing prerequisites permanently voids the image. This applies to all steps, including intermediate components like `font_ready` or `layout_ready`.  

**Observed Validations:**  
- The trajectory’s failure at `install_print` (step 6) confirms that missing prerequisites (likely `raster_ready` or related components) trigger irreversible failure.  
- The absence of `raster_ready` in `available_outputs` after step 5 (despite installing unrelated components) highlights the lack of prioritization for the target output.  

**Unresolved Cases:**  
- **Cause of `install_print` Failure:** The failure could stem from missing prerequisites (e.g., `raster_ready` not being installed) or incompatible dependencies. However, the trajectory does not explicitly test this.  
- **Alternative Path:** Installing `raster_ready` directly (instead of `print_ready`) might have avoided the failure, but this was not attempted in the recorded steps.  

**Preserved Alternatives:**  
- The `print_ready` installation might have required `raster_ready` as a prerequisite, but this was not validated in the trajectory.  
- The sequence of installing non-target components (e.g., `glyph_ready`, `font_ready`) could have been optimized to focus on `raster_ready` earlier.  

**Applicability:** This skill applies to work orders where the required output is explicitly defined (e.g., `raster_ready`) and where intermediate components may introduce unnecessary dependencies or risks.
