

## Core Installation Sequence
Always install components in this order: Runtime → Glyph → Font → (Raster if required) → target component. This sequence ensures foundational dependencies are met before specialized installations.

## Dependency Management
Install prerequisites before dependent components (e.g., Glyph before Font, Font before Text). Avoid installing components with unmet dependencies to prevent image voiding.

## Prerequisite Validation
Always use the `inspect` tool first to verify available_outputs and episode_completed_operations. Confirm all prerequisites for installation are met before executing any install command.

## Submission Protocol
Immediately submit using `submit_installation` when the required_output is present in available_outputs. Do not perform additional installations after submission is possible.
