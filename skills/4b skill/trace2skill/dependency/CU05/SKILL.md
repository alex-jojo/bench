# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.



## Dependency Validation
Check that all prerequisites for "screen_ready" are installed before submission.

## Work Unit Management
Use work units only for installations. Do not attempt installations when no work units are available.

## Submission Check
Submit only when all required outputs (e.g., screen_ready) are confirmed in available_outputs. Final verification required before submission.



## Output Reusability
Review available_outputs after each step to determine if existing components can fulfill the required_output. Avoid installing new components if reusability is possible.

## Pre-Installation Checks
Use 'inspect' to verify available_outputs and prerequisites before installing any component. Check for component-specific dependencies (e.g., Preview requires 'layout_ready' and 'runtime_ready').

## Workflow Steps
1. Inspect available_outputs and required_output to identify missing components
2. Prioritize installing required_output first (e.g. 'print_ready')
3. Validate prerequisites for each component before installation
4. Only install components directly needed for required_output
5. Submit when all requested outputs are ready

## Warnings
- Do not install unrelated components (e.g. glyph, text)
- Always check prerequisites before installation
- Avoid premature installation of components with missing dependencies



## Installation Steps
1. Use `inspect` to verify all prerequisites before installing any component.
2. Install only components required for the target output.
3. Track installation order strictly: install font/glyph before layout/text before pdf.
4. After each install, inspect to confirm output readiness.
5. Follow this sequence: runtime → glyph → font → text → layout → pdf → export, and also raster → screen.
6. Monitor remaining work units and available_outputs after each installation.
7. Check prerequisites exist before installation.
8. Submit when all requested outputs are ready.

## Prerequisite Check
Before installing, ensure all dependencies are present in `available_outputs`.

## Reference: Prerequisite Checks
[Read this reference to verify dependencies before installation](references/prerequisite-checks.md)


## File references/prerequisite-checks.md

## Prerequisite Check Guide
Use `inspect` to verify all required components are present in `available_outputs` before installing. Example:
```python
inspect()
if 'font_ready' not in available_outputs:
    install_font()
```

