---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Prerequisite Validation
Always inspect available_outputs before invoking tools. Confirm all required outputs (e.g., account_index, mapped_rows, period_expanded) are present before using map_lines, aggregate, or publish. Missing prerequisites immediately void the candidate.

## Key Principles
1. **Prerequisite Verification**: Confirm all required inputs (`base_worksheet`, `dictionary_attached`, `source_rows`) exist before processing
2. **Target-First Processing**: Identify exact deliverables (e.g., `store_totals`, `mapped_rows`) and perform minimal operations to generate them directly
3. **State Validation**: Use `inspect` after each critical step to verify output availability and worksheet state
4. **Single-Use Awareness**: Focus on missing outputs; avoid repeating operations on already processed data

## Workflow Steps
1. Load dictionary first (`load_dictionary`) to establish account mapping
2. Build batch index (`index_accounts`) for source-to-reporting key linkage
3. Expand required groups (`expand_account`, `expand_period`, `expand_store`) when grouping keys are needed
4. Map lines using account index to generate `mapped_rows`
5. Aggregate results to produce store totals
6. Validate output availability before finalizing

## Critical Workflow Checks
- **Dependency Chain**: dictionary → mapping → indexing → aggregation
- **Expand Groups First**: Expand store/period before mapping to reveal required outputs like `source_rows`
- **Validate Before Publishing**: Confirm `account_index`, `mapped_rows`, and `store_totals` exist in available_outputs

> ⚠️ **Critical Warning**: Applying `aggregate` without `mapped_rows` or `account_index` voids progress. Always inspect available_outputs before tool execution.

## Best Practices
- Prioritize required outputs over optional expansions (e.g., `store_expanded` instead of `account_expanded`)
- Use inspection to guide tool selection and reorder independent operations as needed
- Minimize calls by executing only essential steps (e.g., `expand_account` + `publish` instead of multiple expansions)
- Always verify prerequisites before applying tools
- Publish immediately when deliverables like `mapped_rows` or `store_totals` are complete
- Never retry operations - each attempt consumes a call
- Use `inspect` only when verifying prerequisites or debugging
