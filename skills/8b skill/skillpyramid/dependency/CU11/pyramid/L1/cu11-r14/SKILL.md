---
name: dependency-cu11-cu11-r14
description: |
  Skill: Print Installation Prerequisite Dependency with Runtime Readiness
---

### Skill: Print Installation Prerequisite Dependency with Runtime Readiness  
**Supported Rules:**  
- The installation of `print_ready` requires `runtime_ready` as a prerequisite, which must be explicitly installed first.  
- The failure to install `print_ready` (step 5) confirms a missing prerequisite, which is resolved by ensuring `runtime_ready` is installed.  

**Observations:**  
- `print_ready` installation failed with `missing_processing_prerequisite`, indicating a dependency gap.  
- `runtime_ready` is now explicitly required as a prerequisite, resolving the unresolved dependency.  

**Unresolved Cases:**  
- The exact prerequisite for `print_ready` remains unidentified, but `runtime_ready` is confirmed as a critical dependency.  

**Applicability:**  
This skill applies to workflows requiring `print_ready` where `runtime_ready` must be installed first to avoid irreversible failures.

### Workflow
1. [reuse skill: install-runtime | when: runtime readiness required | provides: runtime_ready]
2. Confirm `runtime_ready` is added to `available_outputs` via inspection.
3. Proceed with `print_ready` installation, ensuring all other prerequisites (e.g., `preview_ready`, `raster_ready`) are met.

### Verification
Check that `runtime_ready` appears in `available_outputs` after installation. This confirms the prerequisite is met for `print_ready`.

### Constraints / Guardrails
- **Single-Use:** Installing `print_ready` without `runtime_ready` or with missing prerequisites voids the image.  
- **Prerequisite Enforcement:** `runtime_ready` must be installed first to avoid irreversible failures.  
- **No Overlap:** This skill strictly enforces `runtime_ready` as a prerequisite for `print_ready`, separate from other dependencies.
