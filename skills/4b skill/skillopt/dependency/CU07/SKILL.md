

## Rule: First Action
The first action must be install_runtime.

### Rule: Required Output Finality
If required_output is 'preview_ready', then install_preview must be the final action. Installing any other component voids the image.

### Rule: General Required Output Finality
The required_output must be installed as the final step before submission.

## Rule: Installation Sequence
If the required_output is not in available_outputs, then install_runtime must be the first action. Install components in sequence until required_output is ready. Each installation action consumes one work unit.

## Rule: Component Installation Prerequisites

**Condition**: Before installing a component, all prerequisites must be present in available_outputs.
**Effect**: If any prerequisite is missing, the installation is invalid and voids the image. Installation is only allowed when all required prerequisites are already installed.
