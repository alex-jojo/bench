---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing rules from work-order histories. Prioritize inspection, sequential group expansion, and immediate publication as shown in successful instances. Focus on minimal processing paths and validate completion before publishing.


## Learning objective

### Prerequisite Validation
Always verify required inputs are available before applying processing tools. For example, attach the account dictionary (`load_dictionary`) and expand store groups (`expand_store`) before mapping lines (`map_lines`). Use the `inspect` tool before each action to confirm required inputs (e.g., unprocessed groups) are present.

## Learning objective

### Critical Dependency Order
1. Execute `load_dictionary` before `index_accounts` to ensure dictionary attachment precedes account indexing
2. Use `inspect` after intermediate steps to verify required outputs exist
3. Avoid irreversible operations until all prerequisites are explicitly confirmed

## Learning objective

### Group Expansion Sequence
Expand groups in this order to ensure prerequisite data availability:
1. Account groups (`expand_account`)
2. Period groups (`expand_period`)
3. Store groups (`expand_store`)

Only expand groups if required data (e.g., `source_rows`) is missing and exposed in the worksheet.

## Learning objective

### Output Validation & Monitoring
- After each operation, verify worksheet outputs to confirm progress toward deliverables and avoid redundant steps.
- Execute `publish` only when the required deliverable (e.g., `mapped_rows`) is explicitly listed in available outputs.
- Confirm `mapped_rows` exists and matches requirements before calling `publish`.

### Targeted Processing

### Targeted Processing
- Prioritize operations that produce the exact output specified in the task target (e.g., use `index_accounts` when `account_index` is needed).
- Avoid unrelated operations that do not contribute to the final deliverable.

## Learning objective

### Zero-Cost Actions
Use `inspect` and `publish` (zero-work-unit operations) for validation and finalization. Reserve work units for essential processing steps.

## Learning objective

### Pre-Supplied Output Reuse
Check the starting stock for existing outputs like `account_expanded` or `period_expanded` before reprocessing them. Reusing these saves work units and avoids redundant calls.