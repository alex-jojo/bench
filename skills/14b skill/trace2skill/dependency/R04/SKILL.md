# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective

1. **Dependency Checks**:
   - Verify all prerequisites for a tool are present in available outputs before execution
   - Use `inspect` before critical steps (map_lines, aggregate) to confirm worksheet state
   - Prioritize operations that directly contribute to the final deliverable (store_totals)

2. **Processing Validation**:
   - Confirm tool's produced output matches deliverable requirements (map_lines → mapped_rows, aggregate → store_totals)
   - Validate prerequisites exist in available_outputs before execution
   - Avoid tools whose outputs are not part of the final deliverable

3. **Critical Workflow Steps**:
   - Verify required outputs (dictionary_attached, period_expanded) via `inspect` before publishing
   - Align actions with deliverables by cross-checking tool 'produces' against required_output
   - Prioritize critical path operations (load_dictionary first for dictionary attachment)

4. **Output Verification**:
   - Track completion of specific target outputs rather than generic worksheet state
   - Confirm required outputs exist in available_outputs before publication
   - Publication attempts without completed deliverables will fail with 'publication_rejected' status

5. **Resource Efficiency**:
   - Check available_outputs to identify already-satisfied deliverables before processing
   - Skip redundant operations that alter required outputs
   - Avoid expanding groups (expand_period, expand_store) unless necessary

6. **Pre-Publication Inspection**:
   - Use `inspect` before publishing to validate worksheet state
   - Confirm required source outputs (source_rows) are present and unmodified
   - Ensure no voided candidates from prior steps


## Tool Reference

| Tool | Produces | Purpose |
|------|----------|---------|
| load_dictionary | dictionary_attached | Attach account dictionary to workbook |
| publish | deliverable | Submit worksheet and end order |
| inspect | available_outputs | Verify worksheet state (costs 0 work units) |


## Reference Materials
- [Workflow Patterns](references/workflow-patterns.md): Critical operation sequences for dependency fulfillment
- [Output Validation Patterns](references/output-validation.md): Detailed steps for verifying required deliverables before publication


## Validation Workflow
1. Confirm `store_totals` is present before calling `publish`
2. Check `available_outputs` after each operation
3. Validate deliverable completeness before final publication to avoid over-processing


## Group Expansion Sequence
Expand nested groups in this order: store → account → period. This sequence unlocks required data contexts for mapping and aggregation operations.


## Output Reuse Strategy
- Always check `starting_stock` for pre-supplied outputs (e.g., `account_index`, `dictionary_attached`)
- Reuse existing outputs without modification to conserve work units and processing steps


## Prerequisite Validation
1. Use `inspect` to verify worksheet state before processing
2. Validate dependencies are satisfied (e.g., create `account_index` before `map_lines`)
3. Check `available_outputs` for pre-expanded groups (`account_expanded`, `period_expanded`, `store_expanded`) to avoid redundant expansions


## File references/output-validation.md

---
name: output-validation
description: Patterns for validating worksheet outputs against deliverable requirements
---

# Output Validation Patterns

## Required Output Check
Before calling `publish`, explicitly verify the target output exists in available_outputs:
```python
assert 'period_expanded' in available_outputs
```

## Operation Prioritization
When deliverables require specific outputs, prioritize operations that generate them:
```python
if 'period_expanded' in target_deliverables:
    perform(expand_period)
```

## Progress Tracking
Monitor completion of required outputs using:
```python
completed = all(output in available_outputs for output in required_deliverables)
```

## File references/workflow-patterns.md

---
name: workflow-patterns
description: Critical operation sequences for dependency fulfillment
---

# Workflow Patterns for Dependency Fulfillment

## Mandatory Preprocessing Sequence
1. **Load Dictionary**: `load_dictionary` must execute before any account-related mapping
2. **Verify Attachment**: Use `inspect` to confirm `dictionary_attached` exists before `map_lines`
3. **Map Then Aggregate**: Follow `map_lines` → `aggregate` for store totals delivery

## Error-Prone Patterns to Avoid
- Skipping `load_dictionary` before mapping operations
- Executing `index_accounts` without confirming dictionary attachment
- Assuming `mapped_rows` exists without verifying prerequisites

## Inspection Checklist
Before executing:
- [ ] Confirm `dictionary_attached` is in available outputs
- [ ] Validate `mapped_rows` exists for aggregation
- [ ] Ensure no voided candidates from prior steps

