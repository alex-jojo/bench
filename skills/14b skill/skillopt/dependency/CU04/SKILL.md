

## Core Installation Sequencing
Always install Runtime first if not present in starting_stock, as it serves as a foundational prerequisite for most components.

Install Glyph early in the sequence as it is a common prerequisite for Screen, Preview, and Print components across multiple task types.

Verify required_output is explicitly listed in available_outputs before executing submit_installation to ensure task completion validity.

## Prerequisite Validation
Always use the inspect tool first to determine and verify that all prerequisites for the required_output are present in available_outputs. Only install components that are direct prerequisites for the target output, ensuring all dependencies are satisfied before proceeding.
