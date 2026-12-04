# Export and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation where foundational dependencies (font, glyph, layout, raster, runtime, text) are already present.

## Possible Strategies
Install Export and Print components directly using their respective tools, leveraging already-present foundational dependencies. Verify prerequisites for Export (PDF) if needed.

## Retrieved Lessons
- **runtime-glyph-font-text-chain**: Confirms foundational dependencies (runtime, glyph, font, text) are already present in starting_stock.
- **dependency-cu05-cu05-r14**: Shows Print can be installed directly after verifying base dependencies.
- **dependency-cu05-cu05-r01**: Suggests Export may require additional prerequisites like PDF, which may need verification.

## Execution Checklist
1. **Verify Export Readiness**:
   - Use `inspect` to confirm `export_ready` is not already present.
   - If missing, check if `pdf_ready` is present (via `inspect`). If not, install `install_pdf` to produce `pdf_ready`.
   - Install `install_export` to produce `export_ready`.

2. **Verify Print Readiness**:
   - Use `inspect` to confirm `print_ready` is not already present.
   - Install `install_print` to produce `print_ready`.

3. **Final Verification**:
   - Use `inspect` to confirm both `export_ready` and `print_ready` are present in `available_outputs`.
   - Submit using `submit_installation` when both required outputs are ready.

## Cautions
- Avoid installing components that are already ready (e.g., font, glyph, text) as this would void the image.
- Ensure `pdf_ready` is installed before `export_ready` if required (based on retrieved skill patterns).
- Submit only when both `export_ready` and `print_ready` are confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.