# Architecture Decisions

## 001

### Decision
Using PostgreSQL insead SQLite

### Reason
- Better scalability
- Better indexing
- Industry standard
- ..

---

## 002

### Decision

Storing price details of property in separate table

### Reason
- Prices changes everytime.
- Historical data essentials for machine learning.
