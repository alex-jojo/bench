# Dictionary Handoff Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the required account dictionary to a worksheet for batch processing tasks, ensuring the deliverable "dictionary_attached" is met.

## Possible Strategies
1. Inspect the current worksheet state to confirm the dictionary is already attached.
2. If the dictionary is missing, use the `load_dictionary` tool to attach it.
3. Verify the presence of `dictionary_attached` in the available outputs.
4. Publish the worksheet once the dictionary is successfully attached.

## Retrieved Lessons
- **dependency-r10-r09**: The `load_dictionary` tool directly produces the required `dictionary_attached` output, which is necessary for successful publication. This skill confirms that attaching the dictionary (step 3) enables the final `publish` step (step 4).
- **deliverable-materialization-pattern**: The workflow emphasizes that `load_dictionary` is a critical step for tasks requiring dictionary attachment, and publication is conditional on the presence of the required output.

## Execution Checklist
1. **Inspect** the worksheet to check if `dictionary_attached` is already present.
2. If missing, **load_dictionary** to attach the account dictionary.
3. **Verify** that `dictionary_attached` is now in the available outputs.
4. **Publish** the worksheet when the deliverable is confirmed.

## Cautions
- Ensure no redundant operations are applied, as single-use processing voids the order.
- Avoid using unnecessary tools like `expand_store` or `index_accounts` since they are not required for this task.
- Confirm that the `load_dictionary` tool is applied only once, as reapplying it would be invalid.

Current observations and environment feedback always override this skill.