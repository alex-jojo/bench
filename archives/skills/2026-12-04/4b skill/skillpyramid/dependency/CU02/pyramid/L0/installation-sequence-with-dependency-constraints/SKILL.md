---
name: installation-sequence-with-dependency-constraints
description: |
  **Atomic Skill: Structured component installation with explicit prerequisite dependencies**
---

# Installation Sequence with Dependency Constraints

## Purpose
A reusable pattern for installing components in a dependency-ordered sequence to achieve specific outputs.

## When to Use
When a work order requires installing multiple components in a specific order with explicit prerequisite dependencies.

## Inputs / Expected Context
- Starting stock with pre-installed components (e.g., runtime_ready)
- Required output to achieve (e.g., export_ready, font_ready)
- Available outputs from previous installations

## Workflow
1. Install runtime_ready
2. Install glyph_ready (depends on runtime_ready)
3. Install font_ready (depends on runtime_ready and glyph_ready)
4. Install text_ready (depends on runtime_ready, glyph_ready, font_ready)
5. Install layout_ready (depends on runtime_ready, glyph_ready, font_ready, text_ready)
6. Install pdf_ready (depends on runtime_ready, glyph_ready, font_ready, text_ready, layout_ready)
7. Install export_ready (depends on all previous components)

## Verification
- All components in the sequence must be installed in order
- Final output (e.g., export_ready) must be present in available_outputs
- No component installed without its prerequisite

## Constraints / Guardrails
- Components must be installed in the specified order
- Cannot install a component already ready
- Cannot install a component with missing prerequisites
- Single-use installation prevents irreversible image voiding

## Output
A completed installation sequence with all required components installed in dependency order, producing the specified output.
