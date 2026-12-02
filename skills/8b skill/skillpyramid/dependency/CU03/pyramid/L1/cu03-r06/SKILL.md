---
name: dependency-cu03-cu03-r06
description: |
  Skill: Glyph Installation with Runtime Dependency
---

### Skill: Glyph Installation with Runtime Dependency  
**Supported Rules:**  
- **Install Glyph** can be performed if `runtime_ready` is present (confirmed by initial stock).  
- **Preview installation** fails if prerequisites (e.g., `layout_ready` or `print_ready`) are missing (observed in step 5).  
- **Independent installations** (e.g., `font_ready`, `text_ready`) can proceed without affecting Glyph readiness.  

**Applicability:**  
- Use `install_glyph` first when `runtime_ready` is available to ensure Glyph readiness.  
- Avoid installing `preview_ready` or `print_ready` without verifying dependencies (e.g., `layout_ready`).  

**Unresolved Cases:**  
- The failure of `install_preview` does not confirm or deny the necessity of `layout_ready` or other components; it only indicates a missing prerequisite.  
- Alternative dependencies for `preview_ready` (e.g., `raster_ready`) remain untested in this context.  

**Observations:**  
- `glyph_ready` was successfully installed (step 1) with `runtime_ready` present.  
- `install_preview` failed (step 5) due to a voided candidate, ruling out its execution without prerequisites.  
- No evidence confirms or denies dependencies for `preview_ready` beyond the observed failure.

## Purpose
Provides Glyph installation after ensuring foundational runtime and glyph prerequisites via reusable foundation skill.

## When to Use
Use when installing Glyph components with confirmed `runtime_ready` and requiring foundational prerequisite installation.

## Inputs / Expected Context
- Starting stock must include runtime_ready (as per observed trajectories)
- No pre-installed glyph_ready (as per dependency rules)
- Available work units for installation

## Workflow
1. [reuse skill: install-runtime-and-glyph | when: runtime_required | provides: runtime_ready and glyph_ready]

## Verification
Confirm both runtime_ready and glyph_ready are in available_outputs after installation.

## Constraints / Guardrails
- Must install runtime before glyph (observed dependency order)
- Installing either component with missing prerequisites voids the image
- Cannot be used for components that do not require these foundational elements

## Output
Provides glyph_ready as prerequisite for subsequent component installations with confirmed runtime_ready foundation
