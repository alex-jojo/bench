---
name: dependency-cu02-cu02-r11
description: |
  Provisional Skill: Preview Installation Dependency Chain (Revised with Reuse)
---

### Provisional Skill: Preview Installation Dependency Chain (Revised with Reuse)

**Observed Rule**:  
To achieve `preview_ready`, the workflow delegates to the foundational **runtime → glyph → font → text → layout** sequence via [reuse skill: core-installation-prerequisites | when: installing preview | provides: runtime → glyph → font → text → layout sequence]. This ensures all prerequisites are satisfied before proceeding to install **Screen** and **Preview** components. Final submission succeeds only after `preview_ready` is explicitly in `available_outputs`.

**Applicability**:  
This revised sequence ensures dependencies are satisfied while reusing the atomic foundational chain. Installing `preview` without `layout` or `screen` would fail, as confirmed by the system's dependency rules.

**Preserved Inputs**:  
- Submission occurs only when `preview_ready` is explicitly in `available_outputs`.  
- The foundational sequence must be complete before installing `screen` or `preview`.

**Goal Scope**:  
This skill applies to work orders targeting `preview_ready` where the initial image has no pre-installed components. Reuse of existing outputs (if available) could reduce calls but was not required here.

## Workflow
1. [reuse skill: core-installation-prerequisites | when: installing preview | provides: runtime → glyph → font → text → layout sequence]
2. Install `install_screen` → produces `screen_ready`
3. Install `install_preview` → produces `preview_ready`

## Verification
Confirm `preview_ready` is present in `available_outputs` after execution, with `screen_ready` and all foundational components (`runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`) already satisfied via the reused sequence.

## Constraints / Guardrails
- Reinstalling already-ready components (e.g., `runtime_ready` after first install) will void the image
- Installation order must follow the sequence strictly to avoid missing prerequisites
- Independent installations (e.g., `install_font` and `install_layout`) may be reordered only if dependencies are satisfied

## Output
`preview_ready` with `screen_ready` and all foundational components (`runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`) installed via reused sequence
