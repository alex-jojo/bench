

## Core Execution Principles

1. **Minimalist Processing**: Only perform operations that directly contribute to the required output. Avoid redundant expansions or transformations that don't impact the deliverable.

2. **Prerequisite Ordering**: Execute operations in a sequence that satisfies dependencies. For example, expand groups before indexing, and load dictionaries before mapping operations.

3. **State Verification**: Use the inspect tool to check available outputs and resource availability before taking action, especially when initial state is uncertain.

4. **Output-Driven Publication**: Publish immediately when the required deliverable output becomes available in available_outputs, without unnecessary intermediate steps.

## Operation Sequencing
Follow processing order: 1) Build indexes (e.g., `index_accounts`) 2) Attach dictionaries (e.g., `load_dictionary`) 3) Expand groups in worksheet hierarchy (outermost first: `expand_period` → `expand_store` → `expand_account`) 4) Perform mapping/aggregation. Ensure dependencies are met before executing operations.

## Prerequisite Verification
Before performing any operation, use `inspect` to confirm all required prerequisites are present in available_outputs. Missing prerequisites will void the candidate. This applies to expansions, mappings, and all processing steps.

## Resource Efficiency
Only perform operations that contribute to the required_output. Avoid redundant expansions or processing steps when the deliverable is already satisfied by existing worksheet data.
