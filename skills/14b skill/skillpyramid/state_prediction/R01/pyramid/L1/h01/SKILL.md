---
name: state-prediction-r01-h01
description: |
  Provisional Skill for Button Actions with Reused Track Toggle Logic
---

### Provisional Skill for Button Actions with Reused Track Toggle Logic

**Supported Rules:**
- **K1 (AB):** When the inspection pair **A-B** are **directly connected** (track AB exists), pressing K1 **removes** the AB track.  
  - *Evidence:* Step 3 of trajectory H01: AB is removed after being present (direct), leading to the goal state.

- **K3 (BE):** When the inspection pair **B-E** are **directly connected** (track BE exists), pressing K3 **removes** the BE track.  
  - *Evidence:* Step 1 of H01: BE is removed after being present (direct).

- **K2 (CD):** When the inspection pair **C-D** are **indirectly connected** (no direct CD track, but connected via B), pressing K2 **adds** a track (e.g., AD) that may indirectly support connectivity.  
  - *Evidence:* Step 2 of H01: CD is indirect, and AD is added. However, this action is **not consistent** with the inspection pair (CD), suggesting potential ambiguity or a rule not fully captured by this data.

**Unresolved Cases:**
- **K3 (BE) on Indirect Relationships:** When B-E are indirectly connected (e.g., via D-E), pressing K3 **removes** a track (e.g., DE) that is part of the existing path. This contrasts with K2's behavior in similar indirect scenarios (adding a new track), indicating **inconsistent rules** or missing context.  
  - *Evidence:* Step 4 of H01: BE is indirect, and DE is removed, breaking the B-E connection.

**Applicability:**
- Direct relationships (track present) for K1 and K3 are reliably removed.  
- Indirect relationships for K2 and K3 show **inconsistent edits** (add/remove), requiring further data to resolve.

**Untested Possibilities:**
- Whether K2 adds a track to **directly connect** C-D when indirect (e.g., adding CD).  
- Whether K3 removes a **different track** (e.g., BD) in indirect scenarios, depending on the current map state.  

**Conclusion:**  
Pressing a button removes its inspection pair’s track if they are directly connected. For indirect relationships, the action varies (add/remove), and the target track is not always the inspection pair’s. Further trajectories are needed to clarify these rules.  

**Trajectory Evidence:**  
- H01: K1 removes AB (direct), K3 removes BE (direct), K2 adds AD (indirect), K3 removes DE (indirect).

## Workflow
1. Identify the inspection pair (AB, CD, or BE) based on the button pressed.
2. Determine the pre-press relationship state of the inspection pair:
   - Direct: Track exists between the pair
   - Indirect: No direct track, but connected via other stations
   - Disconnected: No route exists between the pair
3. Apply the following edits using [reuse skill: track-toggle-based-on-relationship | when: button press | provides: toggle track based on relationship state]:
   - If **direct**: Remove the direct track between the pair
   - If **disconnected**: Add the direct track between the pair
   - If **indirect**: [reuse skill: indirect-path-modification | when: indirect relationship | provides: modify indirect path]

## Verification
- For direct relationships: Confirm the track between the pair is removed.
- For disconnected relationships: Confirm the track between the pair is added.
- For indirect relationships: Delegate to the indirect-path-modification skill for validation.

## Constraints / Guardrails
- This skill only handles direct and disconnected relationship states.
- Indirect relationship handling is delegated to a separate skill.
- Track addition/removal applies only to the inspection pair's direct connection, not auxiliary tracks.

## Output
A modified map state with the track between the inspection pair either added (disconnected) or removed (direct), preserving all other tracks unchanged.
