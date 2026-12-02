# Preview and Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components to meet the target of delivering the workstation with both `preview_ready` and `print_ready` outputs, leveraging pre-existing prerequisites from the starting stock.

## Possible Strategies
1. Directly install `preview_ready` and `print_ready` using their respective tools since prerequisites (`text_ready` and `layout_ready`) are already present in the starting stock.
2. Prioritize parallel installation of required components to minimize calls, as both `preview_ready` and `print_ready` are independent once prerequisites are met.

## Retrieved Lessons
- **dependency-cu08-cu08-r11**: Installing required outputs directly is valid if `text_ready` is present. `preview_ready` can be achieved by installing `install_preview` without additional dependencies.
- **dependency-cu08-cu08-r14**: `print_ready` requires `layout_ready` (already in starting stock) and `text_ready` (established via `runtime-glyph-font-text-installation`).
- **runtime-glyph-font-text-installation**: Ensures `text_ready` is available as a foundational component, which is already satisfied in the starting stock.

## Execution Checklist
- **Confirm prerequisites**: Verify `layout_ready` and `text_ready` are in `available_outputs` (already satisfied by starting stock).
- **Install Preview**: Execute `install_preview` to produce `preview_ready`.
- **Install Print**: Execute `install_print` to produce `print_ready`.
- **Submit Installation**: Use `submit_installation` once both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- Assumes `layout_ready` and `text_ready` are already present in the starting stock; installation of these components is unnecessary.
- Installation order of `preview_ready` and `print_ready` is independent but must complete before submission.
- Ensure no missing prerequisites (e.g., `layout_ready`) are introduced during execution.
Current observations and environment feedback always override this skill.