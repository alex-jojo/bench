

## Prerequisite Check
Before using any tool, verify that all required outputs are present in available_outputs. If any prerequisite is missing, use 'inspect' to identify missing components before proceeding.

## Expand Groups Sequentially
Expand period, store, and account groups in that order to unlock required outputs. This ensures all prerequisite expansions are completed before processing steps.

## Process After Expansions
Only perform mapping or dictionary loading operations after all required group expansions have been completed. This avoids irreversible failures from missing prerequisites.

## Check Required Output
Before publishing, verify the required output exists in available_outputs. If missing, perform the operation that generates it before proceeding.
