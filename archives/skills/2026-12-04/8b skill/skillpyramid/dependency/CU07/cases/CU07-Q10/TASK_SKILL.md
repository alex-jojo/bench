# Install Preview Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install `preview_ready` component on the workstation when all prerequisite components are already available in `starting_stock`.

## Possible Strategies
1. Confirm `preview_ready` is missing from `available_outputs`
2. Install `preview_ready` using `install_preview`
3. Submit installation when all required outputs are ready

## Retrieved Lessons
- **dependency-cu07-cu07-r06**: Preview installation may fail due to unlisted dependencies or work unit constraints. Verify prerequisites before installation.
- **dependency-cu07-cu07-r09**: Shared runtime-glyph sequence ensures foundational components are installed before dependent tasks.
- **dependency-cu07-cu07-r17**: Sequential installation order with dependency validation prevents irreversible failures.

## Execution Checklist
1. **Confirm missing components**: Verify `preview_ready` is not in `available_outputs` (initial observation confirms this)
2. **Install Preview**: Execute `install_preview` to produce `preview_ready` (costs 1 work unit, 11 available)
3. **Submit installation**: Use `submit_installation` when `preview_ready` is in `available_outputs` and all required outputs are met

## Cautions
- **Prerequisite validation**: Ensure no hidden dependencies for `preview_ready` (observed failures suggest potential unlisted requirements)
- **Work unit management**: 11 work units available for installation (1 unit consumed by `install_preview`)
- **State consistency**: Avoid installing already-ready components (starting_stock confirms `preview_ready` is missing)
- **Submission timing**: Submit only when `preview_ready` is explicitly produced in `available_outputs`

Current observations and environment feedback always override this skill.