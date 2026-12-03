# SPRINT-014: Cowork install compatibility

| Field | Value |
|---|---|
| Version | 0.16 |
| Date | 2026-11-30 |
| Author | AI assistant; AI-assisted planning-document drafting from the human decisions and supplied evidence; AI-assisted #95 implementation checkpoint maintenance; AI-assisted POSIX planning and same-task correction |
| Status | Final implementation gates passed and exact ZIP accepted by the maintainer; documentation-only release preparation checks/review and human merge/publication pending |
| Scope | NEXT 1.11.1 eight-skill compatibility history and local value/customer-privacy follow-on design; historical planning/prerequisite evidence retained; no publication authority |
| References | [Catalogue](README.md), [Work item #87](https://github.com/urruegg/frontier-envisioning/issues/87), [Idea](../ideas/2026-11-27-cowork-install-compatibility.md), [Approved written spec](../specs/2026-11-27-cowork-install-compatibility-design.md), [Approved NEW 1.11.1 implementation plan](../plans/2026-11-27-cowork-install-compatibility-plan.md), [Historical 1.11.0 baseline plan](../plans/2026-11-26-plugin-health-and-finops-exclusion-plan.md), [Host receipt #81](https://github.com/urruegg/frontier-envisioning/issues/81#issuecomment-7222569867), [Closeout hub #86](https://github.com/urruegg/frontier-envisioning/issues/86), [Local D1/D2/D4 spec](../specs/2026-11-29-value-customer-privacy-design.md), [New local D1/D2/D4 plan](../plans/2026-11-29-value-customer-privacy-plan.md) |

## Outcome and work item

### Human acceptance and release preparation, 30 November 2026

The maintainer stated, "okay we've successfully tested the version 1.11.1 and
you can now prepare the release", then explicitly confirmed:

- `exact_candidate_tested=true`: ZIP SHA256
  `42aa176e06714a081c0b63eb2f8a27f5cd3bd98d9fe70bfcf050b6616f522d5d`,
  813,906 bytes, eight skills/82 skill files/90 ZIP entries.
- All manual release checks completed: validators/security/package, fresh-chat
  routing and installation, and D1/D2/D4 behaviour.
- `maintainer_signoff=true` for reviewed source
  `9448c19f47238cf1ea635113850bf1366efc655e` and its passing checks.

The [source-attributed acceptance record](https://github.com/urruegg/frontier-envisioning/pull/96#issuecomment-7287250776)
records the actual conversational decision. It is not a formal GitHub review,
independent reproduction or raw tenant-report upload. Separate OneDrive
telemetry is not inferred from the general installation confirmation.

At `9448c19`, complete local strict L1 ended `ALL GATES PASSED`: 1,203 tests,
4,126 subtests, 16 explicit platform/legacy/offline skips, all 87 self-tests
and 205 DOM tests. The named required pinned receiver passed six checks with
zero skips. The whole local browser suite passed 76 tests without retries.
[Native CI 46457368043](https://github.com/urruegg/frontier-envisioning/actions/runs/46457368043)
passed L1/L2/IaC: 1,207 tests, 4,123 subtests, 12 accounted skips, all 205 DOM
and 76 browser tests. All seven Linux customer-publication cases executed.
[CodeQL 46457368224](https://github.com/urruegg/frontier-envisioning/actions/runs/46457368224)
passed all analyses. Complete native/raw local evidence is qualified in #96.

Two sanctioned builds matched all three dist and 441 demo file maps.
Exact-ZIP customer identity/value/ontology repeats matched all 392 outgoing
paths and bytes; original inputs were unchanged. Native/local plugin bytes
match. An initial comparison used different output-folder arguments; only
the truthful destination in `report.json` differed. The identical-argument
proof passed without a production fix, exclusion or normalisation.

The current release preparation changes only prose records, not the accepted
plugin or historical evidence. Its final commit still needs current checks
and person review. The previous pending/failure checkpoints below remain
source-qualified history, not open failures of `9448c19`.
PR #96 has not been merged and 1.11.1 has not been published. A person reviews
and merges, then starts a new owner release workflow on matching 1.11.1 main
with actual manual checks and publication confirmation. No agent merge,
formal approval, protected-label change, tag, dispatch or publication occurs.

### Integration findings closed before refreeze, 30 November 2026

The first frozen attempt `5fd46bb` is superseded, not a passing candidate.
Its automatic CI passed 1,205 unit/pipeline tests and all 87 self-tests, but
failed six of 205 DOM tests; L2 was skipped. The local strict run was stopped
at 37% unit progress after review found a separate D4 gap and has no complete
result.

- C1 `e522699` closes question eligibility over original, effective evidence
  restrictions, not authored visibility alone. Two tests produced 14 genuine
  RED assertion failures before the fix; 60 bounded regressions passed.
  The parent passed both direct-builder cases; the original reviewer closed
  the finding with ordered SPEC/QUALITY passes and anonymous-report controls.
- R `db4aa03` distinguishes explicit legacy DTOs from current complete-cost
  producer results, retaining actual priced amounts and fresh viewer gates.
  A genuine PRD omission now shows present value of benefits before costs
  instead of dropping benefit-only value or claiming NPV. A single fresh
  sanctioned `demo dom --strict` run passed all 205 DOM tests, zero skips;
  the coupled real Chromium test passed after its earlier RED, with no retry.
  Parent and final reviewer SPEC/QUALITY reviews passed for the bounded delta.
- Sanctioned template/package/demo/documentation regeneration and actual
  ten-image verification passed again. Generated outputs, not hand edits,
  must be committed before the next exact-head full gates.

No Critical or Important review finding remains open in the reviewed scope.
That is not final gate completion, maintainer sign-off or release acceptance.
The next frozen head still needs complete strict L1, whole L2, new native CI,
the required retained receiver and repeated package/customer-file proof.
Rebuilt-ZIP Cowork acceptance and person-operated merge/release remain open.

### Local dependency and documentation close-out, 30 November 2026

The approved code and dependent-test slices through `5cc40bc` passed ordered
specification then quality review. These are local component results, not
final-head release acceptance:

- Preservation `4b1379`: 63 tests passed; both real kits and ZIP member sets
  have 429 paths, 428 byte-identical files and one exact approved history-script
  delta. Each side checked 205 inputs, replayed 223 rasters and passed 12
  generated-kit tests. Original snapshot and historical profiles are unchanged.
- Process-context `40dc261`: restore original evidence privately after
  projected identity derivation. The existing real export test failed before
  the correction and passed unchanged afterwards. Twelve focused tests passed;
  two separate parent process/source-refusal tests passed.
- Dependent tests `5cc40bc`: 404 tests passed in one combined runner; four
  separate parent cases passed. Unmarked private-prose refusals, financial
  withholding and direct/internal diagnostics remain covered. Plain internal
  invalid-value failure may retain its requested input working copy, not a
  successful Blueprint; customer publication guarantees were not relaxed.
- Product prose covers the approved value availability, question sharing,
  customer identity/history, original process context and native publication
  contract. Parent review corrected an unsupported final-HTML claim and
  clarified preserved citation shorthand. Strict documentation validation
  reported zero errors; 45 document/demo contract tests passed in 15.099 seconds.

The known generated installer change is parent-owned and will be regenerated
with the template/package/demo/documentation assets, not hand-edited.
Complete strict L1, all DOM/browser L2, final-source receiver/CI, repeated
package/customer-file proof and final integration review remain pending.
Historical `096d573` native evidence is not a pass for later changed sources.
Actual rebuilt-ZIP Cowork acceptance, maintainer sign-off and person-operated
merge/release remain separate; no final candidate hash is accepted here.

### Native customer-publication correction, 30 November 2026

The fixed verification candidate `096d573e1748fc850cc61779c52ae73627324cb7`
passed ordered specification review, then quality review, with no outstanding
critical or important findings in that scope. Six independent local review
checks passed; the parent's model and real Windows final-open checks also
passed. This is engineering review, not human maintainer approval.

[Automatic CI run 46393542545](https://github.com/urruegg/frontier-envisioning/actions/runs/46393542545)
executed the corrected source on Linux. All 39 customer-privacy module cases
were accounted for: 38 passed and the Windows directory-sharing contract was
skipped. The complete pytest `-ra` skip list accounts for all 12 skips across
the suite: three other Windows junction tests, two legacy release tests,
that Windows sharing test, five unrequested receiver integrations and one
offline release-evidence case. No native Linux or cross-filesystem fixture
case was skipped. This qualifies the seven Linux-only cases, including real
cross-filesystem refusal, atomic collisions, held private identities,
missing-ancestor grouping and publication/cleanup failures. Actual customer
kit/configuration/repeated-output cases passed too; these are not model-only
or aggregate-count assumptions.

The full run still failed: **19 failed, 1,195 passed, 12 skipped**, one warning
and 4,058 passed subtests in 585.29 seconds. All 19 failure entries are outside
the customer-privacy module: two original-script guards, two financial
fixture/assertion cases, 12 ontology diagnostic subcases and three ontology
fixture cases. None is waived. L2 was skipped because L1 failed; IaC and
[CodeQL](https://github.com/urruegg/frontier-envisioning/actions/runs/46393542619)
passed for this source only.

The retained native L1 log is 148,315 bytes, SHA256
`386ea0d4cb5e39bea005436bfd397158b18f17f820383af43fc3a8b0ea7199be`.
The code/review slice can proceed to its approved measured-preservation and
other bounded dependencies. Final-head L1/L2, required receiver, repeated
package proof, documentation and rebuilt-package host acceptance remain
open. Native evidence for `096d573` does not certify later changed sources or
grant merge/release readiness.

### Actual native Linux RED, 30 November 2026

The approved test-only checkpoint `3345648fdc027528cbbef106ebb0000408c2a6ac`
was pushed normally to the existing Draft #96 after exact-head L0 and
source/neutrality checks passed. No force push, raw report attachment, manual
workflow dispatch, deployment or release action occurred.

[Automatic CI run 46387465883](https://github.com/urruegg/frontier-envisioning/actions/runs/46387465883)
executed on Ubuntu 26.04 with Python 3.12.16. Its PR test-merge source
`1cc7d86ba2fa337e7e0e31ae56367a68ce3fba00` has verified parents `5056f882`
and `3345648f`. The native ordinary-directory substitution test reached the
real directory swap; the foreign directory unexpectedly acquired
`Caldova.html` containing the synthetic certified bytes. The model regression
also failed as intended. This is genuine native RED before the POSIX
production correction, not a Linux skip or model-only inference.

| Result | Actual evidence and limit |
|---|---|
| L1 unit run | 25 failed, 1,186 passed, 12 skipped, one warning and 4,044 passed subtests in 865.15 seconds. The named native/model regressions are RED; the other failures are not waived or all labelled expected. |
| Other open failures | Original-script preservation, dependent financial fixtures, customer ontology diagnostics/fixtures and POSIX fault-hook coverage still need bounded disposition and verification. |
| L2 browser job | Skipped because it depends on passing L1; no browser pass for this head. |
| IaC and CodeQL | Passed for this test-only source; not a new whole-candidate pass. |
| Retained native L1 log | 182,821 bytes, SHA256 `7e46ecd3dcbe1ff9fb69ee1e6a884bbcf59e7213aacd2e85ee2926ce5e3f31ec`; retained locally, not an internal acceptance-report upload. |

This satisfies the approved native-RED prerequisite for the same C2 author
to implement Tasks 2–5. Fixed-source native GREEN, ordered specification and
quality reviews, dependent preservation/documentation work and all final
package/host gates remain open. The
[public-safe PR checkpoint](https://github.com/urruegg/frontier-envisioning/pull/96#issuecomment-7274173315)
records release HOLD; historical `3754aed` checks and the earlier accepted ZIP
do not certify this new source.

### Exact POSIX plan approval, 30 November 2026

The human approved the written plan at `6a6b875`, exact SHA256
`40034b7931dbaa22471fc5c5e3616efcc88a7dc0213729a5f041a1279d44c50e`,
using `approve_exact_posix_implementation_plan=true` after presentation of
the linked file and fingerprint. This includes the explicitly qualified
CI-only sequence: a test-only commit/push for actual Linux RED, then a
locally checked fixed-source verification candidate for automatic Linux
GREEN. A candidate is not accepted until the native checks pass.

Resume the same C2 author test-first, not a duplicate implementation worker.
The reported Caldova-only sharing clearance and separately authorised normal
branch push remain conditional on source/neutrality checks. Raw internal
reports and genuine customer content remain excluded. No protected labels,
formal GitHub review, merge, release, tag, deployment or manual workflow
dispatch follow. The original approved plan remains byte-identical.

Parent final planning validation: `python tools/dev.py docs --strict`
reported zero errors in 44.1 seconds; `git diff --check` passed. The earlier
L0 baseline completed with `ALL GATES PASSED`, including zero repository
errors, six existing ESLint warnings and zero neutrality findings.
These are planning/preflight results, not actual Linux RED/GREEN, final L1/L2
or release acceptance. The drafting-stage pending statements below retain
their original meaning and are superseded by this actual approval.

### POSIX publication planning checkpoint, 30 November 2026

New bounded C2 planning objective: the [separate amendment](../plans/2026-11-30-posix-publication-plan.md)
plans only [v0.5 section 12](../specs/2026-11-29-value-customer-privacy-design.md#12-posix-publication-identity-amendment).
Reuse the [existing #87 idea](../ideas/2026-11-27-cowork-install-compatibility.md);
accountable owner `@urruegg` is distinct from the AI-assisted author.
The human approved atomic-private-identity architecture and verification,
then the written specification amendment after SHA256
`e7fdf6c14ccd0a493c493758643e6601c99929f2def0846ed474f2ab530c80ed`
presentation. **This new written plan's approval is PENDING.**
No implementation or Ready/approved label change follows.

Supplied source `ea2aad43dd48e9ce6d24376b848fe66d27e7e735` closes the Windows
finding (six focused reviewer native tests; three parent native cases passed
in 54.721 seconds). Ordinary POSIX directory substitution remains model/static
evidence: created inode 13, adopted foreign inode 3, foreign write and accepted
verification. It is not Linux runtime proof. Existing 31 Windows passes
(26 C2 plus five C1) are separate historical evidence, not new-code gates.
Human selected owner-prepared CI, then Option 2: keep PUBLIC subject to reported
applicable document-sharing clearance for Caldova-only/no other customer references:

> we got the applicable document sharing for the repo as long as we keep it caldova targeted. no other customer references should be part of it. Customer specific parts are living in the Coworks related tenant.

Human-reported clearance is not independent document verification/classification
change. Genuine customer parts stay tenant-side; raw internal acceptance reports/
real customer content never enter Git or PR attachments.
Actual `approve_scoped_ci_branch_push=true` permits ONLY normal NONFORCE
`fix/87-cowork-1111` → existing Draft #96 AFTER the applicable exact written plan
is approved and neutrality/source checks pass. **New-plan approval remains PENDING.**
Local first; future automatic CI RED/GREEN may use the conditional branch push;
planner performs no push. No force/tags/merge/release/deploy/manual dispatch/
settings/protected labels. Native Linux RED is still NOT RUN, not inferred from consent.

Parent-supplied in-memory MODEL validation used current `ea2aad` helper and
existing C2 fixture without source/test edits. Draft snapshot SHA256
`825932fe762fab1a6ca86a69bcb40d5f56449f11792f7f68c17b117db250d7ba`:
one assertion failure, zero errors, 0.077s, `['Caldova.html'] != []`.
Validation shell exit 0 means expected MODEL RED verified, not unit PASS/Linux.
Local `vcp-posix-plan-model-validation.txt` is not transcribed or published.
The parent subsequently reran the corrected narrow-error prototype against
the unchanged helper, draft snapshot
`a6cc1394ae9ed31033eb6a379cfae6bdfb864fd1cdd9802c1a48c479dee9a5ec`:
one expected assertion failure, zero errors, 0.384 seconds. Native publisher
and portable fault-matrix snippets compiled successfully without execution.
The same parent `python tools/dev.py docs --strict` run reported zero errors
in 21.7 seconds; `git diff --check` passed. This is planning/model evidence,
not native Linux execution, implementation GREEN or final release acceptance.

Planning owns only the new plan, its direct catalogue and this bounded
checkpoint/row. Original approved 118 KB plan and producer history fix remain
untouched. Parent owns native/raster/docs integration and the separate
measured-preservation dependency after C2 specification then quality review.
Parent self-review, AST/docs validation, exact fingerprint and real human plan
approval precede the same C2 continuation; no fresh duplicate implementer.
Human clarification permits append AND edit inside author-owned C2
`CustomerPublication`, including existing hooks, not C1 `CustomerQuestions`,
other files or weaker finance/privacy/Windows assertions. Private-root trust
is the approved prerequisite, not a same-UID guarantee. All tightly coupled
portable I/O hooks must be complete before the first fixed-source candidate commit.
CI-only native GREEN requires that candidate to be committed/pushed first:
native results remain PENDING, not an accepted GREEN checkpoint. The written
plan explicitly presents this sequence for exact human approval; otherwise
an approved local Linux runtime is needed. Test-only CI RED is clearly qualified,
not code completion or full-gate success.
This prose worker has no command executor; post-draft docs/whitespace checks,
hashes and local commit are NOT RUN. Manual metadata/link/interface review
is not an automated pass. Parent supplies fresh read-only API evidence:
`5056`, ruleset `28252822` Active/no bypass, required PR/0 formal approvals,
Actions L1/L2/IaC strict freshness, force/deletion protection and main protected TRUE.
No current #8 dependency, new check by this writer or hook edit. Stale guidance/historical
rows are preserved, not promoted into a new readiness blocker.

### Final local plan approval, 29 November 2026

After correction validation passed with zero documentation errors, the human
approved the available final plan fingerprint
`1b81b141ecf1f0070e3ca275c507e81d93bb9f2246cb3526ba293556aae1f5ab`
using `approve_final_plan=true`. The approval included the
[storage-failure clarification](../specs/2026-11-29-value-customer-privacy-design.md#9-approved-plan-and-storage-failure-clarification).
The earlier 09:16 UTC general approval is not substituted for these final
contents. The plan's Draft metadata records its authoring stage; this
checkpoint records the later real approval.

The existing linked worktree and baseline were checked; 17 routing/financial
tests passed, main's human-applied Active protection remains effective, and
no 1.11.1 release/tag was observed in exact read-only lookups. Local B, R and
C workers run sequentially with ordered specification/correctness reviews.
Implementation and new-package gates are not yet complete. Raw reports and
new source remain local; no public push or protected/release action follows.

### Local follow-on design checkpoint, 29 November 2026

The human selected producer-first D1 missing-cost corrections and D2/D4
customer identity/question projection, then approved the three conversational
design sections. The [new local specification](../specs/2026-11-29-value-customer-privacy-design.md)
records those choices and uses the existing #87 idea/work-package context.
It does not alter the historical compatibility specification or plan below.

The actual current conversation approves the written spec at `8f40313`
(`approve_written_spec=true`). The [complete new local test-first plan](../plans/2026-11-29-value-customer-privacy-plan.md)
is now drafted. The later human statement “the plan is approved please proceed”
at 29 November 09:16 UTC preceded the first final edits at 09:23 UTC.
The parent self-reviewed the full preceding draft, fingerprint
`118CE0224AF9EF90795ED70E248F32B3C40F1F592862F990A70746895E256566`;
its actual `docs --strict` run failed with
`six-field metadata must follow H1`. The same-task planning correction moves
the blockquote below metadata, makes B→R→C→D/parent sequential, and repairs
legacy value/question and safe partial-publication prototypes with focused
tests. That old fingerprint is not the corrected file's digest.
Parent reviews the corrections and binds actual final approval to those
available contents before workers execute; no final approval is recorded by
this correction. No label or readiness change is inferred.
Source/evidence sharing is separate:
classified inputs remain local and no public push is authorised by the design.
The new work is not implemented or Ready for release. This planning slice
edits only the local plan/direct catalogue and this traceability;
post-correction document validation and plan digest calculation remain with
the parent. No commits are made by this planning turn. After actual approval,
bounded local conventional execution commits with normal hooks are permitted,
but no push or public/protected action follows. The previously verified human
`5056` integration is not a new #8 blocker merely because stale prose remains.
The existing #96
candidate remains on HOLD pending the follow-on work and exact-package
acceptance. The earlier rows and checkpoints retain their original dates and
meaning; their approvals do not approve this new written document or plan.

Record the approved implementation and handoff for the compatible NEXT version
**1.11.1**: safe whole-draft install staging, exact recursive file limits,
lossless canonical Identity consolidation, typed metadata preservation and
bounded Factory routing. Owner: `@urruegg`, distinct from AI-assisted authorship.
No schedule, protected Ready label or owner head sign-off is asserted.
The [28 November checkpoint](#current-1111-implementation-checkpoint-28-november-2026)
supersedes historical blocked-execution statements below. The parent reports
the actual human #8/#89 prerequisites merged at `5056`; approval is already
recorded, not requested again.

| Issue | Idea | Spec | Plan | Owner | Dependencies | State | PR/evidence |
|---|---|---|---|---|---|---|---|
| [#87 C2 POSIX](https://github.com/urruegg/frontier-envisioning/issues/87) | [Existing idea](../ideas/2026-11-27-cowork-install-compatibility.md) | [v0.5 section 12](../specs/2026-11-29-value-customer-privacy-design.md#12-posix-publication-identity-amendment) | [Bounded amendment](../plans/2026-11-30-posix-publication-plan.md#2-testable-acceptance), approved SHA256 `40034b79...9d44c50e` | `@urruegg` accountable; same C2 continuation | Private trust, source/neutrality checks, owner-prepared automatic CI and ordered SPEC/QUALITY/integration; scoped normal branch push authorised | Exact plan and qualified CI candidate sequence approved in conversation; native RED NOT RUN; test-first C2 resume authorised, not release readiness | [Draft PR #96](https://github.com/urruegg/frontier-envisioning/pull/96), [actual approval](#exact-posix-plan-approval-30-november-2026); parent document/model/syntax and L0 preflight evidence qualified above; raw reports/real customer content excluded |
| [#87 D1/D2/D4](https://github.com/urruegg/frontier-envisioning/issues/87) | [Existing idea](../ideas/2026-11-27-cowork-install-compatibility.md) | [VCP-01–VCP-08](../specs/2026-11-29-value-customer-privacy-design.md#6-testable-acceptance) | [New local plan](../plans/2026-11-29-value-customer-privacy-plan.md), final SHA256 `1b81b141...aae1f5ab` | `@urruegg` accountable | Ordered implementation/reviews, exact-head gates and fresh package acceptance; separate publication clearance | Written spec at `8f40313` and exact final plan approved in conversation; local implementation authorised, not complete or Ready for release | [Existing PR #96](https://github.com/urruegg/frontier-envisioning/pull/96); actual final approval above; no public sharing or protected labels inferred |
| [#87](https://github.com/urruegg/frontier-envisioning/issues/87) | [Intake and decisions](../ideas/2026-11-27-cowork-install-compatibility.md) | [CWI-01–CWI-07](../specs/2026-11-27-cowork-install-compatibility-design.md#7-acceptance-and-verification-matrix) | [NEW 1.11.1 plan](../plans/2026-11-27-cowork-install-compatibility-plan.md), approved at `7c522ca`; historical H111 plan does not govern #87 execution | `@urruegg` accountable; no final head sign-off inferred | Parent reports human #8/#89 prerequisites merged at `5056`; final full gates/CI/review/merge and fresh #81 host acceptance remain | Tasks 1–5 code complete; Task 6 code focused/required receiver proof complete; prose handoff, not Ready for release | [Actual plan/execution approval](https://github.com/urruegg/frontier-envisioning/issues/87#issuecomment-7224405112), [current source-qualified checkpoint](#current-1111-implementation-checkpoint-28-november-2026); [historical host receipt](https://github.com/urruegg/frontier-envisioning/issues/81#issuecomment-7222569867), [closeout #86](https://github.com/urruegg/frontier-envisioning/issues/86); no fresh host/full-gate pass claimed |

## Actual decision and evidence provenance

This section and the planning/prerequisite records that follow preserve their
original stages. Then-pending approval, #8 and no-implementation statements are
historical; the current implementation checkpoint is appended below.

On **27 November 2026**, the user requested Superpowers brainstorming, selected
`source-consolidation-1111` over build-time projection/manual workarounds, then
explicitly answered `approve_design=true` to the install-flow/safety/verification
design. This is conversational design approval, not review of the written
specification or an implementation plan. Formal independent review, version
bump, protected labels/#8 execution and release publication are not implied.

The later real user follow-up to review of the written specification at
`b9647ea8c824af180cd60975d3f4c4b9e9297e8a` was
**“true please proceed it's approved from my side”**. This approves that written
specification and writing the NEW implementation plan. The earlier unavailable
response was not approval. The new plan remains Proposed, pending separate
explicit human plan approval and readiness. No approval time/label change,
execution or protected permission is inferred.

The [design evidence](../specs/2026-11-27-cowork-install-compatibility-design.md#2-supplied-host-evidence-and-limits)
pins the supplied report and published 1.11.0 ZIP. Actual nested-source and
Identity file-limit refusals left the old Identity 1.9.2 installed. The
documentation-only workaround's successful save, 21/21 installed equality,
identical 429-file Caldova kits and generated-kit tests are **reported human
evidence, not assistant-reproduced validation**. Structural rescore was not
done; the companion repack ZIP was absent at the report-relative path and no
downloaded repack script was executed.

Historical [H111 design](../specs/2026-11-26-plugin-health-and-finops-exclusion-design.md)
and [SPRINT-013](SPRINT-013-agent-factory-handover.md) remain intact. Their
dated approvals/candidate gates and the separately supplied later 1.11.0
publication do not establish 1.11.1 acceptance. #81 remains open for final
new-package real host proof.

## Historical acceptance and design-review gaps

The stable [CWI-01–CWI-07 matrix](../specs/2026-11-27-cowork-install-compatibility-design.md#7-acceptance-and-verification-matrix)
owns the tests and receipts. At this original draft stage none was complete;
the later checkpoint separates code evidence from outstanding full acceptance.
Seven GA skills plus optional Preview Factory ship; FinOps stays source-only
and an older installed copy is not auto-uninstalled.

| Review or dependency | Recorded planning-stage state |
|---|---|
| Written specification | Actual later human follow-up approves reviewed b9647ea content; original conversational approval remains separate history. |
| Implementation plan | Actual approval at `7c522ca` for subagent-driven execution, 27 November 18:25:02 +01:00; Task 0 remains blocked on #8/readiness. Historical H111 plan retains its original scope. No protected labels or implementation completion inferred. |
| Human protected [#8](https://github.com/urruegg/frontier-envisioning/issues/8) baseline | Separate plural session-start correction and Active native main PR/check/freshness/force/deletion protection. Supplied live state: `protected=false`, no rulesets. Existing checks: `L1 quality gate`, `L2 browser tests`, `IaC validation`. Zero formal approvals is feasible for the sole maintainer; real head-qualified sign-off is separate. Missing protection blocks production implementation, not planning. |
| Human [#9](https://github.com/urruegg/frontier-envisioning/issues/9) guidance/clearance | Separate scoped current guidance/publication/adoption after review and clearance; no internal-content publication from public visibility or blanket consent. |
| [Template stable foundation](https://github.com/urruegg/frontier-agent-factory) | Supplied complete authenticated enumeration found no release/tag. Human compatibility verification and genuine stable publication remain separate. Retain exact-commit unreleased-bootstrap consent and no older/main error fallback; Factory remains Preview. |
| New package and [#81](https://github.com/urruegg/frontier-envisioning/issues/81) | All-eight fresh host saves, installed inventory/hashes, OneDrive receipt, structural/publish-bar rescore and vague/explicit routing proof against the rebuilt ZIP remain required; advisory warnings stay visible. |

[#48](https://github.com/urruegg/frontier-envisioning/issues/48) and
[#58](https://github.com/urruegg/frontier-envisioning/issues/58) remain deferred.
Caldova governance/tenant work is untouched. #86 is the linked closeout hub,
not permission to close issues or broaden the implementation.

## Historical documentation validation and prerequisite handoff

### Coupled prerequisite repair, 28 November

The maintainer requested resolving the full-gate failures at 08:47:16 +01:00;
[#89](https://github.com/urruegg/frontier-envisioning/issues/89#issuecomment-7236178007)
records the actual execution direction for the bounded unprotected correction.
This does not authorise protected changes or start #87's production tasks.

Root cause: the inert bootstrap generator assumed the obsolete routing phrase
even after the human-authored hook correction at `0b5382c`. The previous full
gate failed 35 tests with `BootstrapError: unsupported source shape`; earlier
global-interpreter/import failures are separate retained environment evidence.
Neither failure was waived or hidden.

Correction `5084a4ddafdc6a5c2266d15a16af4f1c72b3fe97` changes only the
unprotected generator and its existing tests. It recognises exactly one legacy
or current route, omits a hook-edit proposal for already-current source, reports
source observations truthfully and rejects absent/duplicate/mixed/unknown
shapes before output. Live adoption/publication remains blocked in the inert
report; the existing protected hook bytes and plugin version are unchanged.

| Verification | Actual result |
|---|---|
| Builder RED | Three focused tests produced four expected assertion failures before the correction. |
| Builder GREEN | Three focused tests passed; combined bootstrap/guard regressions passed with four existing Windows symlink-privilege skips. |
| Parent specification review, then quality review | The bounded change matches #89; exact-shape rejection, no-op preservation, source hashes, legacy compatibility and inert authority boundaries retained. No outstanding findings. Advisory review, not human approval. |
| Parent `python -B -m unittest tests.unit.test_governance_bootstrap tests.unit.test_guard_hook -v` | 61 run: 57 passed, four existing Windows symlink-privilege skips; zero failures (38.768 seconds). All 15 guard tests passed. |
| Scoped Ruff and `git diff --check` | Passed; no new lint or whitespace errors. |
| Protected-source comparison against `0b5382c` | No changes under `.github/hooks/`. |
| Full local quality gate and current-head PR checks | Still required; focused proof is not full L1/L2 or published-release reproduction. |

The existing selected Python 3.11.9 virtual environment is used with inherited
`PYTHONHOME` removed only for the process. No persistent environment/settings
change or new dependency is part of this repair.
Prerequisite [PR #88](https://github.com/urruegg/frontier-envisioning/pull/88)
still requires actual passing gates and a human-reviewed merge before #87
production implementation. The original plan approval remains valid.

### Historical blocked-execution checkpoint (27 November)

The [actual plan approval](https://github.com/urruegg/frontier-envisioning/issues/87#issuecomment-7224405112)
supersedes earlier pending-plan statements below. Fresh checks still find
unprotected main, empty native rules and legacy protected routing at `482aa816`.
The approved plan stops production until the human #8 baseline exists.
No implementer was launched and no test/code/bump/package change occurred.
Earlier planning validation remains historical evidence, not current product
verification or readiness.

The following table preserves the original written-spec slice's provenance;
it is not the post-plan validation result.

The parent supplied the isolated `docs/87-cowork-compatibility` worktree context
at clean base `482aa816e8867575a2557230d596788e694d64fe`. This drafting agent
does not recheck branch/cleanliness through git or use the dirty primary checkout.

| Check | Evidence and limit |
|---|---|
| Pre-edit `python tools\dev.py docs --strict` | Parent-reported clean-base result: **0 errors; documentation-only ALL GATES PASSED**. This is not post-edit validation. |
| One manual self-review | Reviewed the six changed records for metadata, relative links, acceptance, placeholders, scope and approval/evidence distinctions. Corrected obsolete-note hyperlink risk and old-version/publication attribution wording. This is not an automated document-gate pass. |
| Initial post-edit `python tools\dev.py docs --strict` | Parent execution failed with two errors: missing plan links in sprint References and the Plan column. This failure is not replaced by the clean-baseline pass. |
| Strict sprint traceability | The existing checker requires plan-document references even for Draft records. The actual related 1.11.0 plan is linked solely as historical baseline context; no 1.11.1 plan, execution approval or Ready state is inferred. The checker is unchanged. |
| Post-correction validation | Parent ran `python tools\dev.py docs --strict`: **0 errors; documentation-only ALL GATES PASSED** (4.3 seconds). `git diff --check` also passed. This is not product L1/L2, live approval verification or new-package/host acceptance. |

The original written-spec slice changed only idea/spec/sprint and their three
catalogues; its parent-reported validation above remains historical.
The later plan-only slice adds the NEW plan/direct catalogue and updates only
these directly related planning records/catalogue states.
The plan writer has no terminal tool: post-plan
`python tools\dev.py docs --strict` and `git diff --check` could not be run.
The parent subsequently ran those checks: **0 document errors;
documentation-only ALL GATES PASSED** (7.8 seconds), and no whitespace errors.
Thirty complete Python plan blocks parsed without execution; the three proposed
descriptions measured 610, 722 and 590 UTF-16 units against the 900-unit limit.
These are planning checks, not implementation, product gates or host acceptance.
Manual link/metadata/scope review is not an automated pass. At that drafting
handoff, parent post-edit document validation and plan self-review were pending.
No product builder/test, bump, dependency installation, git/GitHub operation,
protected edit, release action or internal-material reclassification is
performed by that planning slice. Its next handoff was the Proposed plan, not
execution or implementation readiness. The later approved execution follows.

## Current 1.11.1 implementation checkpoint (28 November 2026)

The actual user approved written specification
`b9647ea8c824af180cd60975d3f4c4b9e9297e8a`, the full plan
`7c522cabe872bc1390ac15acb7df117ebad5d6a8` and delegated execution in the
recorded receipts above. The parent supplies human #8/#89 prerequisite merge
at `5056`, after [PR #88](https://github.com/urruegg/frontier-envisioning/pull/88)
full-gate and 1.11.0 reproduction evidence. Those are **historical engineering
prerequisites**, not current 1.11.1 QA, new approval or publication authority.
The earlier `protected=false`/legacy-routing observations are retained history;
this prose worker made no GitHub/settings check or protected change.

The parent supplied branch `fix/87-cowork-1111`, the isolated
`frontier-envisioning-wt-87` worktree and clean pre-prose head
`8b9de8cfb0306fc62020121aa8c812989c4bf711`. Branch/cleanliness are supplied
identities, not a git check here. Code Tasks 1–5 and Task 6 integration received
ordered parent specification then quality review; the supplied focused
results below are actual code evidence, **not commands run by this prose worker**.
Runs are separate, not additive totals. `@urruegg` remains accountable.

| Approved task / real issue | Code source | Actual supplied evidence and limits |
|---|---|---|
| Task 1 — first bump and finite inventory [#90](https://github.com/urruegg/frontier-envisioning/issues/90) | [66d70c0](https://github.com/urruegg/frontier-envisioning/commit/66d70c0) | Code complete: 1.11.1 version preparation and finite eight-skill policy. No release published; historical policy retained. |
| Task 2 — read-only whole-draft preflight [#91](https://github.com/urruegg/frontier-envisioning/issues/91) | [9c0b87](https://github.com/urruegg/frontier-envisioning/commit/9c0b87), parent correction [e1c71fb](https://github.com/urruegg/frontier-envisioning/commit/e1c71fb) | Code complete after actual review RED of nine assertions; corrected suite 21 tests passed. Exact explicit-root, whole-draft/global hash/budget checks and truthful output states; local proof is not host staging/saves. |
| Task 3 — lossless Identity consolidation [#92](https://github.com/urruegg/frontier-envisioning/issues/92) | [35111b6](https://github.com/urruegg/frontier-envisioning/commit/35111b6) | Code/source complete: five tests passed; literal brand 2,657 bytes/data unchanged, 19 script/kit/other-example digests unchanged. Shipped path inventories unchanged apart from the three approved Identity removals. Original/current configured kits have exact 429-regular-file and ZIP-member content equality; 12 generated-kit tests passed twice. Identity 21 total / 20 extras. |
| Task 4 — quoted metadata and scoped routing [#93](https://github.com/urruegg/frontier-envisioning/issues/93) | [1dcfe0e](https://github.com/urruegg/frontier-envisioning/commit/1dcfe0e) | Code/procedure complete: 19 focused tests passed, zero skips; descriptions 610/722/590 UTF-16 units, all within 900. Raw quoted/native boolean meanings unchanged; five guardrail groups retained verbatim and historical host evidence qualified. No host routing or score claim. |
| Task 5 — budget/source gates and finite profile [#94](https://github.com/urruegg/frontier-envisioning/issues/94) | [027641f](https://github.com/urruegg/frontier-envisioning/commit/027641f) | Code complete: 92 tests passed, zero skips (54 raster, 38 source/distribution/notice). Actual normal `--no-png` measurement verified 205 non-raster inputs/223 old PNGs. New finite profile pin `0358079f432f25932d308542a796faf26363a378f0b0cf7a9d3b4dea001bf1d9`; only two approved override paths; old records unchanged. Not fresh raster conversion or full release proof. |
| Task 6 — callers, exact-package integration and focused proof [#95](https://github.com/urruegg/frontier-envisioning/issues/95) | [8b9de8cfb0306fc62020121aa8c812989c4bf711](https://github.com/urruegg/frontier-envisioning/commit/8b9de8cfb0306fc62020121aa8c812989c4bf711) | Code complete: actual required caller RED of two failures before repair; 179 focused unit/regression tests ran, 177 passed, two existing skips. Self-test 87 PASS / 0 FAIL / ALL PASSED. Exact extracted-package/no-source-fallback and installed/seed/financial/core regression proof supplied; final post-prose packaging/full gates remain. |
| Task 6 — required actual retained receiver | `0bb2b1ba13cff77ee0bc3f271baddd3f89f9165d` | Six passed, zero skips; 149 blobs/726,850 bytes, pinned Python 3.14.10/jsonschema 4.25.1. Developer reference compatibility, not actual customer acquisition/review, export-run receiver validation or Node 24/full customer-stack certification. |
| Task 6 — eligible prose | This uncommitted prose slice | Only installer/product guide, new unreleased changelog section, bounded PRD/design checkpoints and this sprint/direct catalogue updated. Read-only current interfaces consulted; no code, generated/template, image, test, profile, settings or GitHub change. Strict document check not run: no terminal tool is exposed. |

The parent separately observed and verified the old ignored validation caches
as **36 + 1 = 37 files**, then cleaned only those exact paths. This is previous
parent evidence, not deletion by this worker or permission for arbitrary cleanup.
Future Python runs in package/draft/generated-kit trees use bytecode-off
execution; caches remain countable/rejected, not silently filtered. Original
source/snapshot and old pins remain preserved.

Current [requirements](../prd.md#next-1111-cowork-compatibility) and
[read-only flow](../solution-design.md#1111-read-only-cowork-preflight) align
package verification → actual authorised clean staging → global staged
verification → actual whole saves/receipts → installed equality → separate
sync/fresh-chat health. [B.9](../solution-design.md#cowork-1111-verification-checkpoint-28-november-2026)
records output shapes, component evidence and required checks.

### Current release and template boundaries

The supplied [release run 45961324773](https://github.com/urruegg/frontier-envisioning/actions/runs/45961324773)
published **1.11.0 on 27 November 2026 at 08:02:22 UTC**. Keep that release/tag
and all historical receipts immutable. Main at supplied `5056` carries 1.11.0.
The attempted release requesting 1.11.1 against that main metadata failed as
expected; it is not 1.11.1 QA or permission to rerun publication. This approved
patch implements **1.11.1, not published**. After actual new-package checks,
review and merge, a new matching-version owner run is separate human work.
Agents do not dispatch publish or pretend GitHub formal self-approval.

The last supplied complete stable-template lookup found none published.
Fixed profile 0.1 still pins `urruegg/frontier-agent-factory`. Only a healthy
complete no-stable result for the actual new handover permits explicit consent
to an immutable unreleased bootstrap; access/incomplete/ambiguous/incompatible
results block with no main/older fallback. Genuine first stable publication and
full Python 3.12+/Node 24 LTS receiving/customer-stack checks remain separate
human work. Producer Python 3.11+ stdlib/offline compatibility does not certify
that stack or graduate optional Preview Factory. Financial ancestry, real
owners, stricter sharing/public-source/IP controls and Proposed policy/ADR
status are unchanged. Broad #9, #48/#58, external `work-iq-sphere`, customer
tenant work and internal-content classification/publicity remain out of scope.

### Parent handoff and current validation gaps

- Freeze and review these six prose paths; request the actual local
  `python tools/dev.py docs --strict` through the parent loop. **Not run here:
  no terminal tool is available.** Earlier document passes above are historical,
  not validation of this slice.
- Rebuild and final-verify the changed package/generated installer after
  README changes. The pre-prose code-only package digest is valid only for its
  old bytes, not a final new ZIP. Record actual bytes/digest/inventory and
  independent repeat/extracted-package proof after they exist.
- Run actual full current L1/L2 and reviewed-head automatic CI. None has been
  performed yet for this 1.11.1 handoff; focused GREEN and historical PR #88/
  1.11.0 reproduction are not substitutes.
- Collect actual human all-eight approvals/save receipts, complete installed
  inventory/version/hashes and failed-save retained-version evidence where
  applicable; missing reads are unverified. Record OneDrive sync separately.
  Fresh-chat health/structural/publish-bar scores and the real explicit/vague
  Factory/Design/both Work IQ scope routing matrix must use the exact rebuilt ZIP.
- Maintainer review/head-qualified sign-off and merge remain outstanding.
  Publication is a later new human decision/run after actual manual checks,
  not Ready-for-release status, workflow dispatch or internal/IP clearance.

One manual self-review checked the six paths for contradictory current/history
instructions, links, evidence/status, privacy and scope. It corrected the old
architecture installer entry and qualified the original B.8.1 procedure as
historical, preserving its counts. This is not automated document validation.
This worker returns prose for parent review and validation, then stops.
