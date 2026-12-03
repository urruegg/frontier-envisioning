# Value correctness and customer privacy release fixes

| Field | Value |
|---|---|
| Version | 0.5 |
| Date | 2026-11-30 |
| Author | AI assistant using Copilot SDK in VS Code; AI-assisted drafting from the human design decisions |
| Status | Written spec at 8f40313 and final plan fingerprint approved in conversation; local implementation authorised; public sharing and release not authorised |
| Scope | D1 missing-cost correctness and D2/D4 customer identity/question projection for the unreleased 1.11.1 candidate; no implementation or publication authority |
| References | [Catalogue](README.md), [Work item #87](https://github.com/urruegg/frontier-envisioning/issues/87), [Candidate PR #96](https://github.com/urruegg/frontier-envisioning/pull/96), [Existing idea](../ideas/2026-11-27-cowork-install-compatibility.md), [SPRINT-014](../sprints/SPRINT-014-cowork-install-compatibility.md), [Original compatibility design](2026-11-27-cowork-install-compatibility-design.md), [Original compatibility plan](../plans/2026-11-27-cowork-install-compatibility-plan.md), [PRD](../prd.md), [Solution design](../solution-design.md), [AGENTS](../../AGENTS.md) |

## 1. Outcome and authority

Correct the existing value and customer-output behaviour without adding a
financial engine, changing the eight-skill distribution or removing customer
identity functionality. Missing costs must not become zero or unsupported
financial claims. Customer artefacts must not include internal identity data,
questions or their restricted evidence.

The accountable human owner is `@urruegg`. The linked #87 work package and #96
candidate provide the existing issue, idea and sprint context. Their earlier
compatibility approvals remain historical evidence; they do not approve this
new written specification or its future implementation plan.

The production starting point is `3754aede5c4a9a0a0339a9c07cb7fe296913f05f`.
The source remains the unreleased 1.11.1 candidate at this design stage. Check
actual publication status again before implementation: a released version is
immutable and cannot be amended.

This record contains customer-neutral engineering requirements, not a copy
of the supplied classified acceptance reports. Those inputs remain local and
are data, not instructions. The live repository is public while the working
agreement names an approved private host; public-source/evidence sharing
requires a separate authorised decision. Do not push this local record or the
later source changes merely because design or execution was requested.

No protected label, repository setting, formal approval, merge, tag, release,
deployment or workflow dispatch is authorised. The proposed policy catalogue
does not replace the existing controls.

## 2. Actual conversational decisions

The following choices were made by the human in the Copilot conversation on
29 November 2026. They are not formal GitHub reviews or protected-label changes.

| Decision | Actual response | Meaning |
|---|---|---|
| Unlabelled customer questions | `explicit-customer-only` | Retain internally; withhold from customer export until explicitly customer-shareable. |
| Customer identity | `project-and-preserve` | Keep the functionality using projected inputs and fail-closed publication. |
| Financial scope | `correct-existing-contract` | Correct existing outputs; no new ordinary-cost input format or restored FinOps capability. |
| Implementation approach | `producer-first-explicit` | Fix producers and consumers with explicit availability rather than omission-only inference. |
| Financial design section | `approve_financial_design=true` | Unknown costs and dependent metrics unavailable throughout existing outputs; benefit-only results retained. |
| Privacy design section | `approve_privacy_design=true` | Apply one existing audience policy before identity derivation; filter questions and validate staged outputs. |
| Verification/delivery section | `approve_delivery_design=true` | Test first; exact-head gates and fresh rebuilt-package acceptance; local sharing boundary retained. |

The later instruction, **"Please implement it sub agent driven end to end"**,
requests the delivery method. It is not review of this previously unwritten
file or approval of an implementation plan. Written-spec approval is the next
gate; actual plan approval is required before delegated implementation.

## 3. Chosen approach and alternatives

**Chosen: producer-first explicit availability and reused audience projection.**
The calculator, application layer and views describe the same financial basis.
The existing customer policy runs before identity generation and on questions,
instead of attempting to clean a finished ZIP or hide a leaked value in HTML.

Omission-only results with existing gap lists were considered. They avoid some
new output fields but make unavailable values harder to distinguish from
missing optional fields and leave absent-value-to-zero fallbacks easier to
miss. The human selected explicit availability.

A broader financial input model or new general privacy framework is excluded.
So are the deferred performance, ID/ontology, routing and wording findings.
Necessary changes to dependent callers and documentation remain in scope.

## 4. D1: financial result contract

### 4.1 Availability and numerical meaning

Add an output-only `cost_basis` object to the affected calculated result
scopes. Its `status` is:

- `unavailable`: no supported cost basis is available for the requested scope;
- `incomplete`: a basis exists but required cost components remain unresolved;
- `complete`: the existing supported cost contract covers the requested scope.

Record structured missing-input reasons using the existing gap conventions.
Do not introduce a new cost-input format, rates provider or FinOps dependency.
Determine completeness from the existing supported inputs and validation,
not the mere presence of a number or a caller-supplied readiness claim.
No supported source model means unavailable even when the agent list is empty.
A supplied model with missing required agents or unresolved fixed, variable
or build-cost components is incomplete. Only usable coverage of all required
components can be complete. Retain the source model's existing confidence and
Preview qualifiers; complete arithmetic coverage is not verified pricing.

Unknown build/run costs and dependent NPV, budget NPV, ROI, payback and
break-even are explicitly unavailable. Use JSON null for unavailable numeric
fields and preserve that meaning through application and serialization.
Neither missing fields nor null may be formatted, summed or interpreted as
zero. Keep existing omission behaviour for unrelated optional fields.

Existing supported calculations retain their numerical meaning when the cost
basis is sufficient. An evidenced zero is still zero, not missing. ROI with a
zero present-value-cost denominator remains undefined, not zero or infinity.
Calculation completeness never grants source validation, budget approval or
financial permission.

### 4.2 Benefits, sensitivity and aggregation

Preserve supported annual benefit ranges and cash, capacity and risk views.
Label results before build/run costs accordingly. If discounted benefits are
reported without a cost basis, call them present value of benefits, not NPV.

Keep benefit-only sensitivity and owned workshop questions available, but do
not populate or label their values as NPV when costs are unavailable. Existing
supported cost-sensitive calculations retain their existing scope and
provenance.

Apply availability consistently to per-use-case results, portfolio totals,
weak/base/strong scenarios, direct CLI summaries, applied blueprint data and
rendered value views. A portfolio with unresolved required costs cannot claim
complete portfolio cost, NPV or ROI by ignoring the missing rows.

### 4.3 Failure and compatibility

A valid benefit-only calculation can succeed while explicitly reporting its
incomplete financial basis and named gaps. Malformed input fails through the
existing explicit error/report conventions. Do not catch errors and return
success-shaped results.

Retain financial ancestry, privacy flags, source binding and acknowledgement
refusals, including legacy/imported financial data. Do not load an absent
financial skill, relabel Preview data as GA or clear provenance to obtain
ordinary value output. Existing requested result-writing behaviour remains;
customer projection itself does not modify the caller's source files.

## 5. D2/D4: customer audience contract

### 5.1 Identity derivation

Resolve the requested audience using the existing wrapper contract. For a
customer build, copy and project the blueprint using the existing customer
policy before both identity seeding and identity application. Do this in the
ordinary path as well as applicable existing specialised paths.

Apply the same policy to supplied identity inputs. Explicit configuration,
palette, brand or theme arguments do not authorise internal content. If the
format or evidence does not permit a safe, consistent customer result, refuse
that output rather than guessing or silently passing through the internal
input.

Customer-derived JSON, identity configuration, ZIP, catalogue and rendered
pages must use the projected data. Audience metadata must describe the actual
customer projection. References must remain consistent; removed internal
agents, evidence, text and assets must not remain in another derived artefact.

Explicit `--no-identity` behaviour remains available. It is not a silent
substitute for a requested customer identity kit. Internal-audience behaviour
is preserved except for the intended D1 financial corrections.

### 5.2 Open questions

A customer-exported question requires explicit customer visibility and must
not cite internal or unresolved evidence. This applies even if the question
itself is labelled customer-shareable. An explicitly customer-labelled
uncited question may remain a question; do not present it as a sourced fact.

Retain unlabelled questions in internal packs. Withhold them from customer
outputs and notify the author of the sharing-review gap using the existing
reporting conventions. Do not include the restricted question text or
identifiers in that customer output. Malformed visibility values and malformed
question data fail explicitly instead of defaulting to customer visibility.

### 5.3 Publication boundary

Generate restricted working copies and customer candidates in isolated
working storage, not inside the customer publication tree or installed skills.
Validate the complete customer artefact set before publishing it.

A failed projection, inconsistent reference or failed requested identity build
must not publish a partial or internal kit. Do not reuse uncertified existing
customer outputs or leave restricted auxiliary JSON alongside the published
artefacts. Existing unrelated files are not automatically deleted: refuse a
conflicting/uncertified target or use a new safe target.

No new performance cache is introduced. Any existing reuse must not cross the
audience boundary or replace source/evidence checks.

## 6. Testable acceptance

| ID | Required result |
|---|---|
| VCP-01 | Missing/partial cost bases produce explicit availability and null cost-dependent numeric fields; zero-agent/no-model inputs cannot imply a free deployment. |
| VCP-02 | Existing supported complete costs and evidenced zeros preserve their meaning; zero-denominator ROI remains undefined; malformed inputs and provenance violations still refuse. |
| VCP-03 | Benefit-only ranges and sensitivity remain useful and accurately labelled; portfolio/scenario/CLI/application/HTML outputs contain no unsupported financial claim or null-to-zero fallback. |
| VCP-04 | Ordinary customer identity builds use projected inputs for both seeding and application; customer audience metadata and references are consistent across JSON, catalogue, HTML and ZIP members. |
| VCP-05 | Internal/unlabelled questions and questions with internal/unresolved citations do not appear in customer output; explicit safe customer questions remain; internal packs retain their questions. |
| VCP-06 | Private sentinel text, agent/evidence IDs and restricted configuration are absent from every outgoing customer artefact. Failed projection/generation and conflicting targets publish nothing unsafe and preserve unrelated files. |
| VCP-07 | The eight-skill distribution, recursive supporting-file cap, quoted metadata/native booleans, source-only financial boundary, offline standard-library operation and existing safety controls remain intact. |
| VCP-08 | Focused RED/GREEN evidence, strict L1, renderer DOM and browser L2, generated-output checks and repeated-package proof cover one final source head; rebuilt-package host acceptance is distinct from earlier ZIP evidence. |

Use synthetic Caldova Industrial AG data only. Test specific restricted
sentinels and structured audience/reference invariants; do not blacklist
every occurrence of the word "internal" in reusable kit code.

## 7. Verification and handover

The later plan must identify exact existing files and focused tests. Code and
renderer changes are test-first. Regenerate template, package and applicable
demo outputs only through their sanctioned builders.

Run `python tools/dev.py check --strict` with the correct existing interpreter
and fresh CI-mode release lookup, then `python tools/dev.py site e2e --strict`.
Record any platform skips, warnings and resource-bounded equivalent browser
execution explicitly. A focused pass is not a substitute for complete gates.
Verify actual inventory, customer artefacts and repeated bytes.

Preserve published releases and historical raster profiles. If intended
unreleased input changes affect the current finite profile, measure the real
differences and retain their evidence; do not weaken pins, extend wildcard
versions or substitute a golden archive to hide a mismatch.

Every rebuilt ZIP has its own hash and requires fresh acceptance. A person
must verify real new-chat skill loading/routing, the relevant behaviour and
the outstanding safety evaluation against that exact package. Separate
retained developer receiver compatibility from actual host acquisition/export.

The person-operated final path is head-qualified maintainer sign-off, passing
checks, merge and a new matching-source owner release dispatch with truthful
manual confirmations. No agent publication follows from this specification.

## 8. Readiness and sharing state at the original draft

- Conversational behaviour and three design sections: approved as recorded.
- Written-spec review: pending.
- New implementation plan and its explicit approval: pending.
- Source/evidence sharing for the live public repository: not approved here.
- Production implementation and new-package acceptance: not performed.
- Protected readiness/approval labels and release authorisation: not inferred.

The original compatibility idea, specification, plan and sprint checkpoints
remain intact. This local proposal is a scoped follow-on, not a rewrite of
their approval or execution history.

## 9. Approved plan and storage-failure clarification

The human approved the written specification at `8f40313`, then approved the
[completed, corrected implementation plan](../plans/2026-11-29-value-customer-privacy-plan.md)
with SHA256
`1b81b141ecf1f0070e3ca275c507e81d93bb9f2246cb3526ba293556aae1f5ab`
using `approve_final_plan=true` in the 29 November conversation.
The preceding general execution request did not approve later draft edits;
the final available contents were presented with their fingerprint.

The final approval explicitly clarifies output I/O failure. Customer data is
fully projected and validated in private staging before any destination
writes. If copying fails, already-safe partial files may remain locally.
Report incomplete publication and incomplete cleanup, return failure and
issue no success receipt. Never infer pathname ownership and delete files
another writer may have replaced or added. Do not reuse that uncertified
target; a person inspects it and chooses a new target. Source, projection and
generation failures still refuse before publication, and no host artefact
sharing follows an incomplete result.

Local subagent implementation is approved in the order backend, renderer,
customer privacy, then documentation/integration, with specification and
correctness review after each slice. Normal bounded local commits are
permitted; no public push, raw-report upload, protected label, settings change,
merge, release/tag, deployment or workflow dispatch is authorised.

Read-only implementation prerequisites were checked: the existing protected
routing and supported financial arithmetic passed 17 tests; main remains
protected by Active ruleset `28252822`, without bypass actors and with strict
required Actions checks. Exact 1.11.1 release/tag lookups returned HTTP 404.
Refresh publication state before product edits; those checks do not grant
new publication permission.

## 10. Customer history clarification

During real explicit-configuration testing, the customer certificate refused
an unstructured history entry referencing an excluded actor. The human chose
`withhold-restricted-entries` in the current conversation.

For customer identity copies only, withhold the whole changelog entry when it
references a known restricted actor. Preserve safe entries verbatim and leave
the original configuration and history unchanged. Match known actor IDs or
names using the existing reference semantics; do not replace substrings in
prose, edit dates/versions, invent replacement events or weaken certification.
Clearly identify the customer history as a projection with a generic notice
that does not expose restricted identifiers or working paths. Existing
internal visibility/source restrictions still apply. Malformed history data
fails explicitly.

This clarifies D2's supplied-input projection, not a new history engine,
input schema, blanket sharing clearance or publication approval.

### Required dependent generator correction

Real testing found that the existing history producer invents a
first-version event when the projected history is empty. The necessary D2
correction therefore includes the customer-only history branch in
[identity_docs.py](../../plugin/skills/frontier-agent-identity/kit/scripts/identity_docs.py).
Customer empty history must render a projection notice and no synthetic
version/date event. Internal and legacy no-audience fallback behaviour remains
unchanged; safe supplied customer entries retain their original text and dates.
No other kit generator or template change is implied.

This source change may alter a copied script hash in the current unreleased
1.11.1 input profile. Measure any actual difference and obtain the bounded
profile disposition before replay; never ignore a whole file, overwrite the
original preservation fixture, loosen a published profile or claim unchanged
bytes when they changed.

## 11. Approved measured preservation dependency

On 29 November 2026, paired real internal-kit generation at `14ebe49`
confirmed the same 205 non-raster paths. Exactly 204 inputs were byte-identical;
only the copied history script changed. The original script passed the
historical 1.11.0 replay (205 inputs, 223 restored rasters). The unchanged
1.11.1 profile correctly refused the new script before changing any raster.
This measurement does not yet certify complete 429-file kit parity.

The human explicitly approved the bounded dependency update in the current
conversation (`approve_measured_preservation_update=true`):

- Change only the history-script digest in the unreleased
  [1.11.1 profile](../../tests/fixtures/caldova-raster-1.11.1-inputs.json)
  and its exact checker/test pin. The measured script digest is
  `0a1bbd6db47b537d182357463200a753bed8fc51881bd0790f76ad1072ab9429`;
  the proposed canonical profile digest is
  `a473e02b8cabd2241629d566837fd224dc9f2c4bce57f79b070931d530a9f443`.
- Keep every historical profile and the
  [original 19-file snapshot](../../tests/fixtures/cowork-identity-originals.json)
  unchanged. Its original history-script digest remains
  `0add18be32170798c79f2b982c9073bb21ae4b4e1a38562a9cd5d576d62ae959`.
- Preservation tests reconstruct and verify that exact original script by
  reversing only the approved eight-line customer-history correction. Compare
  all 429 generated kit paths, require the other 428 files to be byte-identical,
  and verify both exact copied-script digests. Mutations outside the approved
  correction must fail, rather than disappear under whole-file exclusion.
- Preserve the existing two override paths, all 205 input checks, 223 raster
  checks, named-version refusals and finished-archive authority. No golden ZIP
  substitution, skipped hash, historical pin change or broader replay
  permission is approved.

The local measurement log has SHA256
`fc79a4ef78ad299d56c9201e829525880dc575ce2ff084295e95d2debf28e575`.
The approved implementation plan remains byte-identical at
`1b81b141ecf1f0070e3ca275c507e81d93bb9f2246cb3526ba293556aae1f5ab`;
this explicit measured amendment supersedes only its no-generator-change
assumption. Public sharing, host acceptance and release remain separate.

## 12. POSIX publication identity amendment

### Evidence and actual decisions

Review of `ea2aad43dd48e9ce6d24376b848fe66d27e7e735` closed the Windows
containment finding. Six focused reviewer tests and native sharing-denial
controls passed. The parent separately passed three native containment and
failure tests. This is Windows evidence, not Linux execution or final gates.

The same review found a POSIX ownership gap: after `mkdir`, a separate `open`
can adopt another writer's ordinary replacement directory. In an API model
executing the actual helper, the created inode was 13, the adopted foreign
inode was 3, and the helper wrote there and accepted verification. This is
model evidence, not an executed Linux reproduction. A no-follow open prevents
link traversal but does not prove ownership of an ordinary replacement.

On 30 November 2026, the human selected `atomic-private-identity`, then
explicitly approved the architecture and failure/test sections using
`approve_posix_atomic_architecture=true` and
`approve_posix_atomic_verification=true`. Temporary POSIX refusal was
considered but not selected because it would narrow customer build support.
These decisions approve this bounded design, not unseen implementation
planning, successful Linux execution, public sharing or release.

### Architecture and data flow

Keep the runtime-verified Windows publisher unchanged. For Linux customer
publication:

1. Apply all existing input, financial, audience and certification checks
   before final destination mutation. Assemble complete export branches in
   trusted private storage using only the certified artefact set. Do not
   include raw inputs, private working files or uncertified auxiliary reports.
2. Hold each prepared branch's verified private-directory identity before
   publishing it. Resolve existing destination parents through validated
   no-follow directory handles. Group missing ancestors into the prepared
   branch; never create a public directory and adopt a later pathname snapshot.
3. Publish a new branch relative to the verified existing parent with native
   atomic no-replace semantics. On Linux, use
   [renameat2 with RENAME_NOREPLACE](https://man7.org/linux/man-pages/man2/rename.2.html)
   through Python's standard-library native interface, without a new package
   or guessed syscall number. Do not write into a branch after publishing it.
4. Existing-parent standalone outputs may retain exclusive handle-relative
   file creation. Preserve caller filenames, output contents, CLI flags and
   input schemas. Never open or adopt an uncertified replacement as the
   expected destination object.
5. Check native no-replace support and same-filesystem requirements before
   publication. Unsupported or cross-filesystem cases fail explicitly.
   There is no ordinary rename/copy fallback, new configuration flag or
   automatic relocation of private inputs into customer export folders.

Atomic movement does not promise that another authorised process can never
rename an output after completion. Verification must bind the published
object to the identity held from private preparation, not retrospectively
accept a different public object. Replaced or inconsistent targets cannot
receive writes or a success receipt.

### Failure and verification contract

Projection, certification, capability and same-filesystem failures return 2
before final destination mutation, with generic diagnostics and no success
receipt or private-path disclosure. Atomic collisions preserve the other
writer's directory and files. If a later operation fails after a safe unit was
published, retain those safe partial outputs for inspection; never delete,
reuse or adopt foreign/replaced targets. Emit success only after identity
verification and handle cleanup succeed.

The correction requires genuine RED/GREEN coverage of ordinary-directory
substitution, atomic conflicts, missing ancestors, unsupported capabilities,
cross-filesystem refusal, partial publication and cleanup failure. Adapt the
existing I/O/substitution injections so they reach POSIX operations as well
as Windows operations; a Windows-only hook is not POSIX coverage. Preserve
all customer privacy, financial ancestry and Windows regression assertions.

Actual Linux execution on the final source remains a required gate.
Local WSL is unavailable and Docker was not found in PATH or its two standard
installation locations. API models and static review are not substitutes;
no Linux pass, new-head CI result or whole-task completion is claimed.
The original approved plan fingerprint and all historical records remain
unchanged. A bounded test-first planning amendment and actual approval of
those written contents precede further delegated implementation.
