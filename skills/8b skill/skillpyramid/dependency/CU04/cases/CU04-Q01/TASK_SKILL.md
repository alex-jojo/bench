# Install Export and Preview Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components to meet the target workstation requirements while respecting prerequisite dependencies and resource constraints.

## Possible Strategies
1. Verify available outputs and resource state
2. Install missing Export component (export_ready)
3. Install missing Preview component (preview_ready)
4. Submit the completed installation

## Retrieved Lessons
- **Runtime/Glyph Foundation**: Use install-runtime-glyph to ensure foundational components are in place (already satisfied by starting_stock)
- **Preview Prerequisites**: Confirm runtime_ready, glyph_ready, and font_ready are available before installing preview_ready
- **Resource Management**: Monitor work units and remaining calls to avoid exceeding limits

## Execution Checklist
1. **Inspect Current State**: 
   - Use `inspect` to confirm available_outputs includes: font_ready, glyph_ready, runtime_ready, text_ready
   - Verify work_units (11) and remaining_calls (13) are sufficient for installation

2. **Install Export Component**:
   - Execute `install_export` to produce export_ready
   - Confirm export_ready appears in available_outputs

3. **Install Preview Component**:
   - Execute `install_preview` to produce preview_ready
   - Confirm preview_ready appears in available_outputs

4. **Submit Installation**:
   - Execute `submit_installation` to finalize the work order
   - Ensure both export_ready AND preview_ready are present before submission

## Cautions
- Installing already-ready components (e.g., font_ready) will void the image
- Verify runtime_ready, glyph_ready, and font_ready are present before installing preview_ready
- Work units and remaining calls are limited resources (11 work_units, 13 calls)
- Do not install screen_ready unless explicitly required by the task
- Submission only succeeds when both required outputs are present