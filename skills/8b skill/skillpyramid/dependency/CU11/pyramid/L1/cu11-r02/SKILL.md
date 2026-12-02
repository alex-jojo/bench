---
name: dependency-cu11-cu11-r02
description: |
  Skill: Export Installation Prerequisites with Runtime Readiness
---

### Skill: Export Installation Prerequisites with Runtime Readiness  
**Supported Rules:**  
- **Dependency Check:** Installing `export_ready` requires all its prerequisites to be installed first. Missing prerequisites void the installation attempt.  
- **Runtime Prerequisite:** `runtime_ready` must be installed via `[reuse skill: install-runtime | when: runtime_ready is missing | provides: runtime readiness]` before attempting `export_ready`.  

**Applicability:**  
- Use `inspect` to verify `available_outputs` before installing `export_ready`.  
- If `export_ready` fails, prioritize installing missing components like `layout_ready`, `text_ready`, or ensure `runtime_ready` is properly installed.  

**Unresolved Cases:**  
- The specific prerequisites for `export_ready` remain untested but likely include components like `layout_ready` or `text_ready` in addition to `runtime_ready`.  

**Observations:**  
- The trajectory failed at `install_export` due to a prerequisite gap, despite `runtime_ready` being pre-installed.  
- `font_ready` and `glyph_ready` were installed but did not resolve the dependency issue.  

**Action Guidance:**  
- Always inspect `available_outputs` before installing `export_ready`.  
- If installation fails, verify `runtime_ready` is installed via `install-runtime` and consider missing components like `layout_ready` or `text_ready`.  

**Workflow:**  
1. [reuse skill: install-runtime | when: runtime_ready is missing | provides: runtime readiness]  
2. Use `inspect` to confirm `runtime_ready` is in `available_outputs`.  
3. Proceed to install `export_ready` only if all prerequisites (including `runtime_ready`) are satisfied.  

**Verification:**  
- Confirm `runtime_ready` appears in `available_outputs` after step 1.  
- Ensure `export_ready` installation succeeds with all prerequisites met.  

**Constraints / Guardrails:**  
- **Single-Use:** Installing `runtime_ready` when already present or with missing prerequisites voids the image.  
- **Prerequisite Enforcement:** `runtime_ready` must be installed via `install-runtime` before `export_ready` or any dependent components.  
- **No Overlap:** This skill strictly handles `export_ready` dependencies and does not include logic for other components like `font_ready` or `layout_ready`.  

**Output:**  
- `runtime_ready` (via `install-runtime`) and `export_ready` (if prerequisites are met).
