# Preview and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation with existing Font, Glyph, and Runtime components, ensuring dependency compliance while minimizing calls.

## Possible Strategies
1. Validate dependencies using observed rules from prior installations (e.g., Preview requires Layout, Print may require Raster).
2. Install missing prerequisites in dependency-compliant order.
3. Submit only when both preview_ready and print_ready are confirmed.

## Retrieved Lessons
- **Component Installation Dependency Validation and Ordering**: Systematic validation of dependencies and installation ordering to avoid irreversible failures.
- **Preview Dependency on Layout**: Preview requires Layout to be installed first (observed failure without Layout).
- **Print Installation Workflow**: Print may require Raster to be installed before it can succeed.

## Execution Checklist
1. **Inspect** available_outputs to confirm font_ready, glyph_ready, and runtime_ready are present (from starting_stock).
2. **Install Layout** if not already present (required for Preview installation).
3. **Install Preview** after Layout is ready.
4. **Install Raster** if not already present (potential prerequisite for Print).
5. **Install Print** after Raster is ready.
6. **Submit Installation** only when both preview_ready and print_ready are confirmed in available_outputs.

## Cautions
- Installing components with unmet prerequisites (e.g., Preview without Layout) voids the image.
- Avoid redundant installations of already-ready components (font_ready, glyph_ready, runtime_ready).
- Manage work units (11 available) and calls (13 remaining) efficiently to avoid exceeding limits.
- If Layout or Raster installation fails, investigate alternative dependencies or resource constraints.

Current observations and environment feedback always override this skill.