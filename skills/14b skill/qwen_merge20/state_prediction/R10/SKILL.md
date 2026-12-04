

# Unified Skill for Button Press Effects on Track Map (Instance R10)

---

## **Application Procedure**

1. **Identify the Button Pressed** (K1, K2, or K3) and its assigned inspection pair:
   - K1 → AB
   - K2 → CD
   - K3 → BE

2. **Determine the Current Relationship** between the pair’s stations:
   - **Direct**: A direct track exists between the pair.
   - **Indirect**: Stations are connected via other tracks.
   - **Disconnected**: No route exists between the pair.

3. **Apply the Toggle Rule**:
   - **If the pair is disconnected**: Pressing the button **adds the track** between the pair.
   - **If the pair is direct**: Pressing the button **removes the track** between the pair.
   - **If the pair is indirect**: The effect is **uncertain** (see Unresolved Cases).

4. **Update the Map**:
   - Only the track corresponding to the inspection pair is modified.
   - **All other tracks remain unchanged**.

---

## **Conditional Rules**

| Button | Inspection Pair | Effect When Pair Is... | Evidence |
|--------|------------------|------------------------|----------|
| **K1** | AB | - Disconnected → Add AB<br>- Direct → Remove AB<br>- Indirect → **Uncertain** | Steps 2, 4 (H01), 3 (H02), 4 (H08), 6 (H09) |
| **K2** | CD | - Direct → Remove CD<br>- Disconnected → Add CD<br>- Indirect → **Uncertain** | Steps 1, 5 (H01), 1 (H08), 3 (H13), 4 (H19) |
| **K3** | BE | - Disconnected → Add BE<br>- Direct → Remove BE<br>- Indirect → **Uncertain** | Steps 3 (H02), 5 (H04), 2 (H07), 5 (H17) |

---

## **Unresolved Cases**

1. **Unrelated Track Modifications**:
   - **K1**: In Step 1 (H01) and Step 5 (H07), pressing K1 removed **BD** or **AE** instead of toggling AB.
   - **K2**: In Step 3 (H03) and Step 5 (H08), pressing K2 added **BC** or **DE** instead of toggling CD.
   - **K3**: In Step 1 (H01) and Step 6 (H04), pressing K3 removed **AD** or added **AC** instead of toggling BE.

   > **Conclusion**: These cases **contradict the inspection pair logic** and may indicate:
   - **Data errors** in the trajectory.
   - **Unobserved rules** (e.g., adding tracks connected to one station in the pair).
   - **Edge cases** requiring further testing.

2. **Indirect Pair Behavior**:
   - **K2 (CD)**: In Step 3 (H13) and Step 5 (H19), pressing K2 added **BC** or removed **DE** when CD was indirect.
   - **K3 (BE)**: In Step 2 (H17) and Step 6 (H19), pressing K3 added **AC** or removed **AD** when BE was indirect.

   > **Conclusion**: The effect of pressing a button on an **indirect pair** is **not fully determined**. It may involve:
   - Adding a track connected to one station in the pair (e.g., K2 adds BC when CD is indirect).
   - Removing a track from the indirect path (e.g., K2 removes DE when CD is indirect via C-E-D).

---

## **Classification Before Press**

| Button | Pair | Relationship Before Press | Outcome |
|--------|------|---------------------------|---------|
| **K1** | AB | Disconnected (no route)   | Add AB |
| **K1** | AB | Direct (AB present)       | Remove AB |
| **K1** | AB | Indirect (e.g., A-C-B)    | **Uncertain** |
| **K2** | CD | Direct (CD present)       | Remove CD |
| **K2** | CD | Disconnected (no route)   | Add CD |
| **K2** | CD | Indirect (e.g., C-E-D)    | **Uncertain** |
| **K3** | BE | Disconnected (no route)   | Add BE |
| **K3** | BE | Direct (BE present)       | Remove BE |
| **K3** | BE | Indirect (e.g., B-C-E)    | **Uncertain** |

---

## **Untested Possibilities**

- **K2 (CD)**: May add a track connected to **C** or **D** when the pair is indirect (e.g., BC, DE).
- **K3 (BE)**: May add a track connected to **B** or **E** when the pair is indirect (e.g., BE, AC, AD).
- **K1 (AB)**: May add a track connected to **A** or **B** when the pair is indirect (e.g., BD, AE).

---

## **Final Notes**

- **Assume the toggle rule** (add/remove the assigned pair’s track) for **direct/disconnected** pairs.
- **Treat indirect pairs as unresolved** until further data confirms behavior.
- **Ignore unrelated track modifications** unless explicitly required by the trajectory (e.g., in untested scenarios).