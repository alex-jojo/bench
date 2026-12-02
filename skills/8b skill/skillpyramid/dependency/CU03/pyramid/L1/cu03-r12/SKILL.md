---
name: dependency-cu03-cu03-r12
description: |
  Skill: Prerequisite Validation for Preview Installation with Runtime/Glyph Foundation
---

### Skill: Prerequisite Validation for Preview Installation with Runtime/Glyph Foundation  
**Supported Rules:**  
- **Foundation First:** Install `runtime_ready` and `glyph_ready` as mandatory prerequisites before validating other dependencies.  
- **Dependency Check:** Confirm `layout_ready`, `text_ready`, or other required components are present in `available_outputs`.  
- **Single-Use Constraint:** Installing a component with missing prerequisites voids the image, so validate dependencies before installation.  
- **Resource Management:** Use `inspect` to verify `available_outputs` and `remaining_calls` before proceeding.  

**Applicability:**  
This rule applies when the target output (`preview_ready`) requires unobserved dependencies. The trajectory shows `install_preview` failed due to a prerequisite missing, even though `text_ready` was installed.  

**Unresolved Cases:**  
- **Untested Possibility:** The failure could stem from an unlisted dependency (e.g., `layout_ready` or `export_ready`).  
- **Evidence-Ruled Out:** The failure was not caused by already installed components (e.g., `runtime_ready` or `text_ready`).  

**Preserved Alternatives:**  
- The missing prerequisite might be a component not explicitly mentioned in the trajectory (e.g., `layout_ready`).  
- The failure could also relate to resource limits (e.g., work units) rather than dependencies, though the observation explicitly cites a prerequisite issue.  

**Action Guidance:**  
Use `inspect` to confirm `available_outputs` after foundational installations before attempting `install_preview`.

## Workflow
1. [reuse skill: install-runtime-and-glyph | when: runtime_required | provides: runtime_ready]
2. Use `inspect` to verify `available_outputs` and `remaining_calls`  
3. Confirm `layout_ready`, `text_ready`, or other required components are present in `available_outputs` before proceeding with `install_preview`

## Constraints / Guardrails
- Must install runtime and glyph foundations before validating other dependencies  
- Installing any component with missing prerequisites voids the image  
- Cannot be used for components that do not require these foundational elements  
- Work units must be available for both foundation installations and dependency checks
