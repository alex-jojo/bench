---
name: dependency-cu11-cu11-r18
description: |
  Ensures runtime readiness before screen installation via install-runtime
---

### Provisional Skill: Screen Installation Dependency with Runtime Prerequisite

**Supported Rules:**  
- **Prerequisite Check:** Installing `screen_ready` requires `runtime_ready` via `[reuse skill: install-runtime | when: runtime prerequisite | provides: runtime readiness]`.  
- **Order Sensitivity:** `screen_ready` must only be attempted after `runtime_ready` is confirmed.  
- **Void Risk:** Installing `screen_ready` without `runtime_ready` voids the image.  

**Applicability:**  
This rule applies when `screen_ready` is the target output and `runtime_ready` is unmet. The failure confirms `runtime_ready` is a mandatory prerequisite.  

**Unresolved Cases:**  
- The exact dependencies for `screen_ready` (e.g., `text_ready`, `layout_ready`) remain undetermined but are handled by other skills.  

**Observations:**  
- `screen_ready` failed due to missing `runtime_ready` after installing `font_ready` and `glyph_ready`.  
- Starting stock included `runtime_ready`, but installation failed due to incomplete dependencies.  

**Action Guidance:**  
1. [reuse skill: install-runtime | when: runtime prerequisite | provides: runtime readiness]  
2. Inspect `available_outputs` to confirm `runtime_ready`.  
3. Proceed to install `screen_ready` only after fulfilling all remaining dependencies.  

### Workflow
1. [reuse skill: install-runtime | when: runtime prerequisite | provides: runtime readiness]  
2. Inspect `available_outputs` to verify `runtime_ready` is present.  
3. Install `screen_ready` only after all prerequisites (e.g., `text_ready`, `layout_ready`) are fulfilled.  

### Constraints / Guardrails
- **Single-Use:** Installing `screen_ready` without `runtime_ready` voids the image.  
- **Prerequisite Enforcement:** `runtime_ready` must be installed via `install-runtime` before `screen_ready`.  
- **No Overlap:** This skill strictly handles `runtime_ready` dependency for `screen_ready` and does not manage other components.  

### Output
`runtime_ready` is confirmed, enabling downstream `screen_ready` installation when all prerequisites are met.
