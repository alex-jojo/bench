---
name: component-installation-dependency-sequence-management
description: |
  A canonical framework for orchestrating component installations with dependency resolution, ordered execution, and single-use installation constraints.
---

# Component Installation Dependency-Sequence Management  

## Purpose  
Provide a structured approach to installing components in a sequence that satisfies dependencies, ensuring outputs are ready through prerequisite checks and single-use installation constraints.  

## When to Use  
For tasks requiring the installation of multiple components with explicit dependency chains, where components must be installed in a specific order to enable subsequent steps.  

## Inputs / Expected Context  
- A list of components to install.  
- A required output that depends on prior components.  
- A set of pre-installed or available components (starting_stock).  
- Work units and remaining calls to manage installation steps.  

## Workflow  
1. **Identify Dependencies**: Determine the order of components based on prerequisite rules (e.g., `install_runtime` before `install_glyph`).  
2. **Install Components**: Execute installations in sequence, ensuring each step is valid (no missing prerequisites or already-ready components).  
3. **Verify Readiness**: Confirm all required outputs (e.g., `export_ready`, `pdf_ready`) are present in `available_outputs`.  
4. **Submit**: Finalize the task by submitting the work image when all requested outputs are confirmed ready.  

## Verification  
- Check that all required outputs (e.g., `export_ready`, `pdf_ready`) are present in `available_outputs`.  
- Ensure no installation steps voided the image due to missing prerequisites or redundant installations.  

## Constraints / Guardrails  
- **Single-Use Installation**: Install components only when unready; reinstallation is prohibited.  
- **Dependency Checks**: Prerequisites must be met before installing a component.  
- **Reordering**: Independent components can be reordered, but dependency chains must be respected.  
- **Submission**: Submit only when all requested outputs are confirmed ready.  

## Output  
A completed installation sequence where all required components are installed in a valid order, and the requested output(s) are ready for submission.
