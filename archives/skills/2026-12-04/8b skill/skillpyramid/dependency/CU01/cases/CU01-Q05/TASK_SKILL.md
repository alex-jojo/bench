# Preview and Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the `preview_ready` and `print_ready` components when they are not already available, ensuring all dependencies are met and submitting the work order when both outputs are ready.

## Possible Strategies
1. Verify starting_stock contains required prerequisites (font_ready, glyph_ready, runtime_ready)
2. Install missing components in dependency order: text_ready → preview_ready → print_ready
3. Submit installation when both required outputs are available

## Retrieved Lessons
- **runtime-installation**: Ensure runtime_ready is available before installing dependent components
- **dependency-cu01-cu01-r12**: Preview requires runtime_ready and text_ready
- **dependency-cu01-cu01-r11**: Sequential installation of components with dependency checks

## Execution Checklist
1. **Verify starting_stock**: Confirm font_ready, glyph_ready, and runtime_ready are available via `inspect`
2. **Install text_ready**: Execute `install_text` to produce `text_ready` (required for preview)
3. **Install preview_ready**: Execute `install_preview` to produce `preview_ready` (required output)
4. **Install print_ready**: Execute `install_print` to produce `print_ready` (required output)
5. **Final verification**: Use `inspect` to confirm both `preview_ready` and `print_ready` are in `available_outputs`
6. **Submit installation**: Execute `submit_installation` when all required outputs are ready

## Cautions
- **Missing prerequisites**: Installing preview_ready without text_ready will void the image
- **Resource constraints**: Each installation consumes 1 work unit (total 3 units used)
- **Single-use rule**: Installing already-ready components (e.g., re-installing font_ready) will void the image
- **Submission condition**: Only submit when both preview_ready and print_ready are confirmed in `available_outputs`

Current observations and environment feedback always override this skill.