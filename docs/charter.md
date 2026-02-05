# Project Charter: Northern Utah Wind & Lake Conditions Intelligence

## Business Question
How well can we predict high-wind days in the Ogden area using Great Salt Lake elevation trends and local weather patterns, and what thresholds should trigger a dust-risk readiness alert?

## Stakeholder
Northern Utah municipal planners and public-health operations teams (e.g., Weber/Morgan health emergency planning partners) who need preemptive signals for potentially hazardous blowing-dust conditions.

## Success Metrics
- **Technical metric:** Random Forest regression achieves a non-trivial explanatory value (`R² > 0`) and MAE that is meaningfully lower than baseline variability.
- **Business metric:** Produce a daily risk-ready dataset in PostgreSQL with reproducible scripts so operations teams can automate downstream alerting.
- **Delivery metric:** One-command pipeline that ingests, cleans, models, and loads data end to end.

## Team Roles
- **Data Engineer:** Build ingestion and cleaning scripts, maintain reproducibility.
- **Modeling Lead:** Train baseline model, tune and document metrics.
- **Analytics Engineer:** Build PostgreSQL schema/tables and SQL validation checks.
- **Project/Git Manager:** Coordinate issue tracking, testing evidence, and documentation quality.

## Scope Constraints
- Must use at least two open datasets with no API key requirement.
- Must keep repository lightweight by storing only scripts and placeholders, not large raw files.
