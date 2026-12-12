# Capability Baseline contract

## Purpose

`frontier-capability-baseline/1.0` reports engineering evidence for exact
Requirements Package (RP) scope. It does not create, approve, deliver or live-
check capability. It is independent of Envisioning state.

Use `capability_baseline.validate_baseline(data, *, package, package_set=())`
for strict offline validation and `project_board(package, data=None,
*, package_set=())` for the detached B1 board model.

## Exact shape

The top-level field order is:

1. `schema`
2. `baseline_id`
3. `supersedes`
4. `records`

Each record uses this exact order:

`id,rp_id,rp_revision,subsystem_id,subsystem_source,subsystem_source_version,wp_id,wp_source,wp_source_version,environment,phase,status,evidence,source,source_version,as_of`

Subsystem and optional Work Package references retain the authored `source`
and `source_version` beside their canonical lower-token IDs. Scope binding is
the exact qualified tuple; duplicate exact package references are ambiguous
and invalid. A null Work Package requires null source fields.

Each evidence object uses:

`id,type,value,source,observed_at`

All lower-token identity fields use `[a-z][a-z0-9-]*` without leading or
trailing separators. RP and Work Package authored identifiers in C3 use their
own wire spelling; binding compares the baseline's canonical lower-token
spelling to the actual supplied `package_set` case-insensitively. Ambiguous
case-equivalent package identities are invalid. The RP revision, Subsystem and
optional Work Package remain exact scope bindings.

Canonical files are UTF-8/LF JSON, indented by two spaces, with no trailing
whitespace and one final LF. Arrays preserve their authored semantic order.
All text fields must contain a non-whitespace character. They have no separate
4,000-character ceiling: the bounded baseline input budget, not an additional
field limit, governs accepted text.

## Scope and status

Every record must bind to an actual package in `package` plus `package_set`.
An optional `wp_id` must name a Work Package belonging to the named
Subsystem. Unknown RP, revision, Subsystem or Work Package bindings are hard
errors rather than absent status.

The N1 phase slugs are fixed: `triage`, `specification`, `gate-spec`, `planning`,
`test-design`, `implementation`, `review`, `integration`, `sit`, `acceptance`,
`gate-go-live`, `release` and `operate-learn`.

Environment uses the exact canonical vocabulary `DEV`, `SIT`, `TEST` and
`PROD`. Case, whitespace and arbitrary aliases are invalid. Custom profile
environments require a later schema/profile extension and are not inferred.

Statuses are `not-started`, `in-progress`, `blocked`, `completed` and
`not-applicable`. Missing baseline input projects `not-yet-reported`; malformed
input never does. Completed reports require evidence. Completed build phases
need a `check-result`. Completed release needs `release-record` plus
`human-decision`. Completed production reports need
`environment-observation` plus `human-decision`.

Evidence types are `source-file`, `check-result`, `release-record`,
`environment-observation` and `human-decision`. Evidence `value` is one finite
JSON scalar. The evidence, source, version and `as_of` fields are reported
metadata; structural validation does not authenticate an author, host,
environment or live operation.

## Historical, supersession and conflict behaviour

The conflict key is:

`rp_id/rp_revision/subsystem_id/wp_id?/environment/phase`

Two records with one conflict key are `SF2_BASELINE_CONFLICT`. They are never
merged, ordered by timestamp or selected optimistically. `supersedes` records
an explicit report relationship only; validation does not infer a latest
report.

`project_board` shows only records for the selected exact RP revision as
current engineering state. Valid reports bound to a supplied historical
package remain in `historical_reports` and cannot populate current status.

Dates are displayed as reported `as_of` values. Freshness is always **not
assessed**. The contract defines no TTL, expiry, staleness default or refresh
claim.

Evidence `observed_at` values must be no later than the record `as_of`. Comparison
uses exact RFC3339 UTC ordering, including arbitrary fractional precision and
offsets; lossy microsecond truncation cannot make a future observation valid.

## Errors and host boundary

- `SF2_BASELINE_SHAPE`: missing, extra, mistyped or out-of-order contract data.
- `SF2_BASELINE_INVALID`: semantic enum, binding or evidence failure.
- `SF2_BASELINE_CONFLICT`: two records share one immutable conflict key.

The code performs no network access and makes no tenant, tracker, build,
release, deployment or host-capability claims. A valid structure is evidence
metadata, not external acceptance.

`markdown(data)` produces a deterministic C0 field-order projection as a
canonical JSON block under a Markdown heading. `verify_markdown(data, bytes)`
requires exact UTF-8 byte parity and rejects any authored or transformed drift.
