# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Immediate Publication Protocol
After completing required steps, use `inspect` to confirm the worksheet meets the deliverable. If so, execute `publish` immediately to avoid unnecessary operations.

## Validation Checkpoints
- After each expansion, inspect `available_outputs` for intermediate results
- Confirm `account_expanded`, `dictionary_attached`, and `source_rows` exist before `map_lines`
- Ensure `mapped_rows` is present in `available_outputs` before `publish`
- Only execute `publish` when deliverable outputs (`store_totals`) are complete


## Failure Prevention Checklist
- [ ] Confirm `dictionary_attached` exists before `map_lines`
- [ ] Validate `source_rows` via `expand_store` before mapping
- [ ] Use `inspect` after every expansion/loading step
- [ ] Map target outputs to production tools (e.g., `store_expanded` → `expand_store`)
- [ ] Execute in order: `load_dictionary` → `expand_period` → `expand_account` → `expand_store` → `index_accounts` → `map_lines` → `aggregate`
- [ ] Confirm `mapped_rows` exists before `publish`
- [ ] Skip expansions unless they directly contribute to deliverables


## Workflow Prioritization
Focus on operations contributing to `store_totals`:
- Expand groups → Index accounts → Map lines → Aggregate
- Avoid unrelated operations unless explicitly required
- Reuse existing outputs (e.g., `account_expanded`, `period_expanded`) to minimize calls

## Processing Guidelines
- Verify required outputs first (e.g., `source_rows` via `expand_store`)
- Avoid unnecessary processing (e.g., skip `expand_account` if deliverables don't require it)
- Understand output replacement rules (e.g., `map_lines` replaces `source_rows`)
- Use exactly 4 calls (3 processing steps + 1 publish) and maintain 3 work units


## Prerequisite Validation
Always verify prerequisites via `inspect` or `available_outputs` before execution. For example:
- Confirm `source_rows` exist (via `expand_store`) before `map_lines`
- Ensure `account_index` (from `index_accounts`) is present before `load_dictionary`
- Validate exposed groups (`store_expanded`, `account_expanded`) before expanding or mapping

## Processing Sequence Rules
Follow this critical chain:
1. **Group Expansion**: Use `expand_period` → `expand_account` → `expand_store` first if needed
2. **Dictionary Attachment**: Run `load_dictionary` (requires `account_index`)
3. **Index Accounts**: Execute `index_accounts` (requires `account_expanded`)
4. **Map Lines**: Use `map_lines` (requires `source_rows`, `dictionary_attached`, `account_expanded`)
5. **Aggregate**: Apply `aggregate` (requires `mapped_rows`)
Use `inspect` iteratively to confirm progress

- [dependency-mapping](references/dependency-mapping.md)

- [output-verification](references/output-verification.md)

- [processing-order](references/processing-order.md)

- [processing-sequence](references/processing-sequence.md)

- [workflow-patterns](references/workflow-patterns.md)


## File references/dependency-mapping.md

---
name: dependency-mapping
description: Target output to tool mapping examples
---

# Dependency Mapping Examples

## Output-Tool Relationships
- `store_expanded` ← `expand_store`
- `mapped_rows` ← `map_lines`
- `dictionary_attached` ← `load_dictionary`
- `account_index` ← `index_accounts`

## Workflow Alignment
Always align target deliverables with their production tools before execution.

## File references/output-verification.md

---
name: output-verification
description: Steps to verify required outputs before publication
---

# Output Verification Protocol

## Mandatory Pre-Publication Checks
1. Call `inspect` to read `available_outputs`
2. Cross-reference with task requirements:
   - If 'dictionary_attached' is required, confirm it appears in outputs
   - If 'mapped_rows' is needed, verify `map_lines` was executed
3. Only call `publish` when all required outputs are present

## Example Workflow
```plaintext
inspect → check for 'dictionary_attached' → load_dictionary (if missing) → publish
```

## Common Failure Patterns
- Publishing without 'dictionary_attached' when required
- Using 'expand_*' operations for unrelated deliverables
- Assuming outputs are available without verification

## File references/processing-order.md

---
name: processing-order
description: Dependency trees for operation sequencing
---

# Processing Order Dependency Trees

## Required Sequence
`load_dictionary` → `expand_period` → `expand_account` → `expand_store` → `index_accounts` → `map_lines` → `aggregate`

## Common Failure Patterns
- Aggregation before mapping
- Expanding irrelevant groups (e.g., `expand_account` when `store_expanded` is needed)
- Skipping prerequisite verification

## File references/processing-sequence.md

---
name: processing-sequence
description: Detailed workflow for generating source_rows and store_totals
---

# Processing Sequence Patterns

## Critical Dependency Chain

1. **Group Expansion**
   - Required for: `index_accounts`, `map_lines`
   - Use: `expand_period`, `expand_account`, `expand_store`

2. **Dictionary Attachment**
   - Required for: `index_accounts`
   - Use: `load_dictionary`

3. **Line Mapping**
   - Required for: `source_rows`
   - Use: `map_lines` (requires `dictionary_attached` and `source_rows`)

4. **Aggregation**
   - Required for: `store_totals`
   - Use: `aggregate` (requires `mapped_rows`)

## Validation Checklist
- [ ] Before `index_accounts`: Confirm `account_expanded` and `dictionary_attached`
- [ ] Before `map_lines`: Confirm `store_expanded` and `account_expanded`
- [ ] Before `aggregate`: Confirm `mapped_rows` exists
- [ ] Use `inspect` after each step to verify `available_outputs`

## File references/workflow-patterns.md

---
name: workflow-patterns
description: Step-by-step examples of mapping-aggregation pipeline
---

# Mapping-Aggregation Workflow Patterns

## Core Pipeline
1. **Expand** groups in order: `expand_period` → `expand_account` → `expand_store`
2. **Map** source rows to reporting lines using `map_lines` (requires `dictionary_attached` and `source_rows`)
3. **Aggregate** results into `store_totals`

## Optimization Tips
- Reuse existing outputs (e.g., `account_expanded`) to avoid redundant expansions
- Validate prerequisites with `inspect` before each step
- Prioritize operations directly contributing to the final deliverable

