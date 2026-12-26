---
name: dependency-cu02-cu02-r07
description: |
  Provisional Skill: Layout Installation Dependency Chain
---

# Provisional Skill: Layout Installation Dependency Chain

## Purpose
Install Layout component by ensuring all prerequisite components (including Runtime) are available, reusing foundational installation steps where applicable.

## When to Use
When installing the Layout component, ensuring all required dependencies are met in the correct sequence.

## Inputs / Expected Context
- `runtime_ready` (via reuse reference)
- `glyph_ready`, `font_ready`, `text_ready` (if not already available)
- No other specific inputs required beyond component dependencies.

## Workflow
1. [reuse skill: runtime-installation-prerequisite | when: before installing Layout | provides: runtime_ready]
2. If `glyph_ready` is not available, execute `install_glyph`.
3. If `font_ready` is not available, execute `install_font`.
4. If `text_ready` is not available, execute `install_text`.
5. Execute `install_layout` to produce `layout_ready`.

## Verification
- `runtime_ready` must be available via the reuse reference.
- `glyph_ready`, `font_ready`, and `text_ready` must be available before proceeding to install_layout.
- `layout_ready` must be available in the current image after execution.

## Constraints / Guardrails
- Runtime must be installed before any dependent component (Glyph, Font, Text, Layout, etc.) to avoid irreversible failure.
- Reinstalling Runtime after it is already ready will void the image.
- This skill assumes that `glyph`, `font`, and `text` are required for `layout_ready` based on observed trajectories, though alternative explanations remain possible.

## Output
- `layout_ready` (the Layout component installed after all prerequisites are satisfied)
