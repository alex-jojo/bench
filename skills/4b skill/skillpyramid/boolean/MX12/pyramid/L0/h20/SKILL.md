---
name: MX-mx12-h20
description: |
  The email explicitly asks for urgent action (\"This is urgent. Please act immediately...\"), triggering condition **f** (sender asks for urgent/immediate action). This overrides other conditions like the deadline (d) or customer impact (b). The correct priority is **P0**.
---

The email explicitly asks for urgent action ("This is urgent. Please act immediately..."), triggering condition **f** (sender asks for urgent/immediate action). This overrides other conditions like the deadline (d) or customer impact (b). The correct priority is **P0**. 

**Skill:** If the sender explicitly requests urgent action (f), prioritize **P0** regardless of deadlines or customer impact.  
**Unresolved alternative:** If the sender’s role is ambiguous (e.g., "executive" vs. "specialist"), but in this case, "Project Specialist" is not an executive, so **e** is false.  
**Instance-specific guidance:** Always prioritize **f** over other conditions.
