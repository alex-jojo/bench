# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.



## Dependency Check Protocol
Before installing any component, inspect available_outputs and required_output to verify all prerequisites are met. Use the `inspect` tool to confirm dependencies.

## Installation Sequence
Install components in this order: runtime_ready → glyph_ready → font_ready → layout_ready → pdf_ready → export_ready. Inspect available_outputs after each installation to confirm outputs are produced before proceeding.

## Key Steps
1. Use `inspect` to verify available_outputs and prerequisites before installing any component.
2. Reuse pre-installed components from starting_stock (e.g., runtime_ready) to avoid unnecessary installations.
3. Skip installing components already marked as ready in available_outputs.
4. Track work units and submit only when all requested outputs are explicitly confirmed in available_outputs.
5. Avoid installing components not listed in the required_output.

Link to [Prerequisite Checking Guide](references/prerequisite-checking.md) for detailed steps on validating component dependencies.


## File references/prerequisite-checking.md

## Prerequisite Checking Guide
Use `inspect` to confirm available_outputs and required dependencies before installing locked components. For example:
1. Run `inspect` to check current state
2. Verify all prerequisites are in `available_outputs`
3. Only install components needed for the required_output
4. Avoid redundant installations
This prevents irreversible failures and ensures valid installations.

