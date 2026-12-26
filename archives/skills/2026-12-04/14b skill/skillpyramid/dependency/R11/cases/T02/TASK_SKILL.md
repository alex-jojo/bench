# Attach Account Dictionary for Batch Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Dictionary attachment for worksheet handoff when `dictionary_attached` is the sole required output

## Possible Strategies
Directly apply `load_dictionary` tool since no prerequisites are indicated and it's the only required output

## Retrieved Lessons
- dependency-r11-r09: Confirms direct dictionary attachment is possible when deliverable requires `dictionary_attached`
- dependency-r11-r14: Emphasizes avoiding redundant operations when dictionary is already attached

## Execution Checklist
1. [Inspect] Verify `dictionary_attached` is not already present in available outputs
2. [Apply] Use `load_dictionary` tool to attach the account dictionary to the base worksheet
3. [Verify] Confirm `dictionary_attached` appears in available outputs
4. [Publish] Submit worksheet via `publish` tool when deliverable is satisfied

## Cautions
- Ensure `base_worksheet` is present in starting_stock before attachment
- Verify sufficient work units (minimum 1) remain for dictionary attachment
- Do not apply if `dictionary_attached` is already present to avoid voiding the candidate
- Only required when deliverable explicitly needs `dictionary_attached` output

Current observations and environment feedback always override this skill.