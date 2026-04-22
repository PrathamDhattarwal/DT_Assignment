# Deterministic Reflection Agent

## Overview
This project implements a deterministic, tree-based reflection system.

The system guides a user through an end-of-day reflection across three axes:
- Locus (Internal vs External)
- Orientation (Contribution vs Entitlement)
- Radius (Self vs Others)

The system does not evaluate the user. It helps them locate how they interpreted their day.

---

## Key Principle
The tree is the product.

- No LLM at runtime
- No free text input
- No probabilistic logic
- Same inputs → same outputs

---

## Structure

/tree/
- reflection-tree.json → tree definition
- tree-diagram.md → visual structure

/agent/
- agent.py → CLI execution engine

/transcripts/
- Sample runs showing different paths

write-up.md → design rationale

---

## How to Run

```bash
pip install colorama
python agent/agent.py