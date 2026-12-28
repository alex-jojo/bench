# Store Close Aggregate Process

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process financial worksheets to deliver store totals per period, store, and reporting line by expanding accounting groups, mapping lines, and aggregating data.

## Possible Strategies
1. Load the account dictionary to establish mappings
2. Expand period and store groups to materialize keys
3. Map reporting lines to source data
4. Aggregate totals by period/store
5. Validate outputs match delivery requirements

## Retrieved Lessons
- **Dictionary Loading → Mapping → Aggregation → Publication**: Load dictionary first, then map lines, then aggregate for totals
- **Account Expansion Required**: account_expanded is mandatory for publication, but can be achieved through dictionary loading and mapping
- **Minimal Calls**: Complete in 4 calls (inspect, expand_period, map_lines, aggregate, publish)

## Execution Checklist
1. **Load Dictionary**: Use `load_dictionary` to attach account mappings (required for mapping lines)
2. **Expand Period**: Use `expand_period` to materialize period key (required for aggregation)
3. **Map Lines**: Use `map_lines` to assign reporting lines to source data (requires dictionary and period expansion)
4. **Aggregate Totals**: Use `aggregate` to produce store_totals (requires mapped rows and account index)
5. **Publish**: Use `publish` when store_totals is available and all prerequisites are met

## Cautions
- Cannot reapply already performed operations (e.g., `aggregate` if already used)
- Must maintain work unit budget (7 units available)
- Period/store expansions must precede aggregation
- Verify `store_totals` contains correct period/store/reporting line groupings
- Account expansion (`account_expanded`) is not required if dictionary and mapping are sufficient

Current observations and environment feedback always override this skill.