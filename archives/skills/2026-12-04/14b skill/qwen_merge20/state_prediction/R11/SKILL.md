

# Synthesized Skill for Instance R11: Button Press Effects on Track Map

## Application Procedure
1. **Identify the button pressed (K1, K2, or K3)** and its assigned inspection pair (AB, CD, BE respectively).
2. **Classify the relationship** between the inspection pair before the press:
   - **Direct**: A direct track exists between the pair (e.g., AB is present).
   - **Disconnected**: No path connects the pair (e.g., BE is absent and no indirect route exists).
   - **Indirect**: The pair is connected via other stations (not observed in this instance).
3. **Apply the toggle rule**:
   - If the pair is **direct**, the button **removes** the direct track.
   - If the pair is **indirect** or **disconnected**, the button **adds** the direct track.
4. **Preserve all other tracks** not involved in the inspection pair.

---

## Conditional Rules
- **K1 (AB)**: Toggles the AB track.  
  - *Evidence*: Consistent in steps where AB was removed (e.g., H01, H02, H08) or added (e.g., H10, H14).  
  - *Exception*: Step 4 of H01 shows CD removed when pressing K1 (unexplained).  

- **K2 (CD)**: Toggles the CD track.  
  - *Evidence*: Confirmed in steps where CD was removed (e.g., H02, H14) or added (e.g., H03, H10).  
  - *Exception*: Step 1 of H04 shows CD removed when A-B were disconnected (unrelated to CD).  

- **K3 (BE)**: Toggles the BE track.  
  - *Evidence*: Confirmed in steps where BE was removed (e.g., H08, H10) or added (e.g., H03, H10).  
  - *Exception*: Steps 1 and 6 of H03 show CE or AC modified instead of BE (unrelated to BE).  

---

## Unresolved Cases
- **K3 (BE)** may affect other tracks (e.g., CE, AE, AC) in some states, not strictly toggling BE (e.g., H03, H07, H15).  
- **K2 (CD)** sometimes affects tracks connected to D (e.g., AD, DE) instead of CD (e.g., H13, H18).  
- **K1 (AB)** occasionally affects tracks connected to A or B (e.g., BD, BE) instead of AB (e.g., H15, H17).  
- **Inconsistencies**: Step 1 of H04 (K1 removes CD when A-B are disconnected) and Step 2 of H03 (K3 removes CE) contradict the toggle rule.  

---

## Output Requirements
- **Track Map After Press**: Only the inspection pair’s track (AB, CD, BE) is toggled. All other tracks remain unchanged.  
- **Classification Before Press**: Must explicitly state whether the inspection pair was **direct**, **indirect**, or **disconnected**.  

---

## Notes
- **Same button and relationship always select the same edit** (per problem statement), but exceptions in the data suggest untested edge cases or data inconsistencies.  
- **Unresolved cases** should be treated as potential errors or untested scenarios, not as general rules.  

--- 

**Trajectory Citations**: H01–H20 (all sources).