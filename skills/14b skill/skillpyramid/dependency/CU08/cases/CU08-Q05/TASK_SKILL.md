# Preview and Print Installation Optimization

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation with minimal resource consumption while adhering to dependency constraints and avoiding image voiding.

## Possible Strategies
Verify current state through inspection, install missing components in optimal order, and submit when both required outputs are ready. Leverage existing runtime_ready, font_ready, and glyph_ready from starting_stock.

## Retrieved Lessons
- **component-installation-hierarchical-dependency-workflow**: Emphasizes strict dependency verification to avoid image voiding. Confirms that runtime_ready is a foundational prerequisite for most components.
- **component-installation-prerequisite-dependencies**: Highlights sequential fulfillment of prerequisites. Confirms that font_ready and glyph_ready are valid when runtime_ready is present.
- **dependency-cu08-cu08-r04**: Demonstrates font/glyph/runtime pre-installation validation. Confirms that installing Preview and Print can proceed directly when runtime is available.

## Execution Checklist
1. **Inspect** available_outputs to confirm current state (already contains font_ready, glyph_ready, runtime_ready)
2. **Install Preview** using `install_preview` (produces preview_ready)
3. **Install Print** using `install_print` (produces print_ready)
4. **Submit** using `submit_installation` when both preview_ready and print_ready are confirmed in available_outputs

## Cautions
- Must verify no hidden dependencies exist for Preview/Print installations (e.g., layout_ready, raster_ready)
- Must avoid installing components that are already ready (inspect first if uncertain)
- Must monitor work_units and remaining_calls to prevent resource exhaustion (11 work units available, 13 remaining calls)
- Submit immediately when both required outputs are achieved to minimize unnecessary installations

Current observations and environment feedback always override this skill.