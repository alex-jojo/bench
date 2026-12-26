# Export and Print Installation Dependency Management

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with no pre-existing outputs, ensuring all dependencies are met to avoid image voiding.

## Possible Strategies
1. Inspect initial state to confirm no pre-existing outputs
2. Install foundational components in dependency-compliant order
3. Verify readiness through inspection after each installation
4. Submit when both export_ready and print_ready are confirmed

## Retrieved Lessons
- Avoid image voiding through prerequisite validation (component-installation-dependency-management)
- Sequential validation of installation dependencies (systematic-component-installation-dependency-management)
- Risk-minimized execution through inspection and validation (component-installation-dependency-framework)
- Print installation prerequisites verification (dependency-cu05-cu05-r14)
- Export dependency chain installation order (dependency-cu05-cu05-r01)
- Print installation sequence validation (dependency-cu05-cu05-r13)

## Execution Checklist
1. **Inspect** initial state to confirm no pre-existing outputs and verify available work units
2. **Install runtime** (foundation for most components)
3. **Install glyph** (prerequisite for font and text)
4. **Install font** (required for text and export)
5. **Install text** (common prerequisite for export and print)
6. **Install layout** (specific prerequisite for export)
7. **Install pdf** (specific prerequisite for export)
8. **Install raster** (specific prerequisite for print)
9. **Install export** after confirming all prerequisites are in available_outputs
10. **Install print** after confirming all prerequisites are in available_outputs
11. **Inspect** final state to confirm both export_ready and print_ready are present
12. **Submit_installation** when both required outputs are confirmed

## Cautions
- Installing components with missing prerequisites will void the image
- Work units must be sufficient for installation attempts (11 available)
- Do not reinstall already-ready components
- Submission must occur only when both required outputs are confirmed ready
- Verify dependencies through inspection before each installation attempt
- Avoid speculative installations without confirmed prerequisites

Current observations and environment feedback always override this skill.