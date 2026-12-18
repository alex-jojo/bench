# Install Export and Preview Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components on a workstation with available starting stock components (font_ready, glyph_ready, runtime_ready, text_ready) and submit when both export_ready and preview_ready are achieved.

## Possible Strategies
1. **Verify Starting Stock**: Confirm pre-installed components (font_ready, glyph_ready, runtime_ready, text_ready) using `inspect`.
2. **Install Required Outputs**: Directly install `export_ready` and `preview_ready` since they are the target outputs and no explicit dependencies are mandated for these components.
3. **Resource Management**: Use 2 work units for installations (1 for each component) within the 11 available units.
4. **Submission**: Confirm both outputs are ready before submitting.

## Retrieved Lessons
- **Dependency Priority**: Avoid installing non-essential components (e.g., `print_ready`, `screen_ready`) that could void the image. Focus strictly on `export_ready` and `preview_ready`.
- **Sequential Workflow**: Use the `inspect` tool to validate available outputs before installation. Install components in the order of target requirements.
- **Submission Validity**: Submit only when both `export_ready` and `preview_ready` are confirmed in `available_outputs`.

## Execution Checklist
1. **Inspect Initial State**:  
   - Use `inspect` to verify `font_ready`, `glyph_ready`, `runtime_ready`, `text_ready` are present.  
   - Confirm 11 work units and 13 remaining calls.  

2. **Install Export Component**:  
   - Execute `install_export` to produce `export_ready`.  
   - Consume 1 work unit.  

3. **Install Preview Component**:  
   - Execute `install_preview` to produce `preview_ready`.  
   - Consume 1 work unit.  

4. **Submit Installation**:  
   - Use `submit_installation` only when both `export_ready` and `preview_ready` are in `available_outputs`.  

## Cautions
- **No Prerequisite Checks**: This workflow assumes `export_ready` and `preview_ready` have no missing dependencies. If prerequisites are required, they must be validated via `inspect` before installation.  
- **Resource Limits**: Ensure installations do not exceed 11 work units.  
- **No Redundant Steps**: Avoid installing components not in the required output (`font_ready`, `glyph_ready`, etc.) to prevent unnecessary resource use.  
- **Single-Use Installations**: Reinstalling or skipping steps will void the image.  

Current observations and environment feedback always override this skill.