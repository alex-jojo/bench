---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience, with mandatory prerequisite validation and inspection-first approach.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from supplied work-order histories while enforcing inspection-first validation and prerequisite checks. Follow the public task/tool interface for the current work order.

## Mandatory Rules
1. **Initial Inspection Requirement**: Always perform 'inspect' first to determine available_outputs, starting_stock, and episode_completed_operations before executing any processing steps.
2. **Prerequisite Validation**: Before executing any processing step, explicitly verify that all required inputs (from starting_stock or prior outputs) are available and satisfy the operation's input requirements as defined in the tool specifications.
3. **Target-Centric Processing**: Execute only processing steps directly required by the target output's absence in starting_stock, avoiding assumptions about dependencies unless explicitly indicated by inspection results.
4. **Delivery Sequence Compliance**: For product delivery, confirm via inspection that outputs from calibrate_bench, tune_unit, and package_unit are available, and complete them in sequence before calling 'deliver'.
5. **Output Reuse**: Leverage available outputs from starting_stock or prior steps to avoid redundant processing unless acceptance rules explicitly require additional prerequisites.