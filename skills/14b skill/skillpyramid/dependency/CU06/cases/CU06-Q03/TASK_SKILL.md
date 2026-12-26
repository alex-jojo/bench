# Print Installation with Dependency Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (`print_ready`) by validating prerequisites through a shared dependency chain validation process.

## Possible Strategies
Validate required prerequisites using the shared dependency chain validation process, then install Print if all dependencies are met.

## Retrieved Lessons
- **dependency-cu06-cu06-r13**: Sequential installation with dependency validation ensures prerequisites are installed before the target component.
- **validate-and-install-dependency-chain**: Shared validation process identifies and installs prerequisites in correct order.
- **dependency-cu06-cu06-r06**: Prerequisite validation prevents errors from missing components.

## Execution Checklist
1. Use `inspect` to confirm current available outputs and verify that `glyph_ready` and `runtime_ready` are already present.
2. Validate prerequisites for `print_ready` using the shared dependency chain validation process (abstracted as a prerequisite check).
3. If no missing prerequisites are identified, execute `install_print` to produce `print_ready`.
4. Confirm `print_ready` is present in `available_outputs` via `inspect`.
5. Submit installation via `submit_installation` when `print_ready` is explicitly ready.

## Cautions
- Installing `print_ready` without validated prerequisites will void the image.
- Limited work units (11 available) may restrict installation sequence; prioritize essential steps.
- Do not assume dependencies are met—always validate through inspection or shared process before installation.

Current observations and environment feedback always override this skill.