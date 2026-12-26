# Export and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with no pre-installed components, following prerequisite dependencies to avoid image voiding.

## Possible Strategies
1. Install common prerequisites (Runtime, Glyph, Font) first
2. Install Export-specific dependencies (Layout, PDF) and Print-specific dependencies (Text, Raster) in parallel
3. Install Export and Print components after their prerequisites are met
4. Submit only when both required outputs are confirmed

## Retrieved Lessons
- **Component Installation Prerequisite Chain Pattern**: Validates dependencies before installation to prevent irreversible failures
- **Print Component Installation Sequence**: Requires Runtime → Glyph → Font → Text → Raster → Print
- **Export Installation Sequence**: Requires Runtime → Glyph → Font → Layout → PDF → Export

## Execution Checklist
1. **Inspect** available outputs to confirm no components are pre-installed
2. Install Runtime component (produces `runtime_ready`)
3. Install Glyph component (produces `glyph_ready`)
4. Install Font component (produces `font_ready`)
5. Install Layout component (produces `layout_ready`) for Export
6. Install Text component (produces `text_ready`) for Print
7. Install PDF component (produces `pdf_ready`) for Export
8. Install Raster component (produces `raster_ready`) for Print
9. Install Export component (produces `export_ready`)
10. Install Print component (produces `print_ready`)
11. **Submit** when both `export_ready` and `print_ready` are confirmed

## Cautions
- Installing components without validated prerequisites will permanently void the image
- Each installation consumes 1 work unit and 1 call (total 9 calls for components + 1 submission)
- Must submit only when both required outputs are explicitly ready in `available_outputs`
- Avoid parallel installations that could create dependency conflicts

Current observations and environment feedback always override this skill.