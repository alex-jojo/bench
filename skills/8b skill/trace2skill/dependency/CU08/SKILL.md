# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Failure to install required prerequisites for Export (e.g., layout, raster, or runtime) will irreversibly void the work image. Each component may have hidden dependencies; do not assume completeness. Always validate output availability before proceeding with installation.

Always:
1. Use `inspect` to verify available_outputs and remaining work units before installation
2. Confirm all prerequisites for the target component are installed
3. Prioritize components directly required for the requested output
4. Monitor resource availability to avoid premature exhaustion
5. Inspect available_outputs after each installation step
6. Only install components explicitly needed for the required_output
7. Avoid redundant installations that may introduce unmet dependencies
8. Follow critical path dependencies (e.g., Layout → Screen)

Install components in this order: runtime → glyph → font → text. Verify each prerequisite is complete before installing dependent components. This prevents installation failures and minimizes rework.

### Validation Checkpoints
1. Inspect available_outputs first using the `inspect` tool to confirm prerequisites
2. Verify "font_ready" and "export_ready" appear in available_outputs before submission
3. Check available_outputs after each installation to track progress
4. Only submit when all requested outputs (e.g., export_ready, pdf_ready) are explicitly listed in available_outputs. Reserve at least 2 work units for final submission.

### Work Unit Management
Prioritize installations with direct output dependencies. Avoid installing components with no clear output impact. Submit immediately when all requested outputs are complete to preserve work units.


## New Section

## Critical Workflow Steps
1. Always validate component dependencies via `inspect` before installation
2. Verify required outputs from the task description before installation
3. Check available_outputs for prerequisites before installing any component
4. Prioritize layout, raster, and runtime components before higher-level components like Export
5. Stop immediately once the requested output is achieved
6. Avoid installing non-essential components after achieving the target output
7. Submit the work order as soon as the required output is complete
8. Validate available_outputs against starting_stock and installation dependencies before proceeding

- [dependency-patterns](references/dependency-patterns.md)

## File references/dependency-patterns.md

## Dependency Verification Checklist
1. Cross-reference starting_stock and required_output
2. Use `inspect` to check for missing prerequisites
3. Install only components needed for the target output
4. Track work units after each installation attempt
5. Verify critical path dependencies (e.g., Layout → Screen)

Example: Preview requires [list dependencies] which must be installed first

