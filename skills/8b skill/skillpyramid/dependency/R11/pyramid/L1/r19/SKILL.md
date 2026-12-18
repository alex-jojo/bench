---
name: dependency-r11-r19
description: |
  Generate account index by first expanding account group via direct-group-expansion, then executing index_accounts.
---

# Dependency-r11-r19: Account Index Generation with Group Expansion

## Purpose
Generate an account index by first expanding the account group using the direct-group-expansion skill, then executing the index_accounts tool to create the required output.

## When to Use
When the deliverable requires an account index (`account_index`) and the worksheet lacks the `account_expanded` prerequisite. This skill ensures the necessary group expansion before index generation.

## Inputs / Expected Context
- A worksheet containing the supplier's batch and available outputs.
- A deliverable requiring `account_index` as the final output.
- No existing `account_expanded` output (requires group expansion).

## Workflow
1. **Reuse Direct Group Expansion**: [reuse skill: direct-group-expansion | when: account_expanded missing | provides: account_expanded]  
   Expand the account group to produce `account_expanded` if it is not already available in `starting_stock`.

2. **Execute Index Accounts**: Run the `index_accounts` tool to generate the `account_index` output, which is required for publication.

3. **Verify Output**: Confirm the worksheet contains `account_index` and no missing prerequisites.

4. **Publish**: Submit the worksheet for the deliverable once `account_index` is successfully generated.

## Verification
- Check that `account_expanded` was created via direct-group-expansion if missing.
- Ensure `account_index` exists and is the only required output before publishing.

## Constraints / Guardrails
- **Depends on Direct Expansion**: Requires the `direct-group-expansion` skill to handle account group expansion.
- **Single-Step Indexing**: Assumes no additional mapping or dictionary attachment is needed beyond group expansion.
- **No Parallel Paths**: This workflow is designed for scenarios where `account_expanded` is absent and must be generated explicitly.

## Output
The `account_index` output, generated after expanding the account group and executing the index_accounts tool, ready for publication.
