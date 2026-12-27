# Install Export, Preview, and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components to achieve the required outputs (export_ready, preview_ready, print_ready) while adhering to installation rules and resource constraints.

## Possible Strategies
1. **Inspect** the current state to confirm available outputs and remaining resources.
2. **Install** the Export component if not already ready.
3. **Install** the Preview component if not already ready.
4. **Install** the Print component if not already ready.
5. **Submit** when all required outputs are confirmed as ready.

## Retrieved Lessons
- **dependency-cu01-cu01-r13**: Use sequential installation for Print readiness, ensuring components are installed in order.
- **dependency-cu01-cu01-r05**: Manage component dependencies by verifying prerequisites before installation.
- **dependency-cu01-cu01-r07**: Follow single-use installation rules to avoid voiding the image.

## Execution Checklist
1. **Inspect** the current state to confirm available outputs (font_ready, glyph_ready, runtime_ready are already ready; export_ready, preview_ready, print_ready are not).
2. **Install Export** using `install_export` to produce `export_ready`.
3. **Install Preview** using `install_preview` to produce `preview_ready`.
4. **Install Print** using `install_print` to produce `print_ready`.
5. **Submit** using `submit_installation` when all three outputs are confirmed as ready.

## Cautions
- Avoid installing unnecessary components (e.g., Font, Glyph, Runtime are already ready).
- Monitor work units and ensure prerequisites are met before installation.
- Submit only when all required outputs (export_ready, preview_ready, print_ready) are confirmed as ready.
- If any component is already ready, avoid reinstalling it to prevent voiding the image.