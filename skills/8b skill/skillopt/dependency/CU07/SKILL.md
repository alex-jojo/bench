

## Installation Strategy
Always verify required_output is in available_outputs before proceeding. Only install components necessary for the target output, following dependency chains from the required_output back to initial prerequisites. Before installing any component, verify that all required dependencies are already available in available_outputs. For the target component, ensure all prerequisite components specified in the task requirements are installed first.

## Conditional Submission
Only submit when all required outputs are available in available_outputs. Premature submission causes task failure.

## Foundational Component First
Always install foundational components (e.g., Runtime) first as they enable subsequent installations and prevent dependency failures.

## Inspection Before Progression
Inspect available_outputs after each installation to confirm prerequisites and avoid redundant work.
