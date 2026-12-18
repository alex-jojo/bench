# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components to meet the target requirements while optimizing work unit usage and respecting prerequisite dependencies.

## Possible Strategies
1. Verify `export_ready` and `print_ready` are not already available via inspection.
2. Install missing prerequisites (pdf) to enable `export_ready`.
3. Install `export` and then `print` sequentially due to dependency constraints.
4. Submit when both required outputs are confirmed.

## Retrieved Lessons
- **Export Prerequisites**: Use the sequence glyph → font → text → layout → raster → pdf → export (from `dependency-cu07-cu07-r02`).
- **Print Dependency**: `print_ready` requires `export_ready` (from `dependency-cu07-cu07-r14`).
- **Runtime Readiness**: Ensure `runtime_ready` is present (already in starting stock).

## Execution Checklist
1. **Inspect** available_outputs to confirm `export_ready` and `print_ready` are missing.
2. **Install pdf** (if not present) to complete the Export prerequisite sequence.
3. **Install export** after confirming all prerequisites (pdf, font, glyph, text, layout, raster).
4. **Install print** only after `export_ready` is confirmed.
5. **Submit_installation** when both `export_ready` and `print_ready` are available.

## Cautions
- Installing with missing prerequisites (e.g., missing `pdf`) will void the image.
- Work units are limited (11 available); prioritize critical steps first.
- Sequential installations (export → print) are required due to dependency constraints.
- Do not skip or reorder steps; any deviation ends the order.