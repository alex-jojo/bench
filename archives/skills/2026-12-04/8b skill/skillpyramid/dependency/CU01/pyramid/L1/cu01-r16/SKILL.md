---
name: dependency-cu01-cu01-r16
description: |
  Skill: Dependency Validation for Component Installation
---

### Skill: Dependency Validation for Component Installation  
**Supported Rules:**  
1. **Prerequisite Check:** Installing a component requires all its dependencies to be already installed and available. [reuse skill: runtime-installation-prerequisite | when: dependencies missing | provides: runtime_ready]  
2. **Single-Use Constraint:** Installing a component that is already present or lacks prerequisites voids the image and ends the order.  
3. **Independent Installations:** Components not directly tied to the required output (e.g., `pdf_ready`) can be installed in any order, but their failure may indicate unmet dependencies.  

**Applicability:**  
- The trajectory confirms that `install_pdf` failed due to a missing prerequisite, ruling out the possibility of installing `pdf_ready` without its dependencies.  
- The success of `raster_ready` (the required output) is established, as it was installed after `text_ready`, `glyph_ready`, and `font_ready`, which are logically prior in the dependency chain.  

**Unresolved Cases:**  
- The exact prerequisite for `pdf_ready` is unspecified, leaving open possibilities (e.g., `layout_ready` or `preview_ready` might be required).  
- The failure of `install_pdf` does not invalidate earlier steps, as the main task (delivering `raster_ready`) was completed.  

**Alternative Explanations:**  
- The failure could stem from an untested dependency (e.g., `layout_ready` not being installed).  
- The order of installing `screen_ready` before `pdf_ready` might not affect the outcome, but this remains unverified.  

**Observations:**  
- `pdf_ready` installation failed with a prerequisite error, but `raster_ready` was successfully installed.  
- The sequence of installing `glyph`, `font`, `text`, and `raster` aligns with a logical dependency chain for the required output.

**Verification:**  
- Confirm `runtime_ready` is listed in `available_outputs` via `inspect` before proceeding.  
- Ensure no irreversible failures (e.g., `candidate_void`) occur during prerequisite validation.  

**Constraints / Guardrails:**  
- Single-use installation: Installing `runtime` again after `runtime_ready` is already present voids the image.  
- Mandatory prerequisite: Failure to install `runtime_ready` before dependent components results in voided candidates.  
- No resource constraints: This step consumes 1 work unit.  
- Dependency chain integrity: All components must validate runtime readiness before installation.  

**Output:**  
- `runtime_ready`: Confirmed availability in `available_outputs` after successful installation.  
- `raster_ready`: Delivered as required output, validated through dependency chain integrity.
