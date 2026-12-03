# Track Toggle Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify station pairs as **direct** (track exists) or **disconnected** (track absent) before a button press, based on the toggle operation's effect.

## Possible Strategies
1. Verify presence of direct track between inspection pair
2. Check for indirect connectivity via alternative routes
3. Classify relationship based on connectivity status

## Retrieved Lessons
- **track-toggle-classification**: Analyzes connectivity states by checking direct track presence, then evaluates indirect routes. Assumes deterministic toggle behavior for K2 (CD) and other inspection pairs.

## Execution Checklist
- **Current Tracks**: AB, AD, AE, BC, BD, BE, CE, DE
- **Button Press**: K2 (CD)
- **Direct Track Check**: CD is absent from current tracks
- **Indirect Route Check**: C connected to B (BC), B connected to D (BD) → indirect route exists
- **Classification**: Indirect (no direct track but connected via B)

## Cautions
- Assumes stable track configuration during analysis; button press alters state after inspection
- Direct track presence is prioritized over indirect routes for classification
- Valid only for pairs in `inspection_pairs`

Current observations and environment feedback always override this skill.