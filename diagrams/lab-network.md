# # Lab Network

This diagram uses Mermaid and renders on GitHub. Scope and isolation rules from the README apply to every box shown here.

```mermaid
flowchart LR
 H[Host Laptop] --> V[Isolated Virtual Network]
 V --> A[Attacker Lab VM]
 V --> W[Web Target VM]
 V --> D[Windows Lab VM]
 V --> L[Log Collector VM]
 V -. no route .-> X[Home Network]
```
