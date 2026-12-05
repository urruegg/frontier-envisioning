# Offline Workspace contract

Schema: `frontier-workspace/1.0`. Listing kind `listing` has explicit identity
(`customer`, canonical lowercase `slug`/`engagement_id`, relative `root`),
ISO `observed_on`, real boolean `recursive`, pagination (`state`,
`pages_received`, `pages_expected`, `next_token`), `permission_state`, three
`areas` and ordered `items`. Each item has path, file/folder kind, permission
state, classification (string/null) and source references. No links or aliases.

Complete pages require equal positive integer received/expected and null next
token. Partial, nonrecursive or unavailable permissions mean unknown: null
assessed counts, no missing-area proposals. Known conflicts take precedence.
Dates and raw expected SHA256 are explicitly supplied, never inferred.
Strict UTF-8 JSON rejects duplicate keys and nonfinite values; inputs ≤1 MiB,
listings ≤10,000 items. Exact NFC forward-slash relative paths forbid traversal,
controls, reserved device names, trailing dot/space and portable case aliases.

Record customer/slug and present engagement/folder/workspace owned keys must
agree. Existing nested objects must be objects. Proposals deep-copy unknown
root/nested fields, phase/files/version/dates/provenance, and existing links.
Only a supplied valid HTTPS link replaces `workspace.link`. `workspace.proposal`
deep-merges schema/status/as_of/input_sha256/operations; unrelated host status
and collaboration fields are not rewritten. The whole proposal remains private.

Three operations in golden_source/outcomes/internal_outcome order preserve
present folders or propose empty missing skeletons. Internal outcome is strictly
under outcomes, GoldenSource separate. Parents must exist or be the explicitly
proposed outcomes root. No invented intermediates, file moves, renumbering,
README replacement or source-content copying. Owners null; review required.
Index contains unchanged descendants of outcomes in source order.

`engine_room` is an explicit separate private engine-room-reference with exact
identity, locator, record_reference and unverified status. Never infer existence
from project listings, reinterpret legacy `folders.engine_room`, or include the
private record/reference in review files, stdout or project output.

Six internal review files and one separately private record are published only
to two fresh, nonoverlapping, nonlinked local targets, with inputs rehashed
before exclusive reservation. Intended bytes are staged; report is linked last.
Failure preserves caller/previous outputs. Unknown/error/incomplete stdout
lists no outputs and no assessed counts. No host creation, access certification,
SDK, network, financial acknowledgement or customer-facing export occurs.

The standard and Caldova files are illustrative synthetic data, never silently
loaded authority. Expected input/argument errors exit 2; I/O/partial publication
exit 1; success exits 0. Corrective messages are static, never raw payloads.
