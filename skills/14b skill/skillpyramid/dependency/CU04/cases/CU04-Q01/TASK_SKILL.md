# Export and Preview Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components on a workstation when they are not already present in the starting stock, using the fewest calls and respecting resource constraints.

## Possible Strategies
1. Verify availability of export_ready and preview_ready from starting_stock
2. Install missing components (export and preview) in optimal order
3. Submit when both required outputs are ready

## Retrieved Lessons
- dependency-chain-installation-process: Core atomic capability for managing component installation sequences with prerequisite validation
- dependency-cu04-cu04-r12: Preview installation prerequisite dependency handling
- dependency-cu04-cu04-r14: Print installation prerequisites using shared installation process

## Execution Checklist
1. Use `inspect` to verify available_outputs and remaining resources
2. If export_ready is not present, execute `install_export`
3. If preview_ready is not present, execute `install_preview`
4. Submit via `submit_installation` only when both export_ready and preview_ready are confirmed ready

## Cautions
- Verify no hidden dependencies exist for Export/Preview components
- Ensure installations are only performed when components are not already ready
- Respect work unit limitations during installation sequence

Current observations and environment feedback always override this skill.