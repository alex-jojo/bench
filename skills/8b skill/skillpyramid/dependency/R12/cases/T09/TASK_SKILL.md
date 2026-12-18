# Source Posting Register

## Purpose
Generate source_rows from the base_worksheet by attaching the account dictionary, expanding account, period, and store groups, then publishing the completed worksheet.

## Possible Strategies
1. Load the account dictionary to enable group expansions.
2. Expand the account, period, and store groups to unlock source data.
3. Verify that source_rows is available via inspection.
4. Publish the worksheet once source_rows is confirmed.

## Retrieved Lessons
- **dependency-r12-r08**: Expanding account, store, and period groups after dictionary attachment enables direct publication of source_rows.
- **dependency-r12-r20**: Dictionary attachment is prerequisite for mapping and group expansions.
- **dependency-r12-r10**: Store and period expansions support mapping to source_rows.

## Execution Checklist
1. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary. Check that `dictionary_attached` appears in `available_outputs`.
2. **Expand Groups**: 
   - Call `expand_account` to open the account group.
   - Call `expand_period` to open the period group.
   - Call `expand_store` to open the store group.
3. **Inspect Outputs**: Use `inspect` to confirm `source_rows` is available in `available_outputs`.
4. **Publish**: Apply `publish` to submit the worksheet once `source_rows` is confirmed.

## Cautions
- **Missing Dictionary**: If `dictionary_attached` is not present, all operations fail.
- **Group Order**: Expanding groups in the wrong order may prevent source_rows from being generated.
- **Work Units**: Only 3 work units are available, so ensure efficient use of processing steps.
- **Prerequisites**: Ensure `account_index` is present in `starting_stock` or `available_outputs` before expanding groups.

Current observations and environment feedback always override this skill.