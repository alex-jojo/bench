---
name: dependency-r11-r07
description: |
  Generate store totals with direct group expansion as foundational step
---

### Provisional Skill: Store Totals Generation with Direct Group Expansion

## Purpose
Produce `store_totals` for the deliverable "Deliver one signed total per period, store and reporting line" by first expanding the store group using a reusable direct expansion skill.

## When to Use
When the target deliverable requires expanding the store group and generating totals through sequential processing. This skill reuses the `direct-group-expansion` skill to handle store expansion before proceeding with mapping and aggregation.

## Inputs / Expected Context
- A worksheet containing the supplier's batch and available outputs.
- A deliverable requiring store expansion and totals generation.
- No prerequisites like dictionary attachment or line mapping, unless explicitly required by the deliverable.

## Workflow
1. [reuse skill: direct-group-expansion | when: expand store | provides: store_expanded]
2. **Index Accounts**: Apply `index_accounts` to generate `account_index` for mapping.
3. **Map Lines**: Use `map_lines` to create `mapped_rows` linking postings to reporting lines.
4. **Aggregate**: Execute `aggregate` to produce the required `store_totals` output.
5. **Publish**: Finalize the task by publishing `store_totals` once all prerequisites are met.

## Verification
- Confirm the worksheet contains `store_expanded` from the direct-group-expansion step.
- Validate that `account_index`, `mapped_rows`, and `store_totals` are present before publishing.

## Constraints / Guardrails
- **Single Group Expansion**: Only expands the store group; does not handle multiple group expansions.
- **No Redundant Steps**: Avoids unnecessary operations like period or account expansion beyond the required store expansion.
- **Sequential Dependency**: Requires strict order of operations to ensure prerequisite outputs are available.

## Output
The final `store_totals` output satisfying the deliverable, ready for publication.
