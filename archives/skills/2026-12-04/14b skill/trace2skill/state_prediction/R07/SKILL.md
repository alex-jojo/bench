# Complete skill directory

## File SKILL.md

---
name: r07-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Strict Inspection Pair Enforcement
Each button press must **only** affect the track specified in its inspection pair (e.g., K1=AB, K2=CD, K3=BE). The action must toggle the presence/absence of that exact track, ignoring all others. This applies regardless of the current map state.

**Procedural Steps**:
- **Identify the inspection pair** for the pressed button (e.g., K3 → BE).
- **Check the current state** of the track between the pair's stations.
- **Toggle the track's presence**: add if absent, remove if present.
- **Ignore all other tracks**; only modify the inspection pair's track.

**Binary Toggle Logic**: A button press is a binary operation (present/absent) for the assigned pair. Modifying one track pair does not influence others.

**Verification Requirement**: Before acting, cross-reference the button's assigned pair from inspection_pairs to ensure the correct track is modified. Example failure: Pressing K3 (BE) to add DE violates this rule. Valid actions for K3 are toggling BE only.

### State-Specific Action Rules
1. **Disconnected pairs**: Pressing the button **always adds** the track between the assigned pair (e.g., K3 adds BE when BE is disconnected).
2. **Connected pairs**: Pressing the button **removes a track** involving one of the pair's stations (e.g., K3 removes AB or BD when BE is connected).
3. **Indirect pairs**: The button may affect tracks unrelated to the assigned pair, depending on the pre-action state.

### Verification Steps
- First, classify the assigned pair's relationship (direct/indirect/disconnected) in the pre-action state.
- Apply the corresponding rule above to predict the track change.
- Validate against the recorded before/after states, noting any unresolved effects.

### Goal-State Alignment and Dynamic Logic
- **Goal-Aligned Edits**: Before pressing a button, verify if the inspection pair's track exists in the goal state. If not, prioritize removing it if present.
- **Indirect Goal Addition**: When pressing a button, check if any track connected to the inspection pair's stations exists in the goal state. If so, add it even if it's not the direct inspection pair.
- **Dynamic Removal Logic**: If the inspection pair's track is absent, search for other tracks connected to either station and remove them if they conflict with the goal state.
- **Toggle Direct Connections**: Pressing a button associated with a pair removes the direct track if it exists, adding it if absent. Example: Removing CD when directly connected.

### Proven Strategies for State Transitions
- **Add Goal Tracks Incrementally**: Prioritize adding tracks that appear in the final goal state through sequential button presses, even when the assigned pair is unrelated.
- **Remove Non-Goal Tracks Proactively**: Eliminate tracks not present in the final goal state during later steps to reduce complexity.
- **Leverage Button Flexibility**: Use the same button for both addition and removal depending on the current state and goal alignment. Buttons can toggle between these actions dynamically.
- **Iterative Refinement**: Use multiple button presses to add/remove tracks step-by-step. Intermediate steps may involve unrelated tracks but enable precise final configurations (see [Indirect Effects and Iterative Refinement](references/indirect-effects.md)).

For detailed examples of indirect effects and multi-step strategies, see the reference: [Indirect Effects and Iterative Refinement](references/indirect-effects.md). See [references/transition-strategies.md](references/transition-strategies.md) for detailed examples of how disconnected/direct pairs trigger specific track additions/removals based on goal states.


## File references/indirect-effects.md

---
name: indirect-effects
description: Examples of indirect track modifications and iterative refinement strategies
---

## Indirect Effects Examples

### Case H12: Adding DE via K3 (BE)
- **Action**: Press K3 (BE)
- **Effect**: Added track DE (not directly connected to BE)
- **Insight**: Button presses can affect tracks beyond the assigned pair.

### Case H12: Removing AD/AB via K2 (CD)
- **Action**: Press K2 (CD)
- **Effect**: Removed AD and AB (unrelated to CD)
- **Insight**: Removal is not limited to the assigned pair.

## Iterative Refinement Strategy
- **Approach**: Use multiple button presses to add/remove tracks step-by-step.
- **Example**: Add DE → Add CE → Add AC while removing BD/AD/AB.
- **Key**: Intermediate steps may involve unrelated tracks but enable precise final configurations.

## File references/transition-strategies.md

---
name: transition-strategies
description: Detailed examples of button action strategies based on inspection pair states
---

## Disconnected Pair Strategy (Add Goal Tracks)
**Trigger**: Inspection pair is disconnected (e.g., BE in H09)
**Action**: Add a track that contributes to the goal state
**Example**: Pressing K3 when BE was disconnected added DE (a goal track)

## Direct Pair Strategy (Remove Non-Goal Tracks)
**Trigger**: Inspection pair is directly connected (track exists)
**Action**: Remove a track not needed for the goal
**Example**: Pressing K3 when BE was direct removed AB (non-goal track)

## Button Flexibility for Goal Tracks
Buttons can be used to add any goal track regardless of their assigned inspection pair:
- K3 added DE (goal track) even though its inspection pair is BE
- K2 added BE (goal track) even though its inspection pair is CD
- K1 added AC (goal track) even though its inspection pair is AB

