# Preview Installation with Text Prerequisite

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to achieve `preview_ready` output, leveraging existing `text_ready` from starting stock to avoid redundant installations.

## Possible Strategies
1. Confirm `text_ready` is available from starting_stock
2. Install `install_preview` to produce `preview_ready`
3. Submit installation when `preview_ready` is confirmed

## Retrieved Lessons
- **dependency-cu08-cu08-r11**: Direct installation of `preview_ready` is valid when `text_ready` is already present. Unnecessary installations of unrelated components (e.g., `runtime`, `font`) consume work units but do not invalidate the task.
- **runtime-glyph-font-text-installation**: While this sequence ensures `text_ready`, it is unnecessary here since `text_ready` is already in starting_stock.

## Execution Checklist
- **State Check**: Confirm `text_ready` is in `available_outputs` (already guaranteed by starting_stock)
- **Install Preview**: Execute `install_preview` to produce `preview_ready`
- **Submit Installation**: Use `submit_installation` when `preview_ready` is confirmed in `available_outputs`

## Cautions
- Do not install redundant components (e.g., `runtime`, `font`) as they consume work units without affecting task success
- Ensure `text_ready` is present before installing `preview` to avoid voiding the image
- Submission is only valid when `preview_ready` is confirmed

Current observations and environment feedback always override this skill.