# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.
See [workflow-patterns.md](references/workflow-patterns.md) for dependency installation strategies.

Before installing any component:
1. Use `inspect` to verify all prerequisites are in `available_outputs`
2. Confirm all prerequisites for the target component are present
3. Validate dependencies in installation order
4. Only install components explicitly required for the target output
5. Always verify the task's required_output and install only necessary components
6. Submit immediately upon achieving the required output (e.g., text_ready) to avoid irreversible failures from unnecessary installations
7. Adhere to explicit and implied dependency requirements, installing components in an order that follows dependency chains
8. Regularly check resource usage to avoid unnecessary installations
Failure to follow these steps causes irreversible failures and resource waste.

## Verification Before Submission
Confirm all required outputs are available in available_outputs before submitting. Wait for final output (e.g., "screen_ready") to ensure task requirements are met.

## Resource Management
Monitor work units and remaining calls. Optimize installation sequence to maintain sufficient resources for subsequent steps. Avoid premature exhaustion of work units.

## Dependency Installation Strategy
Identify and install components that are prerequisites for the target output. Install missing components in dependency order to avoid irreversible failures.


## Dependency Management
- **Always inspect** `available_outputs` before installing any component to verify prerequisites
- **Use `inspect` after each installation** to confirm progress and available components
- **Map dependencies systematically** to ensure required components are installed in the correct order
- **Warning**: Missing prerequisites cause irreversible failures and void the work image

## Critical Workflow Steps
1. **Verify prerequisites** using `inspect` before installing any component.
2. **Submit immediately** after achieving `glyph_ready` to avoid resource exhaustion.
3. **Install only required components** (only `glyph_ready` is needed for this task).
4. Use the [dependency checklist](references/dependency-checklist.md) for validation

## References
- [Dependency Checklist](references/dependency-checklist.md): Validate component dependencies before installation.

- [Dependency Checks](references/dependency-checks.md)


## Learning objective

## Dependency Verification
1. Use `inspect` to check available_outputs before installation
2. Confirm all required components (e.g., layout_ready, text_ready) are present
3. Never install a component without its prerequisites

## Installation Order
Follow dependency hierarchy: font → glyph → layout → text → pdf/print/export

## File references/dependency-checklist.md

## Dependency Verification Checklist
- Confirm `available_outputs` contains all prerequisites for the target component.
- Check if the component is explicitly required by the task goal.
- Ensure no unnecessary components are installed after target achievement.
- Validate installation order aligns with dependency constraints.

## File references/dependency-checks.md

## Dependency Verification
1. Cross-check available_outputs with required_output
2. Confirm all prerequisites are in starting_stock or previously installed
3. Avoid installing components not explicitly needed for the target state
4. Use inspect tool before any installation to validate readiness

## File references/workflow-patterns.md

## Dependency Installation Patterns

### Sequential Dependencies
Install components in order of prerequisite relationships. For example:
1. Install foundational components (text_ready, font_ready)
2. Build intermediate components (layout_ready, glyph_ready)
3. Final components (export_ready, pdf_ready)

### Work Unit Optimization
Perform resource-intensive installations (e.g., install_raster) when work units are abundant. Save submission for last to minimize risks.

