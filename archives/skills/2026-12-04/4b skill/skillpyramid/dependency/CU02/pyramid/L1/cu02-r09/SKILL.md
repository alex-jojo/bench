---
name: dependency-cu02-cu02-r09
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory confirms that installing components in the sequence `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_layout`, and finally `install_pdf` ensures the required output `pdf_ready` is achieved. This sequence aligns with the rule that all components must be installed in a dependency order to avoid voiding the image.  

# Provisional Skill: Dependency-Ordered Installation

## Purpose
Execute a structured component installation sequence with explicit prerequisite dependencies to achieve the required output.

## When to Use
When a work order requires installing multiple components in a specific order with explicit prerequisite dependencies.

## Inputs / Expected Context
- Starting stock with pre-installed components (e.g., runtime_ready)
- Required output to achieve (e.g., pdf_ready)
- Available outputs from previous installations

## Workflow
[reuse skill: installation-sequence-with-dependency-constraints | when: pdf_ready | provides: installation sequence with runtime_ready → pdf_ready dependencies]

## Verification
- All components in the sequence must be installed in order
- Final output (e.g., pdf_ready) must be present in available_outputs
- No component installed without its prerequisite

## Constraints / Guardrails
- Components must be installed in the specified order
- Cannot install a component already ready
- Cannot install a component with missing prerequisites
- Single-use installation prevents irreversible image voiding

## Output
A completed installation sequence with all required components installed in dependency order, producing the specified output.
