# Attach Dictionary and Publish

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet and publish the deliverable once the dictionary is attached.

## Possible Strategies
1. Confirm the dictionary is not already attached by inspecting available outputs.
2. Apply the `load_dictionary` tool to attach the dictionary.
3. Verify the `dictionary_attached` output is available.
4. Publish the worksheet once the dictionary is attached.

## Retrieved Lessons
- **dependency-r06-r09**: Dictionary attachment depends on ensuring source rows via group expansion, but this task only requires the dictionary, not source rows. Thus, group expansion is not needed.
- **dependency-r06-r19**: Account index generation is required before publication, but this task does not require `account_index` as the deliverable. Therefore, this step is omitted.

## Execution Checklist
1. **Inspect** the worksheet to confirm `dictionary_attached` is not already present in `available_outputs`.
2. **Apply `load_dictionary`** to attach the dictionary. This produces the `dictionary_attached` output.
3. **Inspect** again to confirm `dictionary_attached` is now in `available_outputs`.
4. **Publish** the worksheet once the `dictionary_attached` output is confirmed.

## Cautions
- **Assumes the base worksheet contains the necessary data** for dictionary attachment.
- **Requires confirmation of dictionary attachment** before publishing to avoid invalid submissions.
- **No group expansions** are needed since the deliverable only requires `dictionary_attached`, not derived outputs like `source_rows` or `account_index`.

Current observations and environment feedback always override this skill.