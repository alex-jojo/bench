# Worksheet Data Expansion Flow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process worksheet data to deliver source_rows containing period, store, source account, and signed amount fields

## Possible Strategies
1. Expand period and store groups to unlock source_rows data
2. Verify required output completeness before publication
3. Use minimal calls by avoiding redundant expansions

## Retrieved Lessons
- From dependency-r11-r20: Expanding store and period groups enables source_rows output directly
- From data-materialization-workflow: Verify required outputs through expansion sequence
- From dependency-r11-r02: Direct expansion of required groups avoids unnecessary steps

## Execution Checklist
1. Check available outputs: Confirm source_rows is missing (initially_missing_outputs)
2. Expand store group: Call expand_store to unlock store data
3. Expand period group: Call expand_period to unlock period data
4. Verify output: Check if source_rows is now available in available_outputs
5. Publish worksheet: Submit when source_rows meets deliverable requirements

## Cautions
- Avoid expanding account groups as they are already in starting_stock
- Monitor work unit consumption (only 2 available)
- Do not proceed with mapping operations as they are unnecessary for this deliverable
- Confirm source_rows contains all required fields (period, store, source account, signed amount) before publication

Current observations and environment feedback always override this skill.