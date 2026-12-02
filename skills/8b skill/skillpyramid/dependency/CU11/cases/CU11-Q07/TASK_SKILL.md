# Install Export and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components with dependency management to meet the workstation task requirements.

## Possible Strategies
1. Install Runtime as a prerequisite for both Export and Print
2. Follow the verified sequence for Export readiness (Glyph → Font → Layout → PDF → Export)
3. Install Print after ensuring all prerequisites are met
4. Submit when both export_ready and print_ready are confirmed

## Retrieved Lessons
- **Runtime Prerequisite**: Both Export and Print require Runtime (from dependency-cu11-cu11-r01 and dependency-cu11-cu11-r13)
- **Sequential Installation**: Export requires Glyph → Font → Layout → PDF → Export sequence (from dependency-cu11-cu11-r01)
- **Dependency Verification**: Always check available_outputs before installation (from dependency-cu11-cu11-r06)
- **Resource Management**: Track work units (11 available) and remaining calls (13) to avoid premature exhaustion

## Execution Checklist
1. **Install Runtime**:
   - Use `install_runtime` tool
   - Verify `runtime_ready` appears in available_outputs via `inspect`

2. **Install Export Components**:
   - Install `glyph_ready` using `install_glyph`
   - Install `font_ready` using `install_font`
   - Install `layout_ready` using `install_layout`
   - Install `pdf_ready` using `install_pdf`
   - Install `export_ready` using `install_export`
   - After each step, use `inspect` to confirm availability

3. **Install Print Component**:
   - Use `install_print` tool
   - Confirm `print_ready` appears in available_outputs via `inspect`
   - Ensure no missing prerequisites (e.g., `layout_ready` or `text_ready`)

4. **Submit Installation**:
   - Use `submit_installation` tool
   - Confirm both `export_ready` and `print_ready` are in available_outputs

## Cautions
- Installing components with missing prerequisites voids the image
- Limited work units (11) and calls (13) require efficient use
- Verify available_outputs before each installation
- If any installation fails, restart from the last confirmed state
- Do not install components that are already ready

Current observations and environment feedback always override this skill.