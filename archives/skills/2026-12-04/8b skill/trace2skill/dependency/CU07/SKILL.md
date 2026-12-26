# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Critical Workflow Steps
1. **Always inspect** available_outputs and episode_completed_operations before installing any component
2. **Verify prerequisites** for target components (e.g., layout_ready, pdf_ready) using inspect
3. **Install only required components** explicitly tied to required_output
4. **Submit immediately** upon achieving required_output to prevent workflow extension errors
5. **Install components in dependency order**: foundation components (layout, text) must precede higher-level components (PDF, export)

### Dependency Verification
1. Always use `inspect` before installing components to confirm all prerequisites are available in `available_outputs`
2. Prioritize installing components in dependency order (e.g., layout_ready, text_ready, font_ready) before Preview
3. Do not assume dependencies; verify explicitly via task instructions

### Validation Checklists
- Before installation: Cross-reference available_outputs with required_output's prerequisites
- During installation: Skip components not in the target's dependency tree
- After installation: Ensure all required outputs are directly fulfilled without indirect chains


## New Section

## Mandatory Inspection Protocol
Before any installation:
- Call `inspect` to confirm available_outputs
- Validate dependencies for target components
- Ensure no missing_processing_prerequisite errors
- Document all completed_operations for traceability

> [reference:dependency-checks.md](references/dependency-checks.md) for detailed verification procedures
## Workflow
1. Inspect starting_stock and required_output to identify exact dependencies
2. Only install components explicitly needed for the target output
3. Submit immediately after achieving the required output

## Critical Checks
- Verify all installed components are required by the target
- Submit before performing any additional actions
- Never install components that aren't in the required_output list

- [dependency-patterns](references/dependency-patterns.md)

- [installation-checklist](references/installation-checklist.md)

- [installation-patterns](references/installation-patterns.md)


## File references/dependency-checks.md

## Dependency Verification Checklist
1. Cross-reference starting_stock with required_output
2. Use `inspect` to identify missing components
3. Confirm prerequisite availability in available_outputs
4. Only install components with confirmed dependencies
5. Document installation sequence for audit

## File references/dependency-patterns.md

## Dependency Patterns

### Foundational Components
Always install runtime, glyph, font, and text before target components. These provide essential outputs for subsequent processing.

### Resource Efficiency
Install components in sequences where each output is immediately consumed by the next operation. This preserves work units and avoids unnecessary steps.

### Submission Checklist
- Verify all required outputs are in available_outputs
- Confirm no prerequisites are missing
- Ensure installation order aligns with dependency chains

### Dependency Sequences
- **Runtime first**: Install `runtime_ready` before `layout_ready`, `pdf_ready`, or `print_ready`.
- **Font/Glyph chain**: `font_ready` → `glyph_ready` → `text_ready`.
- **Preview dependencies**: `raster_ready` and `screen_ready` must exist before `preview_ready`.

## File references/installation-checklist.md

## Installation Checklist
1. Verify starting_stock and required_output before installation
2. Install components in dependency order: export, font, glyph, layout, text, raster, screen, preview, print, runtime, pdf
3. Prioritize low-work-unit installations first
4. Confirm all outputs are ready before submitting
5. Use this checklist for submission: 
   - All requested outputs must be explicitly available
   - No installation attempts remaining
   - No missing prerequisites
   - Work units sufficient for critical installations

## File references/installation-patterns.md

## Installation Patterns

### Prioritized Output Workflow
Install required components directly (e.g., `raster_ready`) first to minimize steps. Example:
1. Install `raster_ready`
2. Submit when all requested outputs are ready

### Resource Management
Use 1 work unit per installation. Maintain ≥5 units for submission.

### Flexible Ordering
Non-critical components can be installed first, but ensure prerequisites are met implicitly through system validation.

