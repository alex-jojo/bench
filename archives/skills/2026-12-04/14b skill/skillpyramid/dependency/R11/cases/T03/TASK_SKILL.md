# Reporting Line Assignment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-processing task to generate `mapped_rows` with reporting lines assigned to original postings from a base worksheet

## Possible Strategies
Leverage `map_lines` after ensuring `source_rows` availability through period expansion, with potential prerequisites including account indexing

## Retrieved Lessons
- dependency-r11-r05 confirms `expand_period` unlocks `source_rows` required for mapping
- dependency-r11-r17 establishes `map_lines` must follow `index_accounts` completion
- dependency-r11-r10 validates sequence: index reuse → store expansion → period expansion → mapping

## Execution Checklist
1. Check if `account_index` exists via `index_accounts` (if missing, apply it first)
2. Apply `expand_period` to unlock `source_rows` (critical prerequisite for mapping)
3. Confirm `source_rows` appears in available outputs
4. Apply `map_lines` to assign reporting lines to original postings
5. Validate `mapped_rows` output meets delivery requirements
6. Execute `publish` when deliverable is complete

## Cautions
- Single-use operations void candidates if reused (e.g., `map_lines` requires fresh `source_rows`)
- Must validate `account_index` completion before mapping
- Work units (6 available) constrain processing sequence
- `expand_period` is critical for source data access
- Publication requires exact `mapped_rows` output match

Current observations and environment feedback always override this skill.