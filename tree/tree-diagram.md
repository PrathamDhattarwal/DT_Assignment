# Reflection Tree Diagram

flowchart TD

START --> A1

subgraph Axis1 [Axis 1 - Locus]
A1[Q1: Reaction to failure]
A1 --> D1{Internal vs External}
D1 -->|Internal| A1_INT[Q2 Internal Path]
D1 -->|External| A1_EXT[Q2 External Path]
A1_INT --> A1_END
A1_EXT --> A1_END
end

A1_END --> A2

subgraph Axis2 [Axis 2 - Contribution]
A2[Q1: Beyond task]
A2 --> D2{Contribution vs Entitlement}
D2 -->|Contribution| A2_POS
D2 -->|Entitlement| A2_NEG
A2_POS --> A2_END
A2_NEG --> A2_END
end

A2_END --> A3

subgraph Axis3 [Axis 3 - Radius]
A3[Q1: Who was considered]
A3 --> D3{Self vs Others}
D3 -->|Others| A3_POS
D3 -->|Self| A3_NEG
A3_POS --> END
A3_NEG --> END
end