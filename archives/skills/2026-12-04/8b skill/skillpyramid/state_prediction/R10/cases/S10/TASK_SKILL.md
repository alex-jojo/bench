# Track Toggle Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify station pairs as direct (track exists), indirect (no direct track but connected through others), or disconnected (no route connects) before a button press, based on the toggle operation's effect.

## Possible Strategies
1. Check if the direct track between the pair exists in the current map.
2. If absent, evaluate if indirect routes (through other stations) exist.
3. Classify based on the presence of direct tracks or indirect connectivity.

## Retrieved Lessons
- Prioritizes direct track checks for classification.
- Uses existing connectivity patterns to determine indirect routes.
- Assumes deterministic toggle behavior for K2 (CD) and other inspection pairs.

## Execution Checklist
- **Current Tracks**: AC, AE, BC, BD, BE, CE, DE
- **Button Press**: K2 (CD)
- **Direct Track Check**: CD is absent from current tracks → **disconnected** (per skill logic)
- **Indirect Route Check**: C connected to B (BC), D connected to B (BD) → **indirect** (per problem instruction)
- **Final Classification**: Indirect (due to indirect route via B)

## Cautions
- Skill logic may conflict with problem instruction on indirect routes.
- Assumes stable track state before toggle; misclassification possible if multiple paths exist.
- Prioritize indirect route evaluation when direct track is absent but connectivity exists.