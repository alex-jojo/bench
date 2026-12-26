# Print Installation Dependency Checkflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (print_ready) by verifying dependencies and avoiding image voiding when starting from glyph_ready and runtime_ready.

## Possible Strategies
Verify if Print installation prerequisites are satisfied using existing glyph_ready and runtime_ready, then install Print component directly if no missing dependencies exist.

## Retrieved Lessons
- **component-installation-hierarchical-dependency-workflow**: Explicit dependency chain verification to prevent image voiding.
- **component-installation-prerequisite-dependencies**: Sequential dependency fulfillment pattern.
- **dependency-cu08-cu08-r04**: Glyph and runtime readiness as foundational components.
- **dependency-cu08-cu08-r06**: Glyph's relationship to Print component installation.

## Execution Checklist
1. **Inspect** the current available outputs and resources to confirm no unmet dependencies exist for Print installation. This will verify if glyph_ready and runtime_ready are sufficient prerequisites.
2. If inspection confirms no missing dependencies, **install_print** to produce print_ready.
3. **Submit_installation** immediately after print_ready is achieved to avoid unnecessary operations and conserve work units.

## Cautions
- Assume no implicit dependencies beyond glyph_ready and runtime_ready unless inspection reveals otherwise.
- Installing Print with missing prerequisites will permanently void the image.
- Work units are limited (11 available) so avoid unnecessary operations.

Current observations and environment feedback always override this skill.