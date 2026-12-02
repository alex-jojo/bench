# Install Export and Print Components with Dependencies

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install `export_ready` and `print_ready` components by resolving their dependencies in an optimal order, ensuring all prerequisites are met before submission.

## Possible Strategies
1. Install foundational components required for `print_ready` (Runtime, Glyph, Font, Raster)
2. Install `export_ready` independently as it has no explicit dependencies
3. Verify both target outputs are available before submission

## Retrieved Lessons
- **dependency-cu03-cu03-r13**: Print requires sequential installation of Runtime → Glyph → Font → Raster → Print
- **dependency-cu03-cu03-r06**: Glyph installation depends on Runtime being available
- **dependency-cu03-cu03-r10**: PDF installation requires runtime/glyph foundation (reused for Print dependencies)
- **dependency-cu03-cu03-r05**: Direct installation of required components after shared foundation

## Execution Checklist
1. **Inspect initial state** to confirm no pre-installed components
2. **Install Runtime** (required for Glyph and Print)
3. **Install Glyph** (requires Runtime)
4. **Install Font** (required for Print)
5. **Install Raster** (required for Print)
6. **Install Print** (requires Runtime, Glyph, Font, Raster)
7. **Install Export** (independent component)
8. **Verify** both `export_ready` and `print_ready` are in `available_outputs`
9. **Submit installation** when all required outputs are confirmed

## Cautions
- Installing without prerequisite components will void the image
- Work units are limited (11 available)
- Must verify component availability before installation
- Submission requires both target outputs to be complete
- Installing components with missing prerequisites will end the order
- The sequence of independent installations (e.g., Font/Raster) may be reordered but dependencies must be resolved

Current observations and environment feedback always override this skill.