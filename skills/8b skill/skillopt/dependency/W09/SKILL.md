

### Sequential Processing
Execute operations in dependency order: completed outputs from earlier steps serve as inputs for subsequent processing. This minimizes resource waste and ensures proper workflow progression.

## Prerequisite Check
Before executing any processing tool, verify that all required inputs are present in available_outputs. If any prerequisite is missing, prioritize completing those steps first.

## Required Workflow Enforcement
Only perform steps that directly contribute to the target output. Avoid:
- Redundant operations
- Steps not in the required_output's acceptance rule
- Processing with missing prerequisites

### Inspection First
Always inspect available_outputs and episode_completed_operations before performing new processing. This ensures all required inputs are present and avoids redundant operations.
