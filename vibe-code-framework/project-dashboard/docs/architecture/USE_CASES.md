# Use Case Diagram & Specifications — `project-dashboard`

<!-- SDD-VIBE-3D-DIAGRAM -->
![In-IDE Project-Manager-Dashboard Architecture](../../../docs/diagrams/flow-mission-control-dashboard.svg)

![Project Dashboard Use Case Boundary](../../../docs/diagrams/dash-use-cases.svg)

## Primary Use Cases

| ID | Use Case | Primary Actor | Outcome |
| :--- | :--- | :--- | :--- |
| `UC-01` | Track Project & Post Update | Developer | Project repo, branch, spec status, and update log persisted in DB |
| `UC-02` | Manage Kanban Board & Tasks | Developer | Tasks created and moved across `backlog`, `in_progress`, `review`, `done` |
| `UC-03` | Log & Monitor Dual-Budget Tokens | Developer / AI Agent | Token event priced and attributed to `lean`, `standard`, or `full` tier |
| `UC-04` | Schedule Dev Syncs & Reviews | Developer | Upcoming/past meetings and action items tracked with session token cost |
| `UC-05` | Inspect Team & Agent Attribution | Tech Lead | Per-member and per-agent workload and token efficiency visible |
| `UC-06` | Analyze Velocity & Token Telemetry | Tech Lead / Developer | Daily burn chart, command breakdown, and productivity metrics rendered |
| `UC-07` | Configure DB Provider & Budgets | Developer | SQLite/PostgreSQL adapter verified; model pricing and budget caps updated |