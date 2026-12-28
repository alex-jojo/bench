---
name: dependency-based-installation-sequence
description: |
  **Abstract Skill:** A hierarchical dependency chain where components must be installed in a defined order to achieve the final output, ensuring all prerequisites are met before submission.
---

# Dependency-Based Installation Sequence  

## Purpose  
Generalizes the process of installing components in a specific order with dependencies to achieve required outputs, ensuring adherence to installation rules and submission criteria.  

## When to Use  
When a task requires installing multiple components in a predefined sequence, with each step dependent on prior installations, to fulfill a specific output.  

## Inputs / Expected Context  
- A list of required outputs (e.g., `export_ready`, `layout_ready`, `pdf_ready`).  
- A defined order of component installations (e.g., `runtime`, `glyph`, `font`, `layout`).  
- Constraints on single-use installations and prerequisite checks.  

## Workflow  
1. **Identify Dependencies:** Determine the prerequisite components needed for each required output.  
2. **Install Sequentially:** Use the `install_<component>` tool to install components in the required order, ensuring each step is valid (no voiding).  
3. **Verify Readiness:** Confirm all required outputs are marked as ready in `available_outputs`.  
4. **Submit:** Use `submit_installation` only when all requested outputs are ready, adhering to the "install only missing components" rule.  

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
