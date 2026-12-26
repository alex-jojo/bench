---
name: dependency-cu03-cu03-r19
description: |
  Sequential Component Installation for Text Readiness with Shared Prerequisites
---

### Provisional Skill: Sequential Component Installation for Text Readiness with Shared Prerequisites  
**Supported Rule**: To achieve `text_ready`, first install runtime and glyph components using the shared foundation skill, then proceed with font and text installations. This sequence ensures all prerequisites are met without conflicts.  
**Applicability**: Valid for work orders requiring `text_ready` where components are supplier-locked and no explicit dependencies are stated.  
**Unresolved Cases**:  
- **Alternative Order**: Installing `text` first might succeed if dependencies (e.g., `font` or `glyph`) are implicitly required but not explicitly enforced in the rules.  
- **Resource Constraints**: The example used 11 work units, but the trajectory’s success does not confirm whether fewer units could suffice in other cases.  
**Evidence Rules Out**:  
- Installing `text` without prior `font`/`glyph` installation would void the image (per "single-use" and "missing prerequisite" rules).  
- Submitting before `text_ready` is untested but invalid per the "submit when every requested output is ready" instruction.  

This skill preserves flexibility for independent operations while aligning with observed success.

## Workflow
1. [reuse skill: install-runtime-and-glyph | when: runtime_and_glyph_required | provides: runtime_ready, glyph_ready]
2. [reuse skill: install_font | when: font_required | provides: font_ready]
3. [reuse skill: install_text | when: text_required | provides: text_ready]

## Verification
Confirm `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready` are in available_outputs after installation.

## Constraints / Guardrails
- Must use the shared foundation skill for runtime and glyph installations (observed dependency order)
- Installing any component with missing prerequisites voids the image
- Cannot be used for components that do not require these foundational elements
- Font and text installations must follow the shared foundation skill's completion
