# Complete skill directory

## File SKILL.md

---
name: r04-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Rule Application
1. **Identify the inspection pair** from `inspection_pairs` based on the action button.
2. **Determine the pre-press relationship** (direct/indirect/disconnected) between the inspection pair's stations.
3. **Apply the rule**:
   - *direct*: Remove the inspection pair's track.
   - *indirect*: Add the inspection pair's track (or specific alternative track for K3).
   - *disconnected*: Add the inspection pair's track (or specific alternative track for K3).
4. **Validate** the edit targets *only* the inspection pair's track, ignoring all others.

### Step-by-Step Edit Protocol
1. **Verify Track Presence**: Check if the inspection pair's track (e.g., CD for K2) exists in the current state.
2. **Evaluate Relationship**: Classify the pair as direct (track exists), indirect (connected via other stations), or disconnected (no path).
3. **Apply Rule**:
   - *Disconnected*: Add the inspection pair's track.
   - *Direct*: Remove the inspection pair's track.
   - *Indirect*: Add the inspection pair's track (or specific alternative for K3).
4. **Strict Targeting**: Only modify the inspection pair's assigned track. Do not alter unrelated tracks.

### Toggle Logic
When pressing a button:
1. Check if the inspection pair's track exists in the current state.
2. If present, remove it; if absent, add it.
3. Leave all other tracks unchanged.

### Critical Warnings
- **Failure Mode**: Modifying tracks outside the inspection pair's assigned track leads to incorrect state transitions.
- **Validation Check**: After any edit, confirm the inspection pair's track is the sole modification and that the relationship classification matches the pre-action state.

### Specific Transition Rules
Each button follows deterministic rules based on the pre-press relationship of its inspection pair:
- **K1 (AB):**
  - *direct*: Remove AB
  - *indirect/disconnected*: Add AB
- **K2 (CD):**
  - *direct*: Remove CD
  - *indirect* (via B): Remove intermediate track (e.g., BD)
  - *disconnected*: Add CD
- **K3 (BE):**
  - *direct*: Remove BE
  - *indirect*: Add AC
  - *disconnected*: Add DE

### Rule Table
| Action | Inspection Pair Relationship | Edit |
|--------|-----------------------------|------|
| K1     | AB direct                   | Remove AB |
| K1     | AB indirect/disconnected    | Add AB |
| K2     | CD direct                   | Remove CD |
| K2     | CD indirect (via B)         | Remove intermediate track (e.g., BD) |
| K2     | CD disconnected             | Add CD |
| K3     | BE direct                   | Remove BE |
| K3     | BE indirect                 | Add AC |
| K3     | BE disconnected             | Add DE |

### Validation Checkpoints
- Verify the inspection pair's stations match the action (e.g., K2 → CD). If not, reject the edit.
- Confirm the relationship classification matches the pre-press state (e.g., disconnected BE requires adding DE).
- Cross-check that identical action-relationship pairs produce identical edits in different states.
- Before removal operations, confirm the target track exists in the current state. Attempting to remove non-existent tracks creates invalid transitions.

### Unresolvable Tracks Outside Inspection Pairs
If the goal requires a track not covered by any inspection pair (e.g., DE), note this as an unresolved effect. No action in the provided rules can add such tracks, so the agent must explicitly state this limitation in its analysis.

**Reference**: [Transition Rules Examples](references/transition-rules.md) for detailed examples of correct/incorrect applications.

- [k3-behavior](references/k3-behavior.md)


## File references/k3-behavior.md

---
name: k3-behavior
description: Detailed rules for K3 action based on B-E relationship
---

## K3 Action Rules

### Direct Connection (BE exists)
- **Action**: Remove BE
- **Example**: Pre-state [AD, AE, BD, BE] → Post-state [AD, AE, BD]

### Indirect Connection (B-E connected via other stations)
- **Action**: Add AC
- **Example**: Pre-state [AD, AE, BD] → Post-state [AC, AD, AE, BD]

### Disconnected (No path between B and E)
- **Action**: Add DE
- **Example**: Pre-state [AC, AE] → Post-state [AC, AE, DE]

## File references/transition-rules.md

---
name: transition-rules-examples
description: Examples of correct and incorrect rule applications
---

## Correct Application Patterns

### Direct Relationship (track exists)
- **Inspection Pair**: K1 (AB)
- **Relationship**: Direct (AB present)
- **Action**: Remove AB
- **Validation**: Ensure no other tracks are modified

### Disconnected Relationship (no track)
- **Inspection Pair**: K3 (BE)
- **Relationship**: Disconnected (BE absent)
- **Action**: Add DE
- **Validation**: Confirm DE is the only track modified

## Common Errors to Avoid

### Error: Editing unrelated tracks
- **Scenario**: K2 (CD) is disconnected
- **Wrong Action**: Add CE instead of CD
- **Fix**: Always target the inspection pair's exact stations

### Error: Misapplying operation type
- **Scenario**: K1 (AB) is direct
- **Wrong Action**: Add CE instead of removing AB
- **Fix**: Use relationship state to determine add/remove

