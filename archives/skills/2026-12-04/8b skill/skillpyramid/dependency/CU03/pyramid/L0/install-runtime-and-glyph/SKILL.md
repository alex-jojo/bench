---
name: install-runtime-and-glyph
description: |
  Installs runtime and glyph components as foundational prerequisites for subsequent dependencies
---

### Skill: Runtime and Glyph Installation Foundation

## Purpose
Provides a reusable foundation for installing runtime and glyph components, which are prerequisites for multiple downstream components.

## When to Use
Use when installing components that require runtime_ready and glyph_ready as mandatory prerequisites (e.g., font, text, layout, etc.).

## Inputs / Expected Context
- Starting stock must include runtime_ready (as per observed trajectories)
- No pre-installed glyph_ready (as per dependency rules)
- Available work units for installation

## Workflow
1. [reuse skill: install_runtime | when: runtime_required | provides: runtime_ready]
2. [reuse skill: install_glyph | when: glyph_required | provides: glyph_ready]

## Verification
Confirm both runtime_ready and glyph_ready are in available_outputs after installation.

## Constraints / Guardrails
- Must install runtime before glyph (observed dependency order)
- Installing either component with missing prerequisites voids the image
- Cannot be used for components that do not require these foundational elements

## Output
Provides runtime_ready and glyph_ready as prerequisites for subsequent component installations
