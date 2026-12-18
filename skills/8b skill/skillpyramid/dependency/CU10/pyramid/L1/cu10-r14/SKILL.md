---
name: dependency-cu10-cu10-r14
description: |
  Skill: Print Component Prerequisite Dependency with Runtime Integration
---

### Skill: Print Component Prerequisite Dependency with Runtime Integration  
**Supported Rules:**  
- **Print Installation Requires Preview and Runtime Components:** The trajectory demonstrates that installing the `print_ready` component failed due to a "missing_processing_prerequisite," which the evidence points to the absence of the `preview_ready` component. Additionally, `preview_ready` itself requires `runtime_ready` as a prerequisite.  
- **Independent Installations May Be Reordered:** The trajectory installs `glyph`, `font`, `layout`, and `text` before `print`, but the failure suggests that `preview` (and implicitly `runtime`) must be installed prior to `print`, even if not explicitly listed in the required output.  

**Observations:**  
- The `install_print` step failed with a "missing_processing_prerequisite" error, confirming that `preview_ready` is a required dependency for `print_ready`.  
- The `preview_ready` component was not installed in the trajectory, despite being a prerequisite.  
- The `runtime_ready` component must be installed before `preview_ready` can be installed, as `preview_ready` depends on it.  

**Unresolved Cases:**  
- **Alternative Prerequisites:** While the evidence rules out other missing components (all listed components except `preview` were installed), it does not definitively confirm that `preview` is the sole prerequisite. Other dependencies (e.g., `layout` or `text`) could theoretically be required, but the error explicitly ties the failure to a missing prerequisite, aligning with `preview`.  
- **Order of Installation:** The trajectory installs components in a specific order, but the failure suggests that `runtime` and `preview` must be installed before `print`, even if not explicitly required by the task.  

**Conclusion:**  
The trajectory establishes that `preview_ready` is a prerequisite for `print_ready`, and `runtime_ready` is a prerequisite for `preview_ready`. Future tasks should prioritize installing `runtime` and `preview` before `print` to avoid similar failures.

## Workflow
1. Call `install_glyph` to install the locked Glyph component.  
2. Call `install_font` to install the locked Font component.  
3. Call `install_layout` to install the locked Layout component.  
4. Call `install_text` to install the locked Text component.  
5. [reuse skill: install-runtime | when: install runtime | provides: runtime_ready]  
6. Call `install_preview` to install the locked Preview component.  
7. Call `install_print` to install the locked Print component.  

## Constraints / Guardrails
- Single-use: Installing `runtime` with missing prerequisites voids the image.  
- `preview_ready` requires `runtime_ready` as a prerequisite; failure to install `runtime` will block `preview` installation.  
- No work units consumed during installation of `runtime`.
