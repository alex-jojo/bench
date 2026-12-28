---
name: dependency-chain-assembly
description: |
  A generalized framework for tasks requiring sequential component installation with hierarchical dependencies to achieve specific outputs.
---

# Dependency Chain Assembly

## Purpose  
Provides a high-level pattern for tasks involving sequential component installation with explicit dependency chains, ensuring adherence to installation rules and submission criteria.

## When to Use  
When a task requires installing multiple components in a predefined order, with each step dependent on prior installations, to fulfill a specific output.

## Inputs / Expected Context  
- A list of required outputs (e.g., `export_ready`, `layout_ready`, `pdf_ready`).  
- A defined order of component installations (e.g., `runtime`, `glyph`, `font`, `layout`).  
- Constraints on single-use installations and prerequisite checks.  

## Workflow  
1. **Dependency Analysis:** Identify prerequisite components needed for each required output.  
2. **Sequential Installation:** Install components in the required order using the `install_<component>` tool, ensuring each step is valid (no voiding).  
3. **Readiness Verification:** Confirm all required outputs are marked as ready in `available_outputs`.  
4. **Submission:** Use `submit_installation` only when all requested outputs are ready, adhering to the "install only missing components" rule.  

## Verification  
- Check that `available_outputs` includes all required outputs.  
- Ensure no unnecessary installations (e.g., redundant components) were performed.  
- Confirm submission occurred only after all dependencies were met.  

## Constraints / Guardrails  
- **Dependency Rule:** Install components in the exact order required by dependencies.  
- **Single-Use Rule:** Do not install components already ready or with missing prerequisites.  
- **Submission Rule:** Submit only when all requested outputs are confirmed as ready.  

## Output  
A completed installation sequence where all required outputs are achieved through a hierarchical dependency chain, ensuring compliance with installation rules and submission criteria.
