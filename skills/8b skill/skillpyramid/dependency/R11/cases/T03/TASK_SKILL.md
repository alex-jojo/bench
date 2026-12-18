# Reporting-Line Assignment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings by expanding the account group, loading the dictionary, indexing accounts, and mapping lines to generate mapped_rows for publication.

## Possible Strategies
1. Load the account dictionary to establish mapping framework
2. Expand the account group to unlock source rows
3. Build account index linking supplier records to reporting lines
4. Map original postings to reporting lines using dictionary and index

## Retrieved Lessons
- **Dictionary Attachment**: Must load_dictionary before mapping (from dependency-r11-r17)
- **Group Expansion**: Requires expand_account before indexing (from dependency-r11-r06)
- **Sequential Processing**: Index_accounts depends on dictionary and expanded groups (from dependency-r11-r12)
- **Prerequisite Checks**: Missing steps void processing (from dependency-r11-r05)

## Execution Checklist
1. **Load Dictionary** (`load_dictionary`) - Attach account dictionary if not already present
2. **Expand Account** (`expand_account`) - Open account group to generate account_expanded
3. **Index Accounts** (`index_accounts`) - Create account_index using dictionary and expanded group
4. **Map Lines** (`map_lines`) - Assign reporting lines to source accounts with account_index
5. **Publish** (`publish`) - Submit worksheet once mapped_rows is generated

## Cautions
- **Missing Dictionary**: Void processing if dictionary_attached is missing
- **Unordered Steps**: Skipping group expansion before indexing voids candidate
- **Prerequisite Failures**: Any missing output (dictionary, expanded group, index) ends the order
- **No Aggregation**: Avoid using aggregate as it produces incompatible store_totals

Current observations and environment feedback always override this skill.