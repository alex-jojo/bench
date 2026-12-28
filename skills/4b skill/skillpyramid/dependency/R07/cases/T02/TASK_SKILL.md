# Attach Account Dictionary

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet to meet the target deliverable of `dictionary_attached`.

## Possible Strategies
1. **Check for existing dictionary attachment** using `inspect` to verify if `dictionary_attached` is already present.
2. **Load the dictionary** via `load_dictionary` if the dictionary is not yet attached.
3. **Verify the attachment** by re-inspecting the worksheet after `load_dictionary` is applied.
4. **Publish** the worksheet once the dictionary is confirmed attached.

## Retrieved Lessons
- `load_dictionary` is required to attach the dictionary when it is not already present (dependency-r07-r04).
- `inspect` confirms the presence of `dictionary_attached` before publishing (dependency-r07-r04).
- No group expansions are needed for this task, as the deliverable is directly tied to dictionary attachment (group-expansion-preprocessing).

## Execution Checklist
1. **Inspect** the worksheet to check if `dictionary_attached` is already present.
   - If yes: Proceed to publish.
   - If no: Apply `load_dictionary` to attach the dictionary.
2. **Inspect** again to confirm `dictionary_attached` is now present.
3. **Publish** the worksheet when `dictionary_attached` is verified.

## Cautions
- Do not reapply `load_dictionary` if the dictionary is already attached, as this would void the only candidate and end the order.
- Ensure no missing prerequisites (e.g., `dictionary_attached` must be present) before attempting to publish.
- This task does not require expanding groups like `expand_account` or `expand_period`, as the deliverable is directly tied to dictionary attachment.

Current observations and environment feedback always override this skill.