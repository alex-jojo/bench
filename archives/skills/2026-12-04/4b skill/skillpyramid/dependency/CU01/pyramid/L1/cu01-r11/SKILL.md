---
name: dependency-cu01-cu01-r11
description: |
  **Provisional Skill:** Installs foundational components via a shared sequence and then installs `install_preview` to achieve `preview_ready`.
---

# Component Installation and Preview Setup

## Purpose
Installs foundational components via a shared sequence and then installs `install_preview` to achieve `preview_ready`.

## When to Use
When `preview_ready` requires prerequisite components (runtime, glyph, font, text, layout, pdf) installed in sequence before installation.

## Inputs / Expected Context
- Available outputs from starting_stock
- Work units available for installation
- Required output to achieve (e.g., `preview_ready`)

## Workflow
1. [reuse skill: installation-sequence-core | when: prerequisite components needed | provides: runtime → glyph → font → text → layout → pdf sequence]
2. Install `install_preview` tool
3. Submit installation when `preview_ready` is available

## Verification
- All components in the sequence must be installed in order
- `preview_ready` must be present in `available_outputs`
- No missing prerequisites during installation

## Constraints / Guardrails
- Components must be installed in the specified sequence
- Installing a component already ready or with missing prerequisites voids the image
- Submit only when all requested outputs are ready
- Single-use installation: reinstalling a component voids the image

## Output
Installation of prerequisite components via shared sequence and `install_preview` to achieve `preview_ready`
