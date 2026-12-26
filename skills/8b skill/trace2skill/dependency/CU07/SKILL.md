---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Before installing any component:
1. Verify starting_stock and available_outputs via `inspect`
2. Confirm required_output to identify minimal necessary components
3. Follow strict dependency order: runtime → glyph → font → text → layout → raster → screen → preview
4. Validate prerequisites (e.g., PDF requires layout_ready/text_ready) before installation
5. Track work units and avoid installing unrelated components (e.g., font/text when only export is needed)
6. Submit immediately when all requested outputs are confirmed in available_outputs

Critical workflow steps:
- Always inspect available_outputs before installation
- Prioritize direct dependencies to minimize work units
- Fail fast on missing prerequisites to prevent irreversible errors
- Final inspection required before submission to ensure complete output match


## Dependency Verification and Submission Guidelines

### Prerequisite Validation
- Critical components (PDF, Export) require prior installation of dependencies
- Use `inspect` after each installation step to confirm availability
- Fail fast if prerequisites are missing to avoid irreversible errors

### Installation Order
1. Install foundational components (Text, Font, Layout)
2. Proceed to intermediate components (Glyph, Raster, Screen)
3. Finalize with output components (PDF, Export, Preview)

### Submission Protocol
- Submit the work order as soon as all requested outputs are ready
- Do not install components not explicitly required by the target output

## Common Pitfalls

❌ Do not install unrelated components
❌ Do not skip prerequisite checks
❌ Do not submit without confirming all outputs
❌ Do not install components that are already ready
❌ Do not void the work image by installing with missing prerequisites

## Critical Workflow Steps

1. **Check starting_stock**: Confirm initial component availability.
2. **Install dependencies first**: Follow prerequisite order (e.g., Runtime → Glyph).
3. **Validate submission**: Ensure all required outputs are in available_outputs before submitting.