# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
See [Workflow Patterns](references/workflow-patterns.md) and [Dependency Patterns](references/dependency-patterns.md) for detailed dependency relationships and installation rules.
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Verify starting_stock matches task description before installing any components. Confirm required_output is fully available in available_outputs before submitting_installation. Install components in this proven sequence: runtime → glyph → font → text → layout → pdf. Always inspect available_outputs before installation to avoid missing prerequisites. Check remaining_work_units before each installation. Submit only when all requested outputs (e.g., pdf_ready) are present in available_outputs.

Always inspect available_outputs first. Install only the missing components required for the requested outputs. Submission is valid when all requested outputs are present, regardless of installation order.


## New Section

## Critical Workflow Steps
- **Dependency Validation**: Confirm installation order from starting_stock to target_output
- **Resource Management**: Always check remaining_work_units before installation
- **Submission Criteria**: Execute submit_installation only when all required outputs are available
- **Installation Sequence**: Follow runtime → glyph → font → text → layout → pdf when components are missing from starting_stock
- **Pre-Installation Check**: Use `inspect` to validate dependencies before installation
- **Critical Warning**: Installing unrelated components voids the work order. Always validate required_output sufficiency before proceeding.

## File references/dependency-patterns.md

## Dependency Installation Patterns
- Independent components can be installed in any order
- Always verify starting_stock before installation
- Required outputs must be present at submission
- Never install components not listed in required_output

## File references/workflow-patterns.md

## Layout Component Workflow
When targeting layout_ready:
- Start with runtime_ready as foundational
- Install glyph_ready before font_ready
- Text_ready requires font_ready
- Layout depends on text and glyph components
- Verify all dependencies are in available_outputs before installation

