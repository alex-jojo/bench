

## Rule: Task-Specific Component Installation
Always verify the work_order's required_output first. Install only components directly needed for the required_output, in dependency order. Verify all prerequisites are available before installing the final component. Avoid installing non-essential components not listed in the required_output or its dependencies.

## Prerequisite Installation Order
Always install foundational components (e.g., 'runtime') before task-specific components. This ensures dependency chains are satisfied and avoids irreversible failures.

## Output Verification
Only submit when the required_output is explicitly listed in available_outputs. Avoid premature submission to prevent invalid work orders.
