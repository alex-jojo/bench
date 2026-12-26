---
name: dependency-cu03-cu03-r08
description: |
  Skill: Layout Installation Dependency with Runtime/Glyph Foundation
---

### Skill: Layout Installation Dependency with Runtime/Glyph Foundation  
**Supported Rules**:  
- Install `layout_ready` **only after** `font_ready`, `glyph_ready`, and `text_ready` are installed (observed in steps 2–4).  
- `layout_ready` does not require `runtime_ready` (already present in starting stock, but not explicitly tied to layout installation).  
- Installing `layout_ready` consumes 1 work unit and reduces remaining calls by 1.  

**Applicability**:  
This rule applies when the target is `layout_ready` and the starting stock includes `runtime_ready`. Independent installations (e.g., `raster_ready`, `preview_ready`) may interfere with task success if they trigger irreversible failures (e.g., step 6’s `preview` failure voids the candidate).  

**Unresolved Cases**:  
- **Untested Possibility**: Could `layout_ready` be installed without `text_ready`? The evidence does not confirm or deny this (steps 2–4 install `text` before `layout`).  
- **Evidence Rules Out**: Installing `layout_ready` after missing `font_ready` or `glyph_ready` would fail (steps 2–4 show dependencies).  

**Preserved Alternatives**:  
- The task failure in step 6 (preview) does not invalidate `layout_ready` installation, but it terminates the order.  
- `layout_ready` may be achievable independently, but subsequent steps could override the outcome.  

**Observations**:  
- After step 4, `layout_ready` is confirmed in `available_outputs` (process_score 0.8).  
- The failure in step 6 is unrelated to `layout_ready` but invalidates the entire order.  

**Conclusion**:  
Install `layout_ready` sequentially after `font`, `glyph`, and `text` components. Avoid installing unrelated components (e.g., `preview`) that may trigger irreversible failures.

## Workflow
1. [reuse skill: install-runtime-and-glyph | when: runtime_required | provides: runtime_ready]
2. Install `layout_ready` only after `font_ready`, `glyph_ready`, and `text_ready` are installed (observed in steps 2–4).  

## Verification
Confirm `layout_ready` is in `available_outputs` after installation. Verify `runtime_ready` and `glyph_ready` are available from the shared foundation.

## Constraints / Guardrails
- Must install runtime and glyph foundation before layout (as per shared_part requirements)
- Installing layout with missing `font_ready`, `glyph_ready`, or `text_ready` voids the image
- Cannot be used for components that do not require these foundational elements
- Work units are consumed for layout installation
