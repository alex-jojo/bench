# Preview and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation where their prerequisites (Runtime, Glyph, Font, Text, Raster) are already satisfied in the starting stock.

## Possible Strategies
1. Use `inspect` to confirm Preview and Print are not already ready.
2. Install Preview directly since all prerequisites (Runtime, Glyph, Font, Text, Raster, Screen) are present in starting_stock.
3. Install Print directly since its prerequisites (Runtime, Glyph, Font, Text, Raster) are already satisfied.
4. Submit when both outputs are ready.

## Retrieved Lessons
- From **dependency-cu12-cu12-r13**: Print installation requires Runtime, Glyph, Font, Text, and Raster to be installed first. These are already present in starting_stock.
- From **dependency-cu12-cu12-r14**: Print depends on Raster, which is already satisfied in starting_stock.
- From **dependency-cu12-cu12-r16**: Raster is already present in starting_stock, eliminating the need for additional installations.

## Execution Checklist
1. Use `inspect` to verify current available_outputs and confirm Preview and Print are not already ready.
2. If Preview is not ready, execute `install_preview` (consumes 1 work unit and 1 call).
3. If Print is not ready, execute `install_print` (consumes 1 work unit and 1 call).
4. After both installations, use `submit_installation` to finalize the work order.

## Cautions
- Installing components with missing prerequisites will void the image. Always use `inspect` to confirm dependencies are already satisfied.
- Do not reinstall components that are already marked as ready in starting_stock.
- Ensure work units and remaining calls are sufficient for installations before proceeding.

Current observations and environment feedback always override this skill.