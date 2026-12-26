

**Unified Rule Table**
- K1[direct] → remove AB
- K1[indirect/disconnected] → add AB
- K2[direct] → remove CD
- K2[indirect/disconnected] → add CD
- K3[direct] → remove BE
- K3[indirect/disconnected] → add BE

**State Transition Constraints**
- Edits must target exact inspection pair tracks (AB for K1, CD for K2, BE for K3)
- Relationship classification requires connectivity analysis (not just direct links)
- Only one track may be edited per action
