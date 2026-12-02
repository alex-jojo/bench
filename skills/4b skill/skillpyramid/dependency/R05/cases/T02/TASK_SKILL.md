# Load Dictionary and Publish

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet and submit it for delivery when the required output is achieved.

## Possible Strategies
1. Use `load_dictionary` to attach the account dictionary.
2. Verify `dictionary_attached` is present in `available_outputs`.
3. Submit the worksheet for publication using `publish`.

## Retrieved Lessons
- `load_dictionary` is the only tool that generates `dictionary_attached` (required output).
- `publish` is valid once `dictionary_attached` is present.
- No group expansion is required for this task, as the deliverable is directly tied to dictionary attachment.

## Execution Checklist
1. **Check initial state**: Confirm `dictionary_attached` is missing (as per `initially_missing_outputs`).
2. **Apply `load_dictionary`**: Attach the account dictionary to the workbook.
3. **Verify output**: Ensure `dictionary_attached` is now present in `available_outputs`.
4. **Publish**: Submit the worksheet for delivery using `publish`.

## Cautions
- Do not reapply `load_dictionary` after it has been used, as it is single-use.
- Ensure the dictionary is correctly attached before publication.
- If `dictionary_attached` is already present, skip `load_dictionary` and proceed to publish.
- Always verify `available_outputs` before publishing to confirm the required output is met.