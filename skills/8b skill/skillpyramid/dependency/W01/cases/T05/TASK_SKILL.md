# Produce Shaped Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:shape_joint` by directly executing the `shape_joint` tool when no prerequisites are indicated in starting_stock.

## Possible Strategies
1. **Direct Processing**: Execute `shape_joint` directly as no prerequisites are indicated in starting_stock.
2. **Prerequisite Check**: Verify if `activate_joint` or other dependencies are required using `inspect`.

## Retrieved Lessons
- **dependency-w01-r12**: Confirms `shape_joint` requires `activate_joint` and `form_core`, but starting_stock indicates no prior operations.
- **dependency-w01-r03**: Suggests `activate_joint` may be a prerequisite but is not explicitly required here.
- **dependency-w01-r05**: Indicates processing sequences but prioritizes `form_core` → `activate_joint` → `shape_joint`.

## Execution Checklist
1. **Confirm Starting Stock**: Ensure no prior operations are present via `inspect`.
2. **Execute shape_joint**: Run the joint-shaping station to produce `output:shape_joint`.
3. **Verify Output**: Use `inspect` to confirm `output:shape_joint` is available in `available_outputs`.

## Cautions
- **Hidden Prerequisites**: Assumes no hidden dependencies despite starting_stock indication. Verify with `inspect` if failures occur.
- **Resource Constraints**: Monitor work units (24 available) to avoid exceeding limits.
- **Submission**: Use `finish_work_order` once `output:shape_joint` is confirmed available.

Current observations and environment feedback always override this skill.