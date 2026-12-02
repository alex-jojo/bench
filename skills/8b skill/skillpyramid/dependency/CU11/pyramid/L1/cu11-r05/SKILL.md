---
name: dependency-cu11-cu11-r05
description: |
  Skill: Glyph Installation Dependency on Runtime via Reuse
---

### Skill: Glyph Installation Dependency on Runtime via Reuse  
**Supported Rule:**  
Installing the `Glyph` component requires the prior installation of the `Runtime` component via the `install-runtime` skill. This dependency is validated by the sequence where `install-runtime` is executed before `install_glyph`, enabling the production of `glyph_ready`.  

**Applicability:**  
This rule applies to the task "Deliver the workstation with Glyph ready for use" (target `glyph_ready`). The workflow ensures `Runtime` is installed first to satisfy prerequisites for `Glyph`.  

**Unresolved Cases:**  
- **Alternative Explanation:** The dependency might not be universal; other workflows could install `Glyph` without `Runtime` if prerequisites differ.  
- **Untested Possibility:** If `Runtime` is not installed via `install-runtime`, `Glyph` installation could fail, but this was not tested in the provided trajectory.  

**Observations:**  
- `[reuse skill: install-runtime | when: installing Glyph component | provides: runtime_ready]` (step 1) produces `runtime_ready`, confirmed via `inspect` (step 2).  
- `install_glyph` (step 3) succeeds only after `runtime_ready` is available.  
- Submission (step 4) accepts the output `glyph_ready` as the required deliverable.  

**Conclusion:**  
The evidence rules out installing `Glyph` without `Runtime` in this instance. However, this does not establish a universal rule, as other scenarios may vary.

### Workflow
1. [reuse skill: install-runtime | when: installing Glyph component | provides: runtime_ready]  
2. Use `inspect` to confirm `runtime_ready` is in `available_outputs`.  
3. Install the `Glyph` component using `install_glyph`.  
4. Submit the work image for `glyph_ready` delivery.  

### Verification
Check that `runtime_ready` appears in `available_outputs` after the `install-runtime` reuse. This confirms the prerequisite is met for `Glyph` installation.  

### Constraints / Guardrails
- **Single-Use:** Installing `Glyph` without prior `runtime_ready` via `install-runtime` voids the image.  
- **Dependency Enforcement:** Must use `install-runtime` before `install_glyph` to avoid irreversible failures.  
- **No Overlap:** This skill strictly manages `Glyph` installation dependencies and does not include `Runtime` installation logic.
