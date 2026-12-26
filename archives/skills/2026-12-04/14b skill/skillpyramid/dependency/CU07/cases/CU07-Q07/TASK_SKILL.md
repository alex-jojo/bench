# Export and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with no preloaded outputs, ensuring minimal calls and valid resource usage.

## Possible Strategies
Install required components in an order that minimizes resource expenditure while validating prerequisites implicitly through inspection and sequential execution. Reuse completed outputs and avoid redundant installations.

## Retrieved Lessons
- **component-installation-sequencing-with-prerequisite-validation**: Provides pattern for ordered installation with resource awareness.
- **dependency-cu07-cu07-r01**: Suggests Export installation may have implicit dependencies on glyph, font, text, layout, raster, and pdf.
- **dependency-cu07-cu07-r13**: Indicates Print installation may require specific sequencing of runtime, glyph, font, text, layout, and raster.

## Execution Checklist
1. **Inspect** the current image to confirm no outputs are ready and identify remaining resources.
2. **Install Runtime** if not already ready (required for Print and possibly other components).
3. **Install Glyph**, **Font**, **Text**, **Layout**, and **Raster** in sequence (prerequisites for both Export and Print).
4. **Install PDF** if required for Export (based on observed dependency chains).
5. **Install Export** after ensuring all prerequisites (including layout_ready) are met.
6. **Install Print** after ensuring all prerequisites (runtime, glyph, font, text, layout, raster) are met.
7. **Verify** both `export_ready` and `print_ready` are present in `available_outputs` via inspection.
8. **Submit** the work order using `submit_installation` when both required outputs are confirmed.

## Cautions
- Verify no hidden dependencies exist between components (e.g., `export_ready` might require additional untested prerequisites).
- Monitor work_units to avoid exceeding available resources (11 units available).
- Ensure installations are only performed when outputs are not already ready to prevent image voiding.
- Submission must occur only after both required outputs are confirmed to avoid invalid states.

Current observations and environment feedback always override this skill.