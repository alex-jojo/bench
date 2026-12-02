---
name: dependency-cu05-cu05-r14
description: |
  Print Installation Dependency Chain with Runtime Reuse
---

### Provisional Skill: Print Installation Dependency Chain  
**Supported Rules:**  
1. **Required Output Focus:** The task requires `print_ready`, so installations must prioritize components directly contributing to this output.  
2. **Prerequisite Validation:** Installations must confirm all prerequisites (e.g., `runtime_ready` from shared skill) are met before attempting to install a component.  
3. **Avoid Redundant/Unrelated Installations:** Installing non-essential components (e.g., `export_ready`) may void the candidate if dependencies for the target output (`print_ready`) are unmet.  

**Observations:**  
- The trajectory failed when attempting `install_export` (step 5), which was unrelated to the required `print_ready` output.  
- `runtime_ready` (from shared skill) and intermediate components (`glyph`, `font`, `text`, `raster`) were installed but did not address the core task.  
- The failure confirms that installing `export_ready` without resolving dependencies for `print_ready` invalidates the candidate.  

**Unresolved Cases:**  
- **Untested Possibility:** Installing `print_ready` directly might have succeeded if attempted earlier, but the trajectory did not include this step.  
- **Alternative Explanation:** The failure could stem from an unmet prerequisite for `print_ready` (e.g., missing components like `layout_ready` or `text_ready`), though `text_ready` was already installed.  

**Applicability:** This skill applies to tasks where the required output is explicitly defined (e.g., `print_ready`), and installations must align with that goal while validating dependencies.

## Workflow
1. [reuse skill: runtime-installation | when: runtime_ready required | provides: runtime_ready]  
2. Confirm `runtime_ready` is in `available_outputs` before proceeding to dependent components  
3. Install components directly contributing to `print_ready` (e.g., `layout`, `text`, `print`)  
4. Verify all prerequisites for `print_ready` are met before finalizing  

## Inputs / Expected Context
- `runtime_ready` is provided by the shared `runtime-installation` skill  
- No prior `runtime` installation in `available_outputs` (as confirmed by skills requiring its installation)  

## Constraints / Guardrails
- Single-use installation: Installing runtime when already present voids the image  
- Required before: glyph, export, layout, pdf, print, raster, screen, text (as per multiple skills)  
- No work unit cost for inspection, only for installation  
- Must use shared `runtime-installation` skill for `runtime_ready` instead of direct installation

## Verification
Confirm `runtime_ready` appears in `available_outputs` after installation. Failure to install runtime voids the image (per skill r05 evidence).

## Output
`runtime_ready` component installed and available for dependent workflows
