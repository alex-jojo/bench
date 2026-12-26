---
name: dependency-cu01-cu01-r08
description: |
  **Provisional Skill:**
---

This skill leverages the reusable installation sequence to ensure prerequisite components are installed in order, preventing failures like the failed `install_preview` due to missing dependencies. It delegates the core installation workflow to the shared `installation-sequence-core` skill.

# Component Installation Sequence with Reuse

## Purpose
Execute prerequisite component installations in a validated sequence to achieve required outputs, leveraging a shared installation framework.

## When to Use
When installing components that require a specific sequence of prerequisite installations to produce required outputs, such as `layout_ready` or `pdf_ready`.

## Inputs / Expected Context
- Available outputs from starting_stock
- Work units available for installation
- Required output to achieve (e.g., `layout_ready`, `pdf_ready`)

## Workflow
[reuse skill: installation-sequence-core | when: installing components with required dependencies | provides: installation sequence for runtime, glyph, font, text, layout, pdf]  
1. Verify `layout_ready` is present in available_outputs (step 4 from original)  
2. Submit installation when all requested outputs (e.g., `layout_ready`) are ready  

## Verification
- All components in the sequence must be installed in order  
- Required output must be present in available_outputs  
- No missing prerequisites during installation  

## Constraints / Guardrails
- Components must be installed in the specified sequence  
- Installing a component already ready or with missing prerequisites voids the image  
- Submit only when all requested outputs are ready  
- Single-use installation: reinstalling a component voids the image  

## Output
Installation sequence that enables required outputs through prerequisite component installation, with delegation to the shared `installation-sequence-core` skill
