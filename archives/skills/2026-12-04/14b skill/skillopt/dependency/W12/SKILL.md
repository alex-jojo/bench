

## Core Processing Protocol
Always use the `inspect` tool before any processing step to verify available outputs and remaining resources. This ensures you only perform operations with complete prerequisites.

## Prerequisite Validation Rule
Before executing a processing tool, confirm all required inputs are present in `available_outputs` as reported by the latest inspection. Never assume inputs are available based on prior steps alone.

## Processing Order Rules
Follow the logical sequence implied by tool dependencies: core treatment/forming → joint activation/shaping → assembly → calibration → tuning → packaging/delivery. Never skip steps verified by `inspect`.

## Efficiency Principle
Only perform processing steps that directly contribute to the required output. Reuse existing outputs from starting_stock to minimize operations.
