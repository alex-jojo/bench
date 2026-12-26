---
name: dependency-cu03-cu03-r11
description: |
  Sequential Component Installation for Preview Readiness with Shared Prerequisites
---

## Purpose
Provides a structured workflow for installing preview-ready components, leveraging shared foundational prerequisites.

## When to Use
Use when installing components that require a sequential installation path starting with runtime and glyph foundations, followed by font, raster, screen, and preview.

## Inputs / Expected Context
- Starting stock must include runtime_ready (as per observed trajectories)
- No pre-installed glyph_ready (as per dependency rules)
- Available work units for installation

## Workflow
1. [reuse skill: install-runtime-and-glyph | when: runtime_required | provides: runtime_ready and glyph_ready]
2. [reuse skill: install_font | when: font_required | provides: font_ready]
3. [reuse skill: install_raster | when: raster_required | provides: raster_ready]
4. [reuse skill: install_screen | when: screen_required | provides: screen_ready]
5. [reuse skill: install_preview | when: preview_required | provides: preview_ready]

## Verification
Confirm all outputs: runtime_ready, glyph_ready, font_ready, raster_ready, screen_ready, and preview_ready are in available_outputs after installation.

## Constraints / Guardrails
- Must use the shared foundation skill for runtime and glyph (observed dependency order)
- Installing any component with missing prerequisites voids the image
- Cannot be used for components that do not require this sequential installation path

## Output
Provides preview_ready through a structured sequence of component installations with shared foundational prerequisites
