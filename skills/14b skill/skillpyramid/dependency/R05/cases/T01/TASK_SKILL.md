# Account Index Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data indexing to deliver `account_index` output from a base worksheet containing supplier batch data

## Possible Strategies
Follow the account index generation workflow: first ensure `source_rows` exists via `expand_store`, then apply `index_accounts` to produce the required output

## Retrieved Lessons
- dependency-r05-r09: Confirmed that `expand_store` must first generate `source_rows` as a prerequisite for `index_accounts` to create `account_index`
- dependency-r05-r01: Demonstrated that group expansion operations like `expand_account` are not required for this specific deliverable

## Execution Checklist
1. Use `inspect` to confirm `source_rows` is present in available outputs
2. If `source_rows` is missing:
   - Apply `expand_store` to generate it (consumes 1 work unit)
3. Apply `index_accounts` to create `account_index` (consumes 1 work unit)
4. Verify `account_index` appears in available outputs
5. Use `publish` to submit the completed worksheet

## Cautions
- Never apply `index_accounts` without first ensuring `source_rows` exists - this will permanently void the candidate
- The 2 work unit limit exactly matches the required operations (expand_store + index_accounts)
- If `expand_store` fails to generate `source_rows`, the order will end immediately due to missing prerequisites
- Publication should only occur after verifying `account_index` is in available_outputs

Current observations and environment feedback always override this skill.