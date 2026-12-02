# Dictionary Attachment and Submission Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the required account dictionary to the base worksheet and submit the worksheet for batch processing.

## Possible Strategies
1. Use the `load_dictionary` tool to attach the account dictionary to the workbook.
2. Verify that the `dictionary_attached` output is generated.
3. Submit the worksheet for publication once the dictionary is attached.

## Retrieved Lessons
- **publication-workflow-preparation**: Dictionary attachment is a critical step before publication, ensuring the worksheet meets deliverable criteria.
- **dependency-r01-r03**: Directly attaching the dictionary via `load_dictionary` satisfies the handoff requirement without unnecessary expansions.
- **dependency-r01-r12**: Ensure the dictionary is correctly attached to avoid irreversible failure (candidate void).

## Execution Checklist
1. **Check available resources**: Confirm there are sufficient work units (at least 1) to apply `load_dictionary`.
2. **Apply `load_dictionary`**: Attach the account dictionary to the workbook. This produces the required `dictionary_attached` output.
3. **Verify output**: Use `inspect` to confirm `dictionary_attached` is present in available_outputs.
4. **Publish**: Submit the worksheet for submission via `publish` once the dictionary is attached.

## Cautions
- **Avoid redundant operations**: Do not expand account, period, or store groups unless required by other deliverables.
- **Work unit management**: Use only necessary operations to avoid exhausting work units.
- **Failure handling**: If `load_dictionary` fails, the task ends immediately. Ensure the dictionary is correctly attached before proceeding.

Current observations and environment feedback always override this skill.