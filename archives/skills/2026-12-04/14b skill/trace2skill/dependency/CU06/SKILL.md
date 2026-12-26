---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer and apply component dependency chains from historical work orders to ensure proper installation order and efficient resource use. Prioritize foundational components, submit immediately when targets are met, and follow sequential dependency fulfillment patterns.



## Critical Workflow Guidelines

### Prerequisite Verification
1. **Inspect dependencies first**: Use the `inspect` tool to verify required prerequisites for any component before installation (e.g., confirm `layout_ready` exists before installing `print_ready`).
2. **Follow dependency hierarchy**: Install components in order: runtime → layout → export → preview. Never install a component without its prerequisites.
3. **Check available_outputs**: Confirm no prior installations meet the target before proceeding.

### Minimal Installation
1. **Target-focused installation**: Only install components directly required for the requested output (e.g., `pdf_ready` requires `layout_ready` and `raster_ready`).
2. **Avoid redundant work**: Skip non-target components like `glyph` or `font` unless explicitly required by inspection.

### Submission Protocol
1. **Submit immediately**: Use `submit_installation` when the required output is ready, without installing additional components.
2. **Validate before committing**: Confirm all prerequisites are met via inspection before installing any component to prevent image voiding.

### Action Checklist
- [ ] Use `inspect` to read `available_outputs` and confirm required output
- [ ] Use `inspect` to verify dependencies for each component before installation
- [ ] Install only components required for the target output
- [ ] Submit immediately when required output is ready (do not install extra components)



## Key Strategies
- **Prerequisite-Driven Order**: Install Runtime → Glyph → Font → Text → Layout → Raster → Print to satisfy dependencies
- **Target-Focused Minimalism**: Only install components directly contributing to required_output
- **Sequential Execution**: Execute installations in determined order without intermediate inspections when dependencies are clear



## Verification & Resource Management
1. Confirm required outputs appear in available_outputs before submission
2. Track work units and remaining calls to avoid resource exhaustion
3. Avoid installing irrelevant components (e.g., PDF, Export) unless explicitly needed for required_output



## Submission Optimization
Submit immediately upon achieving the required output (e.g., text_ready) to conserve work units. Avoid redundant installation attempts after submission is possible.



## Installation Order Rules
Install foundational components (Runtime, Glyph, Font) before dependent components (Text, Layout, Raster, Print) to avoid irreversible image voiding. Always verify prerequisites through inspect calls before installing dependent components.



## Dependency Fulfillment Sequence
Follow a logical sequence to satisfy dependencies: Install base components first (Runtime), then supporting components (Glyph, Font), followed by dependent ones (Text, Layout, Raster, Print). PDF and Export require Layout but are installed only if explicitly needed. Use inspect to validate each step's completion before proceeding.
