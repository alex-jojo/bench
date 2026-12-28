# Reporting-Line Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts using the worksheet's tools and dictionary mappings to produce the required "mapped_rows" output.

## Possible Strategies
1. **Load the account dictionary** to establish mappings between source accounts and supplier records.
2. **Expand the account group** to ensure the worksheet has the necessary structure for line assignments.
3. **Apply the map_lines tool** to assign reporting lines to each source account.
4. **Publish** the worksheet once "mapped_rows" is generated and all prerequisites are met.

## Retrieved Lessons
- **Dictionary loading** (`load_dictionary`) is required before mapping operations (dependency-r09-r10).
- **Account expansion** (`expand_account`) is mandatory for valid mapping (dependency-r09-r18).
- **Mapping tool** (`map_lines`) directly produces "mapped_rows" when prerequisites are satisfied (dependency-r09-r10).

## Execution Checklist
1. **Check available outputs**: Ensure "dictionary_attached" is present (from `load_dictionary`).
2. **Expand account group**: Use `expand_account` to generate "account_expanded" (required for mapping).
3. **Load dictionary**: Apply `load_dictionary` to attach the account dictionary.
4. **Map lines**: Use `map_lines` to assign reporting lines to source accounts.
5. **Publish**: Submit the worksheet via `publish` once "mapped_rows" is generated.

## Cautions
- **Prerequisite checks**: Ensure "account_expanded" and "dictionary_attached" are available before mapping.
- **Single-use processing**: Avoid reusing operations already performed by the supplier or during this order.
- **Resource management**: Use remaining work units efficiently (4 available).
- **Publication validity**: Only publish when "mapped_rows" is present and all required outputs are met.