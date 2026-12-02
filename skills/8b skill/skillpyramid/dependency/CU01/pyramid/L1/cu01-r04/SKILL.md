---
name: dependency-cu01-cu01-r04
description: |
  Installs required components first while ensuring runtime prerequisites are met
---

### Provisional Skill: **Install Required Components First, Avoid Unnecessary Dependencies**

**Supported Rules:**  
1. **Install Only Required Components:** The trajectory demonstrates that installing the required component (`font_ready`) directly achieves the task goal. Additional installations (e.g., `pdf_ready`) are unnecessary and risk voiding the image.  
2. **Dependency Prerequisite Check:** Installing a component (e.g., `pdf_ready`) fails if its prerequisites are unmet. The failure in Step 4 (`missing_processing_prerequisite`) confirms that `pdf_ready` depends on components not installed or available.  
3. **Single-Use Installation:** Installing a component that is already ready (e.g., `runtime_ready` in the starting stock) or installing with missing prerequisites (e.g., `pdf_ready` without prior dependencies) permanently voids the image.  

**Observed Validations:**  
- `font_ready` was successfully installed (Step 2) and remained available until submission.  
- `pdf_ready` installation failed due to unmet prerequisites, ruling out its necessity for the task.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `pdf_ready` be a dependency for an implicit downstream requirement (e.g., exporting or previewing)? The task’s explicit goal only required `font_ready`, so this remains unconfirmed.  
- **Alternative Explanation:** The failure might stem from a missing prerequisite (e.g., `layout_ready` or `export_ready`), but the trajectory does not confirm this.  

**Conclusion:**  
The trajectory establishes that installing the required component (`font_ready`) is sufficient for task success. Unnecessary installations (e.g., `pdf_ready`) risk failure, and dependencies must be validated before installation. This skill prioritizes minimal, required steps to avoid voiding the image.

[reuse skill: runtime-installation-prerequisite | when: ensuring runtime readiness | provides: runtime_ready]

**Workflow**  
1. Reuse `runtime-installation-prerequisite` to guarantee `runtime_ready` is available.  
2. Verify `runtime_ready` is listed in `available_outputs` via `inspect`.  
3. Install required components (e.g., `font_ready`) directly.  
4. Avoid installing unnecessary components (e.g., `pdf_ready`) that risk voiding the image.  

**Verification**  
- Confirm `runtime_ready` is listed in `available_outputs` after reusing `runtime-installation-prerequisite`.  
- Confirm `font_ready` is installed and remains available until submission.  
- Ensure no irreversible failures (e.g., `candidate_void`) occur during installation.  

**Constraints / Guardrails**  
- Single-use installation: Installing `runtime` again after `runtime_ready` is already present voids the image.  
- Mandatory prerequisite: Failure to ensure `runtime_ready` before dependent components results in voided candidates.  
- No resource constraints: This step consumes 1 work unit.  
- Reuse requirement: Must execute `runtime-installation-prerequisite` before installing any dependent components.
