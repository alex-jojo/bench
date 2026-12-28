---
name: dependency-cu07-cu07-r03
description: |
  **Provisional Skill:** Delegates standardized sequential component installation to a reusable pattern while maintaining task-specific validation for font_ready
---

# Provisional Skill: Sequential Component Installation Delegate

## Purpose
Delegates standardized sequential component installation to a reusable pattern while maintaining task-specific validation for font_ready

## When to Use
When a work order requires installing components in a predefined order to achieve a required output, particularly when font_ready is the target

## Inputs / Expected Context
- Starting_stock with pre-supplied components
- Available_outputs list
- Required_output to achieve (specifically font_ready)
- [reuse skill: sequential-component-installation | when: predefined sequence | provides: standardized installation workflow]

## Workflow
1. [reuse skill: sequential-component-installation | when: predefined sequence | provides: standardized installation workflow]
2. Verify font_ready is achieved through observation
3. Submit_installation when font_ready is confirmed

## Verification
Check that font_ready is achieved through observation and that the sequence workflow was executed

## Constraints / Guardrails
- Must follow the sequence workflow from the reused skill
- Installing a component before its prerequisite voids the image
- Submit only when font_ready is confirmed
- Cannot override the sequence workflow from the reused skill

## Output
Components installed in sequence to achieve font_ready
