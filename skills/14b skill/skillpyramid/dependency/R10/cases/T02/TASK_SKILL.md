# Dictionary Attachment Validation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Dictionary provisioning for worksheet deliverables requiring `dictionary_attached` output.

## Possible Strategies
Validate worksheet state first using inspection, then apply dictionary attachment when prerequisites are confirmed met. Prioritize `expand_account` if `source_rows` or `account_expanded` are missing.

## Retrieved Lessons
- **inspect-and-validate-prerequisites**: Ensures operational prerequisites are validated before execution
- **dependency-r10-r09**: Confirms `load_dictionary` requires `source_rows` and `account_expanded` validation
- **prerequisite-validation-before-operation-execution**: Mandates prerequisite checks before any processing step

## Execution Checklist
1. **Inspect** worksheet state to confirm available outputs and remaining resources
2. **Validate** presence of `source_rows` and `account_expanded` (if missing, execute `expand_account`)
3. **Execute** `load_dictionary` to attach the account dictionary
4. **Publish** worksheet when `dictionary_attached` is confirmed in available outputs

## Cautions
- Must not proceed with `load_dictionary` if prerequisite validation reveals missing resources
- Avoid redundant expansions if `account_expanded` is already present in starting_stock
- Ensure `expand_account` is only executed when required by missing prerequisites

Current observations and environment feedback always override this skill.