# Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the `print_ready` component on a workstation with prerequisites already satisfied by `runtime_ready` and `glyph_ready`.

## Possible Strategies
Verify that `runtime_ready` and `glyph_ready` are available from starting_stock, then install `print_ready` directly using the dedicated tool. Submit when `print_ready` is confirmed.

## Retrieved Lessons
- **dependency-cu04-cu04-r14**: Print installation may require prerequisite validation, but this case assumes `runtime_ready` and `glyph_ready` are sufficient.
- **dependency-chain-installation-process**: Sequential installation logic is relevant, but no additional dependencies are required here.
- **dependency-cu04-cu04-r13**: Print installation can proceed directly if prerequisites are already met.

## Execution Checklist
1. Confirm `runtime_ready` and `glyph_ready` are present in starting_stock (no action required as per initial observation).
2. Use `install_print` to install the Print component (produces `print_ready`).
3. Use `submit_installation` when `print_ready` is confirmed in available_outputs.

## Cautions
- Installing `print_ready` without `runtime_ready` or `glyph_ready` may void the image.
- Do not install redundant components (e.g., `export_ready` or `pdf_ready`) unless explicitly required for `print_ready`.
- Submit only when `print_ready` is explicitly confirmed.

Current observations and environment feedback always override this skill.