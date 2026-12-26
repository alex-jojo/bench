# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Before installing any component:
1. Use `inspect` to verify available_outputs contains all required prerequisites
2. Confirm dependencies like Layout/Text are installed before Export
3. Install foundational components (Layout, Text, Font) first
4. Check starting_stock and required_output to infer correct installation order
5. Install only components explicitly needed for the target output
6. Avoid installing components already present or not required
7. Submit immediately upon achieving the required output to conserve work units
8. Critical warning: Missing prerequisites lead to irreversible failure and work unit loss
9. Validate dependency chains using `inspect` to prevent errors
10. Example: PDF installation requires layout_ready and text_ready

Follow these validated patterns:
- Install components in dependency order (runtime → glyph → font → export/pdf)
- Manage work units incrementally to preserve capacity
- Validate all required outputs before submission
- Avoid installing unnecessary components

Use the public tool interface strictly for component installation and inspection.


## New Section

## Critical Workflow Steps
1. Read starting_stock and target output
2. Apply learned dependencies to identify required components
3. Install only components needed for required_output
4. Verify prerequisites before installation
5. Submit when all requested outputs are ready

### Dependency Prioritization
Install foundational components (runtime, glyph, font) before dependent ones (export, layout, pdf). Prerequisites must be ready before installing higher-level components.

### Key Principles
- **Dependency-first**: Always satisfy prerequisites before requiring outputs
- **Target-focused**: Install only components needed for the final output
- **Immediate submission**: Finalize work orders as soon as all requested outputs are confirmed available
- **Resource efficiency**: Balance installation sequence to maintain sufficient work units for the entire workflow

- [dependency-checklist](references/dependency-checklist.md)

## File references/dependency-checklist.md

## Dependency Verification Checklist
- Confirm required_output from task description
- Cross-reference with starting_stock
- Validate component prerequisites using available_outputs
- Never install components not explicitly needed
- Always check for missing_processing_prerequisite errors
- Submit only when all requested outputs are ready

