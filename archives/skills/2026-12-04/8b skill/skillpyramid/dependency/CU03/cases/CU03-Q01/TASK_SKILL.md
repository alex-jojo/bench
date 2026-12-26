# Install Export and Preview Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components to meet the target output requirements using existing foundational components from starting_stock.

## Possible Strategies
1. Verify foundational components (font_ready, glyph_ready, runtime_ready, text_ready) are available
2. Install Export component to produce export_ready
3. Install Preview component to produce preview_ready
4. Submit installation when both required outputs are available

## Retrieved Lessons
- Use `inspect` to confirm foundational components are present before installation
- Preview installation requires runtime/glyph foundation (already satisfied)
- Avoid redundant installations of already available components
- Work units must be available for installation attempts

## Execution Checklist
1. **Inspect Available Outputs**: Use `inspect` to confirm font_ready, glyph_ready, runtime_ready, and text_ready are in available_outputs
2. **Install Export**: Execute `install_export` to produce export_ready (consumes 1 work unit)
3. **Install Preview**: Execute `install_preview` to produce preview_ready (consumes 1 work unit)
4. **Submit Installation**: Use `submit_installation` when both export_ready and preview_ready are in available_outputs

## Cautions
- Do not install components that are already ready to avoid voiding the image
- Verify work_units are available before installation (minimum 2 units required)
- Confirm no missing prerequisites for Preview installation (runtime/glyph foundation already satisfied)
- Submission ends the work order, so ensure both required outputs are ready before final step

Current observations and environment feedback always override this skill.