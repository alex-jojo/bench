# Attach Dictionary for Batch Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Dictionary Attachment for batch processing workflows where the deliverable is `dictionary_attached`.

## Possible Strategies
Use the `load_dictionary` tool to attach the account dictionary directly, as it is the only tool that produces the required `dictionary_attached` output. Publication succeeds once this output is present.

## Retrieved Lessons
- **dependency-r10-r09** confirms that `load_dictionary` must be applied explicitly when the dictionary is not already in starting stock.
- **index-accounts-for-account-index** shows that `dictionary_attached` is a prerequisite for indexing operations, but not required for standalone dictionary attachment tasks.

## Execution Checklist
1. Confirm `dictionary_attached` is not already present in `available_outputs` (use `inspect` if needed).
2. Apply the `load_dictionary` tool to the worksheet to produce `dictionary_attached`.
3. Verify `dictionary_attached` appears in `available_outputs`.
4. Execute `publish` to submit the worksheet with the attached dictionary.

## Cautions
- Avoid redundant calls to `load_dictionary` if the dictionary is already attached.
- Ensure no prerequisites (like `source_rows` or `account_index`) are mistakenly assumed unless explicitly required by the toolchain.
- Publication requires only `dictionary_attached`; unrelated operations like `expand_account` or `map_lines` are unnecessary here.

Current observations and environment feedback always override this skill.