---
name: dependency-cu02-cu02-r11
description: |
  Provisional Skill: Preview Installation Dependency Inference
---

# Preview Installation Dependency Inference

## Purpose
Identify and document prerequisites for installing the Preview component, including the foundational Runtime installation and other dependent components.

## When to Use
When determining necessary steps to install Preview, ensuring all required dependencies are met.

## Inputs / Expected Context
- [reuse skill: runtime-installation-prerequisite | when: before Preview | provides: runtime_ready]
- Other components like glyph, font, text, layout, and screen may be required, though their necessity is context-dependent.

## Workflow
1. [reuse skill: runtime-installation-prerequisite | when: before Preview | provides: runtime_ready]
2. Install or verify glyph, font, text, layout, and screen components as inferred from successful trajectories.
3. Proceed with Preview installation only after all prerequisites are satisfied.

## Verification
- Ensure `runtime_ready` is available via inspection.
- Confirm glyph, font, text, layout, and screen components are installed or available as required.

## Constraints / Guardrails
- Installing Preview without Runtime will result in irreversible failure.
- Necessity of glyph, font, text, layout, and screen components may vary by use case and should be validated per trajectory.

## Output
- A documented list of prerequisites for installing Preview, including the Runtime installation and potentially other components.
