# POSIX customer publication: bounded implementation-plan amendment

| Field | Value |
|---|---|
| Version | 0.2 |
| Date | 2026-11-30 |
| Author | AI assistant; AI-assisted planning from the supplied human decisions and local source |
| Status | Draft; actual human approval of this written plan PENDING; implementation stopped |
| Scope | Only C2 portable publisher root correction; accountable owner `@urruegg`, distinct from author |
| References | [Catalogue](README.md), [Issue #87](https://github.com/urruegg/frontier-envisioning/issues/87), [Candidate PR #96](https://github.com/urruegg/frontier-envisioning/pull/96), [Existing idea](../ideas/2026-11-27-cowork-install-compatibility.md), [Approved design v0.5 section 12](../specs/2026-11-29-value-customer-privacy-design.md#12-posix-publication-identity-amendment), [Original approved plan](2026-11-29-value-customer-privacy-plan.md), [SPRINT-014](../sprints/SPRINT-014-cowork-install-compatibility.md), [PRD A.13](../prd.md#a13-open-decisions), [B.9 verification](../solution-design.md#b9-quality-and-testing), [AGENTS](../../AGENTS.md) |

> **For agentic workers:** require exact human plan approval/readiness first.
> REQUIRED SUB-SKILL: available `subagent-driven-development`, or AGENTS fallback.
> Resume the same bounded C2 `frontier-builder` continuation, not a fresh duplicate
> implementation worker; parent SPEC then QUALITY reviews.
> No nested agents/tool/model overrides. Only conditional Caldova-only branch
> sharing below; planner performs no push. Raw reports/real customer content excluded.

## 1. Goal, authority and readiness

**Goal:** close the POSIX creation/adoption race; preserve Windows, output bytes/names
and CLI/schema. Reuse the #87 idea. Original plan stays byte-identical:
`1b81b141ecf1f0070e3ca275c507e81d93bb9f2246cb3526ba293556aae1f5ab`.

Human `atomic-private-identity` choice and actual
`approve_posix_atomic_architecture=true`, `approve_posix_atomic_verification=true`,
then `approve_written_posix_amendment=true` followed **spec** SHA256
`e7fdf6c14ccd0a493c493758643e6601c99929f2def0846ed474f2ab530c80ed`.
Planning only, not new-plan/execution approval. Supplied clean `fix/87-cowork-1111`:
`C:\Users\urruegg\source\urruegg_microsoft\frontier-envisioning-wt-87`,
HEAD `bc51d74af6dc2be0cfaa66951b1916c90eafd7bc`; C2 source is `ea2aad43dd48e9ce6d24376b848fe66d27e7e735`.
Git state is supplied. Real public #87/Draft #96 were read, not local-source proof.
DoR links issue/idea/spec/plan/sprint/owner/acceptance. **Not Ready:** exact-plan
approval, fingerprint/docs validation and readiness pending; no label change.
Human selected **owner-prepared-ci**, then Option 2: keep the repository PUBLIC
with reported applicable document-sharing clearance, subject to Caldova-only/no
other customer references. Actual statement:

> we got the applicable document sharing for the repo as long as we keep it caldova targeted. no other customer references should be part of it. Customer specific parts are living in the Coworks related tenant.

This is human-reported clearance, not independent document verification or a
classification change. Genuine customer parts stay in the Cowork-related tenant.
Raw internal acceptance reports/real customer content never enter Git or PR attachments.
Actual `approve_scoped_ci_branch_push=true` permits ONLY normal NONFORCE
`fix/87-cowork-1111` → existing Draft #96, AFTER this exact applicable written
plan is approved and neutrality/source checks pass. Approval remains **PENDING**.
Local first; future automatic native CI RED/GREEN may use that scoped push;
no planner push, force, tags, merge, release, deploy, manual dispatch, settings
or protected labels. Permission does not prove CI prepared or native RED executed.
Parent supplies fresh read-only API evidence: #8 controls merged at `5056`,
ruleset `28252822` Active, no bypass, required PR/0 formal approvals,
Actions L1/L2/IaC with strict freshness and force/deletion protection; main
protected TRUE at the same `5056`. No new check by this writer; no #8 blocker.
Stale guidance and historical rows remain unchanged; no hook edit.

## 2. Testable acceptance

| ID | Required outcome |
|---|---|
| P12-01 | Ordinary directory substitution is RED against the current POSIX helper, then refused without foreign writes/adoption. |
| P12-02 | Certified complete private branches, including missing ancestors, publish by native atomic no-replace; published identity equals the previously held private identity; no post-publication branch writes. |
| P12-03 | Existing-parent standalone normalized/report targets preserve exclusive handle-relative creation, exact names/content and safe partial-output semantics. |
| P12-04 | Projection/certification/capability/same-filesystem errors return 2 before final mutation; atomic collisions preserve foreign directories/files. No fallback or private-path disclosure. |
| P12-05 | Later failure retains safe published units; verification and every handle cleanup must succeed before any success receipt; no destination deletion/cleanup guessing. |
| P12-06 | Both POSIX and Windows fault boundaries are exercised; privacy/financial/Windows assertions retained; actual final-head Linux execution is a separate required gate, never a model-only pass. |

## 3. Boundaries, files and commands

**Architecture:** trusted certified units, held IDs, libc `renameat2/RENAME_NOREPLACE`.
**Tech stack:** Python 3.11+ stdlib `ctypes`/`os`/`pathlib`/`unittest`; no package.

Future files: `plugin/skills/frontier-blueprint/scripts/build_with_identity.py`
(new class, directory guard, dispatcher); `tests/unit/test_value_customer_privacy.py`
(author-owned C2 `CustomerPublication` class only: append AND edit existing tests/
fault hooks, as approved section 12 and the human's same-task clarification allow).
“Appended C2” identifies ownership, not append-only. C1 `CustomerQuestions`,
other files and finance/privacy/Windows assertions remain untouched/unweakened.

History producer SHA256 unchanged: `0a1bbd6db47b537d182357463200a753bed8fc51881bd0790f76ad1072ab9429`.
No new packaged file/script or schema/version change: `frontier-blueprint/1.0`, already
bumped unreleased 1.11.1; stop if released. Parent corrects preservation/pin and
two fixtures after C2 SPEC then QUALITY. Eight-line inverse, snapshot of 19
original files (including kit/examples) and finance/raster history stay immutable; no waiver.

Trust excludes competing private-root writers, including same UID; mode is not proof.
No public staging/input relocation, forever-rename guarantee, formats/FinOps/D3–D11 extras.
First missing ancestor forms one complete branch; normalized/report targets
under it join the branch. Existing-parent targets remain standalone O_EXCL units.
First-occurrence unit order is retained; a later error keeps safe earlier units.

Use these shell-local settings, never persistent configuration or installation:

```powershell
Set-Location 'C:\Users\urruegg\source\urruegg_microsoft\frontier-envisioning-wt-87'
if (Test-Path Env:PYTHONHOME) { Remove-Item Env:PYTHONHOME }
$env:PATH = 'C:\Users\urruegg\source\urruegg_microsoft\frontier-envisioning\.venv\Scripts;' + $env:PATH
$env:PYTHONUTF8 = '1'
python --version
```

Expected Python 3.11.9. Linux production support additionally requires readable
`/proc/self/fdinfo` mount IDs, alongside native no-replace capability and same FS;
absent/unsupported capability fails explicitly. No guessed API/syscall/NFS fallback.
`/dev/shm` is only a possible cross-FS test fixture, NEVER a production requirement.
Checkboxes: 2–5 minutes except command waits. Actual RED before production;
complete hooks/local GREEN before fixed candidate, native GREEN before acceptance.
Qualified test-only RED commits are allowed; no isolated refusal product or fabricated run.

## 4. Task 1 — expose the actual create/adopt defect

**Test:** `tests/unit/test_value_customer_privacy.py`, `CustomerPublication`.
- [ ] Append this model regression; symbolic flags are not Linux proof.

```python
    def test_posix_creation_adoption_model_never_writes_foreign_directory(self):
        import os
        import stat
        from types import SimpleNamespace
        out = (self.root / "model-export").absolute()
        p = self.wrapper.CustomerDirectoryProtection.__new__(
            self.wrapper.CustomerDirectoryProtection)
        p.windows, p.files = False, {}
        p.directories = {path: (i, (1, i))
                         for i, path in enumerate(reversed(out.parents), 100)}
        def info(ino, directory=True):
            return SimpleNamespace(st_dev=1, st_ino=ino,
                                   st_mode=stat.S_IFDIR if directory else stat.S_IFREG)
        infos = {fd: info(fd) for fd, _ in p.directories.values()}
        entries = {}
        for path, (fd, _) in p.directories.items():
            parent = None if path.parent == path else p.directories[path.parent][0]
            entries[parent, str(path) if parent is None else path.name] = infos[fd]
        foreign_writes = []
        directory_flag = getattr(os, "O_DIRECTORY", 1 << 24)
        def opened(name, flags, *args, dir_fd=None, **kwargs):
            if flags & directory_flag:
                if (dir_fd, name) not in entries:
                    raise FileNotFoundError()
                infos[50] = entries[dir_fd, name]
                return 50
            foreign_writes.append(name)
            infos[51] = entries[dir_fd, name] = info(4, False)
            return 51
        def made(name, *args, dir_fd=None, **kwargs):
            entries[dir_fd, name] = info(13)  # Helper's newly created inode.
            entries[dir_fd, name] = info(3)   # Ordinary foreign replacement.
        class Stream(io.BytesIO):
            def fileno(self):
                return 51
        with mock.patch.multiple(os, O_DIRECTORY=directory_flag,
                                 O_NOFOLLOW=getattr(os, "O_NOFOLLOW", 1 << 25), create=True), \
                mock.patch.object(os, "open", opened), mock.patch.object(os, "mkdir", made), \
                mock.patch.object(os, "fstat", side_effect=lambda fd: infos[fd]), \
                mock.patch.object(os, "stat", side_effect=lambda name, dir_fd=None, **kw:
                                  entries[dir_fd, name]), \
                mock.patch.object(os, "fdopen", return_value=Stream()), \
                mock.patch.object(os, "close"):
            try:
                p.directory(out, create=True, new=True)
                p.write(out / "Caldova.html", b"certified Caldova")
                p.verify()
            except OSError as error:
                self.assertEqual(str(error),
                                 "POSIX public directories require prepared atomic publication")
                self.assertNotIn(out, p.directories)
                self.assertEqual(p.files, {})
        self.assertEqual(foreign_writes, [], "MODEL: never adopt inode 3 as owned")
```

Source recheck: capability/support-set guards are only in `__init__`; `__new__`
intentionally bypasses them for the Windows-hosted API MODEL. All required instance
fields are `windows=False`, `directories` and `files`; native Windows fields are unused.
No support-set patch is needed here. Actual `_directory`/`directory`/`write`/`verify`
run: missing entry → mkdir inode 13 → ordinary replacement inode 3 → no-follow open
adopts 3 → file write and verification accept it. Only the planned explicit guard
may be caught; unrelated OSError fails assertions, AttributeError propagates as error.

Parent-supplied MODEL validation of draft snapshot SHA256
`825932fe762fab1a6ca86a69bcb40d5f56449f11792f7f68c17b117db250d7ba`:
**1 assertion failure, 0 errors, 0.077s**, `['Caldova.html'] != []`; shell exit 0
means EXPECTED RED verified, not unit PASS or Linux. Raw local report:
`vcp-posix-plan-model-validation.txt`. Source/test files unchanged. Corrected
narrow-error prototype needs the same in-memory RED rerun before final fingerprint.

- [ ] Run `python -B -m unittest tests.unit.test_value_customer_privacy.CustomerPublication.test_posix_creation_adoption_model_never_writes_foreign_directory -v`.
  Expected RED on current helper: `['Caldova.html'] != []`, not an import error.
- [ ] On the approved Linux runtime, also append/run the real syscall regression:

```python
    @unittest.skipUnless(sys.platform == "linux", "native Linux gate")
    def test_posix_public_mkdir_substitution_native(self):
        import os
        out, foreign = self.root / "native-old-root", self.root / "native-foreign"
        foreign.mkdir()
        (foreign / "foreign.txt").write_bytes(b"preserve Caldova foreign bytes")
        before, swapped = self.external_state(foreign), []
        real_mkdir = os.mkdir
        def made(name, *args, **kwargs):
            result = real_mkdir(name, *args, **kwargs)
            if name == out.name and kwargs.get("dir_fd") is not None:
                out.rename(self.root / "native-old-owned")
                foreign.rename(out)  # Ordinary directory, NOT a symlink.
                swapped.append(True)
            return result
        supported = set(os.supports_dir_fd) | {made}
        with self.wrapper.CustomerDirectoryProtection() as p, \
                mock.patch.object(os, "mkdir", made), \
                mock.patch.object(os, "supports_dir_fd", supported):
            try:
                p.directory(out, create=True, new=True)
                p.write(out / "Caldova.html", b"certified Caldova")
                p.verify()
            except OSError as error:
                self.assertEqual(str(error),
                                 "POSIX public directories require prepared atomic publication")
                self.assertFalse(swapped)
                self.assertFalse(out.exists())
            else:
                self.assertEqual(swapped, [True], "current native helper must reach substitution")
        self.assertEqual(self.external_state(out if swapped else foreign), before)
```

Run `python -B -m unittest tests.unit.test_value_customer_privacy.CustomerPublication.test_posix_public_mkdir_substitution_native -v`.
Expected current-helper RED: foreign `Caldova.html`; Windows skip/MODEL is not Linux RED.
Native RED is NOT RUN: exact-plan approval/CI preparation still gate execution;
scoped Caldova-only source push is conditionally authorised, not missing consent.
Capture actual Linux RED before Task 3 production edits, using the handoff below.
Post-fix direct `directory(create=True)` can GREEN through explicit old-API refusal;
that is not customer-publisher proof. Task 2 positive transfer/grouping AND Task 5
full customer CLI/kit/ZIP/normalized/report success are mandatory.

### Conditional automatic CI handoff — local first, never planner push

- [ ] Parent records human approval of this exact plan SHA, confirms the
  reported clearance's Caldova-only scope, and verifies origin targets
  `urruegg/frontier-envisioning` without exposing credentials. Audit the outgoing
  tree AND commit range: no raw reports, real customer references/content,
  private inputs or unrelated unapproved changes. Genuine customer data stays tenant-side.
- [ ] Commit ONLY Task 1's tests against the unchanged helper as a qualified
  test-first RED checkpoint. Source/document/neutrality gates and normal hooks
  must pass; the deliberately failing regression is not product GREEN:

```powershell
python tools\dev.py docs --strict
python tools\dev.py precommit
git diff --check
git diff --exit-code bc51d74af6dc2be0cfaa66951b1916c90eafd7bc -- plugin\skills\frontier-blueprint\scripts\build_with_identity.py
git add -- tests\unit\test_value_customer_privacy.py
git commit -m "test: expose ordinary POSIX directory adoption" -m "Refs #87, #96" -m "Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"
```

Expected source diff exit 0; docs/L0/neutrality pass. Model/native regression
failure is expected and explicitly qualified; other failures are not waived.
- [ ] Parent read-only checks the existing Draft PR and normal fast-forward:

```powershell
gh pr view 96 --repo urruegg/frontier-envisioning --json number,state,isDraft,headRefName,baseRefName
git branch --show-current
git fetch origin fix/87-cowork-1111
git merge-base --is-ancestor FETCH_HEAD HEAD
git diff --name-status FETCH_HEAD..HEAD
git status --short
git rev-parse HEAD
```

Expected #96 OPEN/Draft, head `fix/87-cowork-1111`, base `main`; current branch
matches, ancestry exit 0, clean status after commit. Recheck the outgoing files
against clearance/approval. Record the exact source SHA, not an inferred CI pass.
- [ ] Only after the applicable approval and checks, the parent/eligible
  same C2 continuation may perform this normal NONFORCE branch-only push:

```powershell
git push --no-follow-tags origin fix/87-cowork-1111:fix/87-cowork-1111
```

Only the existing branch/Draft #96 is updated; automatic CI runs. No tag following,
force, alternate ref, settings/dispatch/bypass; rejection means stop. Planner
performs none of these commands. Require actual Linux regression output on
that unfixed source: expected named assertion failures are RED, not unit PASS,
full L1 or readiness. If CI never reaches them, record NOT RUN and stop.
- [ ] After Tasks 2–5, revalidate docs/L0/neutrality, immutable hashes and the
  complete fixed candidate, then reuse the same scoped push for automatic GREEN.
  The `bc51d74` unchanged-wrapper diff applies only to RED, not the intended fix.
  CI-only GREEN necessarily follows a fixed-source candidate commit/push:
  candidate native results are PENDING, never a claimed GREEN implementation.
  Exact-plan approval must cover this explicit sequence; if native GREEN is
  required before even a candidate commit, obtain an approved local Linux
  runtime instead. No artifact-upload or dispatch workaround is authorised.

## 5. Task 2 — test native transfer, grouping and capability first

**Test:** same C2 region.
- [ ] Append these native tests; Task 3 defines the named new interface.
- [ ] Use the same conditional test-only commit/push checks to observe their
  native RED before adding the class. Missing-interface RED is distinct from
  Task 1's actual adoption RED; Windows/Linux-test skips prove neither.

```python
    def _posix_job(self, p, out, plan):
        private = self.root / (out.name + "-trusted-private")
        private.mkdir(mode=0o700)
        return self.wrapper.CustomerPosixPublication(p, private, plan, out, lambda: None)

    @unittest.skipUnless(sys.platform == "linux", "native Linux gate")
    def test_posix_atomic_conflict_and_held_identity_substitution(self):
        for point in ("before", "after"):
            with self.subTest(point=point), self.wrapper.CustomerDirectoryProtection() as p:
                out = self.root / ("atomic-" + point)
                job = self._posix_job(p, out, [(out / "Caldova.html", b"certified Caldova")])
                job.prepare()
                held = p.directories[job.branches[out]][1]
                real_move, attacked = job._move, []
                def move(source_fd, source, target_fd, target):
                    if target == out.name:
                        if point == "after":
                            real_move(source_fd, source, target_fd, target)
                            out.rename(self.root / ("owned-" + point))
                        out.mkdir()
                        (out / "foreign.txt").write_bytes(b"preserve foreign bytes")
                        attacked.append(True)
                        if point == "after":
                            return
                    return real_move(source_fd, source, target_fd, target)
                with mock.patch.object(job, "_move", move), self.assertRaises(OSError) as error:
                    job.publish()
                self.assertTrue(attacked)
                if point == "before":
                    import errno
                    self.assertEqual(error.exception.errno, errno.EEXIST)  # Actual libc/kernel conflict.
                else:
                    moved = (self.root / ("owned-" + point)).stat()
                    self.assertEqual((moved.st_dev, moved.st_ino), held)
                    self.assertEqual(p.directories[out][1], held, "no adopted public snapshot")
                self.assertEqual(self.external_state(out), {"foreign.txt": b"preserve foreign bytes"})

    @unittest.skipUnless(sys.platform == "linux", "native Linux gate")
    def test_posix_missing_ancestors_group_and_standalone_bytes(self):
        missing = self.root / "missing"
        out, normalized, report = missing / "deep/out", missing / "normalized.json", self.root / "report.json"
        plan = [(out / "Caldova.html", b"certified HTML\n"),
                (normalized, b'{"schema":"frontier-blueprint/1.0"}\n'), (report, b'{"status":"ok"}\n')]
        with self.wrapper.CustomerDirectoryProtection() as p:
            job = self._posix_job(p, out, plan)
            job.prepare()
            self.assertEqual(set(job.branches), {missing})
            held = p.directories[job.branches[missing]][1]
            real_write = p.write
            def write(path, content):
                self.assertFalse(Path(path).is_relative_to(missing), "no writes into published branches")
                return real_write(path, content)
            with mock.patch.object(p, "write", write):
                job.publish()
            p.verify()
            self.assertEqual(p.directories[missing][1], held)
        for path, content in plan:
            self.assertEqual(path.read_bytes(), content)

    @unittest.skipUnless(sys.platform == "linux", "native Linux gate")
    def test_posix_cross_filesystem_native_refuses_before_publication(self):
        import os
        base = os.environ.get("FRONTIER_TEST_CROSSFS_ROOT", "/dev/shm")  # Test harness only.
        try:
            fixture = tempfile.TemporaryDirectory(dir=base)
        except OSError:
            self.skipTest("NOT RUN: provide an actual writable distinct Linux filesystem fixture")
        with fixture as directory:
            if os.stat(directory).st_dev == os.stat(tempfile.gettempdir()).st_dev:
                self.skipTest("NOT RUN: fixture is not distinct; supply an actual alternative filesystem")
            out = Path(directory) / "Caldova-export"
            self.assert_refused(out, call(self.wrapper, self.args(out, "--no-identity")))

    @unittest.skipUnless(sys.platform == "linux", "native Linux gate")
    def test_posix_missing_symbol_and_native_probe_errors_refuse(self):
        import ctypes
        import errno
        from types import SimpleNamespace
        out = self.root / "missing-symbol"
        with mock.patch.object(ctypes, "CDLL", return_value=SimpleNamespace()):
            self.assert_refused(out, call(self.wrapper, self.args(out, "--no-identity")))
        for number in (errno.ENOSYS, errno.EOPNOTSUPP, errno.EINVAL, errno.EACCES):
            out = self.root / ("probe-error-" + str(number))
            with mock.patch.object(self.wrapper.CustomerPosixPublication, "_probe",
                                   side_effect=OSError(number, "VCP_PRIVATE_SENTINEL")):
                self.assert_refused(out, call(self.wrapper, self.args(out, "--no-identity")))
```

- [ ] Run the four tests; expected missing-interface or unsafe-success RED:

```text
python -B -m unittest tests.unit.test_value_customer_privacy.CustomerPublication.test_posix_atomic_conflict_and_held_identity_substitution tests.unit.test_value_customer_privacy.CustomerPublication.test_posix_missing_ancestors_group_and_standalone_bytes tests.unit.test_value_customer_privacy.CustomerPublication.test_posix_cross_filesystem_native_refuses_before_publication tests.unit.test_value_customer_privacy.CustomerPublication.test_posix_missing_symbol_and_native_probe_errors_refuse -v
```
- [ ] Add the mount-identity/unsafe-private-mode assertions before Task 3 code:

```python
    @unittest.skipUnless(sys.platform == "linux", "native Linux gate")
    def test_posix_mount_identity_and_untrusted_private_mode_refuse(self):
        for kind in ("mount", "private-mode"):
            out = self.root / ("preflight-" + kind)
            with self.subTest(kind=kind), self.wrapper.CustomerDirectoryProtection() as p:
                if kind == "private-mode":
                    private = self.root / "unsafe-private"
                    private.mkdir()
                    private.chmod(0o777)
                    with self.assertRaises(OSError):
                        self.wrapper.CustomerPosixPublication(p, private, [], out, lambda: None)
                else:
                    job = self._posix_job(p, out, [(out / "Caldova.html", b"certified")])
                    with mock.patch.object(job, "_filesystem", side_effect=[(1, 1), (1, 2)]), \
                            self.assertRaises(OSError):
                        job.prepare()
                self.assertFalse(out.exists())
```

Run `python -B -m unittest tests.unit.test_value_customer_privacy.CustomerPublication.test_posix_mount_identity_and_untrusted_private_mode_refuse -v`.
Expected missing-interface RED; mount mismatch is injected, cross-FS uses actual
publisher execution. `FRONTIER_TEST_CROSSFS_ROOT` selects a real alternative test
fixture, not production configuration. Missing/same-FS fixture reports explicit
NOT RUN: the required cross-FS gate remains open until actual alternative execution.
Native capability/procfs/permission failures in publisher tests are never skipped.

## 6. Task 3 — minimal private preparation and native publisher

**File:** `plugin/skills/frontier-blueprint/scripts/build_with_identity.py`,
after `CustomerDirectoryProtection`; add `import errno`. Windows helpers stay intact.
- [ ] Stop before production edits unless actual native current-helper RED,
  exact-plan approval and the scoped sharing/source-check readiness are recorded.
- [ ] Add constructor/`_move`/`_private_dir`.
- [ ] Add `_anchor`/`prepare`.
- [ ] Add `_filesystem`.
- [ ] Add `_probe`.
- [ ] Add `publish`. Complete bounded production diff:

```python
class CustomerPosixPublication:
    def __init__(self, protection, private_work, plan, out, touching):
        import ctypes
        if protection.windows or sys.platform != "linux":
            raise OSError("Native atomic customer publication is unavailable")
        self.p, self.touching = protection, touching
        self.private = Path(os.path.abspath(private_work))
        self.out = Path(os.path.abspath(out))
        self.plan = [(Path(os.path.abspath(path)), content) for path, content in plan]
        self.stage = self.private / "publication"
        self.branches, self.units = {}, []
        self.sealed = self.published = False
        private_fd = self.p.directory(self.private)
        info = os.fstat(private_fd)
        if info.st_uid != os.geteuid() or info.st_mode & 0o077:
            raise OSError("Trusted private customer storage is unavailable")
        try:
            self.libc = ctypes.CDLL(None, use_errno=True)
            self.rename = self.libc.renameat2
        except (AttributeError, OSError):
            raise OSError("Native atomic customer publication is unavailable") from None
        self.ctypes = ctypes
        self.rename.argtypes = [ctypes.c_int, ctypes.c_char_p, ctypes.c_int,
                                ctypes.c_char_p, ctypes.c_uint]
        self.rename.restype = ctypes.c_int

    def _move(self, source_fd, source, target_fd, target):
        self.ctypes.set_errno(0)
        if self.rename(source_fd, os.fsencode(source), target_fd, os.fsencode(target), 1) != 0:
            number = self.ctypes.get_errno() or errno.EIO
            raise OSError(number, "Native atomic customer publication failed")

    def _private_dir(self, path, mode=0o777):
        if self.sealed or not path.is_relative_to(self.stage):
            raise ValueError("Private export preparation is closed")
        parent_fd = self.p.directories[path.parent][0]
        os.mkdir(path.name, mode, dir_fd=parent_fd)
        self.p.directory(path)  # Trusted private namespace, NOT a public adoption.

    def _anchor(self, target):
        parent = target.parent
        for current in reversed((parent, *parent.parents)):
            if current == self.out:
                try:
                    os.stat(current.name, dir_fd=self.p.directories[current.parent][0],
                            follow_symlinks=False)
                except FileNotFoundError:
                    return current
                raise ValueError("Customer output must remain unused")
            try:
                self.p.directory(current)
            except FileNotFoundError:
                return current  # First missing ancestor becomes the whole export unit.
        return None

    def prepare(self):
        if self.sealed:
            raise ValueError("Private export already prepared")
        targets = {path for path, _ in self.plan}
        if len(targets) != len(self.plan) or any(
                parent in targets for path in targets for parent in path.parents):
            raise ValueError("Customer output paths conflict")
        grouped = {}
        for path, content in self.plan:
            anchor = self._anchor(path)
            if anchor is None:
                self.units.append(("file", path, content))
            else:
                if anchor not in grouped:
                    grouped[anchor] = []
                    self.units.append(("branch", anchor, None))
                grouped[anchor].append((path, content))
        self._private_dir(self.stage, 0o700)
        for index, (anchor, entries) in enumerate(grouped.items()):
            source = self.stage / f"branch-{index:03}"
            self._private_dir(source)
            self.branches[anchor] = source
            for path, content in entries:
                target = source / path.relative_to(anchor)
                directory = source
                for name in target.relative_to(source).parts[:-1]:
                    directory /= name
                    if directory not in self.p.directories:
                        self._private_dir(directory)
                self.p.write(target, content)
        stage_fd = self.p.directories[self.stage][0]
        filesystem = self._filesystem(stage_fd)
        for _, target, _ in self.units:
            if self._filesystem(self.p.directories[target.parent][0]) != filesystem:
                raise OSError(errno.EXDEV, "Customer export requires the same filesystem")
        self._probe(stage_fd)
        self.p.verify()
        self.sealed = True

    def _filesystem(self, fd):
        try:
            text = Path(f"/proc/self/fdinfo/{fd}").read_text(encoding="ascii")
            values = [line.split(":", 1)[1].strip() for line in text.splitlines()
                      if line.startswith("mnt_id:")]
            if len(values) != 1 or not values[0].isdecimal() or int(values[0]) <= 0:
                raise ValueError("Incomplete native mount identity")
            return os.fstat(fd).st_dev, int(values[0])
        except (OSError, ValueError, UnicodeError):
            raise OSError("Native filesystem identity is unavailable") from None

    def _probe(self, fd):
        os.mkdir("probe-a", 0o700, dir_fd=fd)
        os.mkdir("probe-b", 0o700, dir_fd=fd)
        try:
            self._move(fd, "probe-a", fd, "probe-b")
        except FileExistsError:
            pass  # The ONLY expected native collision; permission/support errors propagate.
        else:
            raise OSError("Native no-replace semantics are unavailable")
        self._move(fd, "probe-a", fd, "probe-c")  # Also require a real successful native transfer.

    def publish(self):
        if not self.sealed or self.published:
            raise ValueError("Customer export is not publishable")
        self.published = True
        for kind, target, content in self.units:
            self.p.verify()
            if kind == "file":
                self.touching()  # Failed writes can leave a safe partial certified file.
                self.p.write(target, content)
            else:
                source = self.branches[target]
                self._move(self.p.directories[self.stage][0], source.name,
                           self.p.directories[target.parent][0], target.name)
                self.touching()  # A whole certified branch is now public.
                for cache in (self.p.directories, self.p.files):
                    moved = {}
                    for old, value in list(cache.items()):
                        if old.is_relative_to(source):
                            moved[target / old.relative_to(source)] = value
                            del cache[old]
                    cache.update(moved)  # Same held FDs/identities; NEVER a new public open.
            self.p.verify()
```

Flag `1`, no syscall number; Linux support requires procfs mount IDs to exclude
bind-mount EXDEV. Missing `/proc` fails as an additional platform capability constraint.
Private same-filesystem probe; certified `plan` only, no tree copy/public cleanup.
- [ ] Rerun Task 2's conflict/group/mount selectors: expected GREEN with native
  `EEXIST`, held identity and exact bytes. CLI tests remain RED until dispatch.

## 7. Task 4 — integrate without changing Windows

**File:** same wrapper.
- [ ] In `directory`, replace the whole `if touching` through `_directory` block:

```python
                if not self.windows:
                    raise OSError("POSIX public directories require prepared atomic publication")
                if touching:
                    touching()
                current.mkdir()
                handle, identity = self._directory(current)
```

Private uses trusted handles/`create=False`.
- [ ] Keep current pin/create/write loop under `if protection.windows:`, unchanged:

```python
            else:
                publisher = CustomerPosixPublication(protection, private_work, plan, out, touching)
                publisher.prepare()
                publisher.publish()
            protection.verify()
```

Retain error translation/receipt after exit, all pre-dispatch checks and every
close; directory/stream/FD errors propagate without success fallback.

- [ ] Run both Task 1 selectors and all five Task 2 native selectors.
  Conditional on the approved CI handoff: expected model and native GREEN;
  Windows skips and test-fixture NOT RUN are separately
  recorded. Missing symbol/probe/cross-FS now return 2, stdout empty, no targets.
- [ ] Run Windows controls; expected three passes, unchanged native assertions:

```text
python -B -m unittest tests.unit.test_value_customer_privacy.CustomerPublication.test_native_pin_and_cleanup_failures_never_issue_a_success_receipt tests.unit.test_value_customer_privacy.CustomerPublication.test_directory_creation_boundary_reparse_is_refused_without_foreign_writes tests.unit.test_value_customer_privacy.CustomerPublication.test_live_windows_directory_pin_denies_write_and_delete_access -v
```
- [ ] **Do not commit here.** These are component checks, not integrated GREEN:
  old native fault hooks can still fail. Complete tightly coupled Task 5 and all
  required local publisher tests before any fixed-source candidate commit.
  Native GREEN remains pending until approved automatic CI executes that candidate.

## 8. Task 5 — repair the old fault boundaries, not their guarantees

**Test:** same C2 region; old `Path.open` 570–583 / `Path.mkdir` 940–949,
1144–1158 hooks miss Linux calls.
- [ ] Append this matrix; failure hooks reach real `os.open` or native transfer:

```python
    def _posix_fault_matrix(self, kinds):
        import os
        for kind in kinds:
            with self.subTest(posix_fault=kind):
                parent = self.root / ("fault-parent-" + kind)
                parent.mkdir()
                out, foreign = parent / "Caldova-export", self.root / ("foreign-" + kind)
                foreign.mkdir()
                (foreign / "foreign.txt").write_bytes(b"preserve foreign bytes")
                before = self.external_state(foreign)
                args = self.args(out, "--no-identity")
                for flag, name in (("--save-normalized", "normalized.json"), ("--report", "report.json")):
                    args[args.index(flag) + 1] = parent / name
                real_move = self.wrapper.CustomerPosixPublication._move
                real_write = self.wrapper.CustomerDirectoryProtection.write
                real_close = self.wrapper.CustomerDirectoryProtection._close
                real_unlink, real_open = Path.unlink, os.open
                fired, writing = [], []
                def swap():
                    parent.rename(self.root / ("owned-parent-" + kind))
                    self.directory_link(parent, foreign)
                    fired.append(kind)
                def move(job, source_fd, source, target_fd, target):
                    if target == out.name and kind == "ancestor-before":
                        swap()
                    result = real_move(job, source_fd, source, target_fd, target)
                    if target == out.name and kind == "ancestor-after":
                        swap()
                    return result
                def write(p, path, content):
                    writing[:] = [Path(path)]
                    try:
                        return real_write(p, path, content)
                    finally:
                        writing.clear()
                def opened(name, flags, *args, **kwargs):
                    if not (writing and flags & os.O_CREAT and kwargs.get("dir_fd") is not None):
                        return real_open(name, flags, *args, **kwargs)
                    path = writing[0]
                    if kind == "first-write" and path.name.endswith(".html") and not fired:
                        fired.append(kind)  # Actual private export O_EXCL write boundary.
                        raise OSError("VCP_PRIVATE_SENTINEL")
                    if kind in ("normalized", "report") and path == parent / (kind + ".json") and not fired:
                        swap()  # Actual exclusive standalone FD-relative creation boundary.
                    if kind == "other-writer" and path == parent / "normalized.json":
                        html = out / "Caldova - Frontier Company Blueprint.html"
                        real_unlink(html)  # Other writer, NOT publisher cleanup.
                        html.write_bytes(b"unrelated replacement bytes")
                        fired.append(kind)
                        raise OSError("VCP_PRIVATE_SENTINEL")
                    return real_open(name, flags, *args, **kwargs)
                def close(p, fd):
                    result = real_close(p, fd)
                    if kind == "close" and not fired:
                        fired.append(kind)  # Real handle closed; reported cleanup failed.
                        raise OSError("VCP_PRIVATE_SENTINEL")
                    return result
                supported = set(os.supports_dir_fd) | {opened}
                with mock.patch.object(os, "open", opened), \
                        mock.patch.object(os, "supports_dir_fd", supported), \
                        mock.patch.object(self.wrapper.CustomerPosixPublication, "_move", move), \
                        mock.patch.object(self.wrapper.CustomerDirectoryProtection, "write", write), \
                        mock.patch.object(self.wrapper.CustomerDirectoryProtection, "_close", close), \
                        mock.patch.object(Path, "unlink", side_effect=AssertionError("public cleanup")) as unlink, \
                        mock.patch.object(Path, "rmdir", side_effect=AssertionError("public cleanup")) as rmdir:
                    code, stdout, stderr = call(self.wrapper, args)
                self.assertTrue(fired, "the real POSIX publication boundary must run")
                self.assertEqual(code, 2, (stdout, stderr))
                self.assertEqual(stdout, "")
                self.assert_no_tokens(stderr)
                self.assertEqual(self.source.read_bytes(), self.before)
                self.assertEqual(self.external_state(foreign), before)
                unlink.assert_not_called()
                rmdir.assert_not_called()
                if kind == "first-write":
                    self.assertFalse(out.exists(), "private assembly failure precedes public mutation")
                    self.assertFalse((parent / "normalized.json").exists())
                    self.assertFalse((parent / "report.json").exists())
                elif kind == "other-writer":
                    self.assertEqual((out / "Caldova - Frontier Company Blueprint.html").read_bytes(),
                                     b"unrelated replacement bytes")
                    self.assertFalse((parent / "normalized.json").exists())
                elif kind.startswith("ancestor") or kind in ("normalized", "report"):
                    safe = self.root / ("owned-parent-" + kind) / out.name
                    self.assertTrue(list(safe.glob("*.html")), "retain the safely published branch")
                else:
                    self.assertTrue(list(out.glob("*.html")), "cleanup failure retains safe output")
```

- [ ] Insert each labelled branch at its named existing method's start;
  original Windows body/assertions remain:

```python
        # test_publication_io_failure_never_deletes_or_certifies_partial_targets
        if sys.platform == "linux":
            return self._posix_fault_matrix(("first-write", "other-writer"))
        # test_substituted_destination_ancestors_refuse_at_publication_boundaries
        if sys.platform == "linux":
            return self._posix_fault_matrix(("ancestor-before", "ancestor-after"))
        # test_last_check_to_file_open_swap_cannot_publish_into_foreign_directory
        if sys.platform == "linux":
            return self._posix_fault_matrix(("ancestor-before", "normalized", "report"))
        # test_directory_creation_boundary_reparse_is_refused_without_foreign_writes
        if sys.platform == "linux":
            return self._posix_fault_matrix(("ancestor-after",))
```

- [ ] Add this independent close/partial-publication selector:

```python
    @unittest.skipUnless(sys.platform == "linux", "native Linux gate")
    def test_posix_safe_partial_publication_and_cleanup_failure(self):
        self._posix_fault_matrix(("other-writer", "close"))
```

- [ ] In `test_private_staging_path_spellings_refuse_before_first_public_mkdir`,
  replace its patch context with:

```python
                with mock.patch.object(self.wrapper, "run", side_effect=contaminate), \
                        mock.patch.object(Path, "mkdir", mkdir), \
                        mock.patch.object(self.wrapper.CustomerPosixPublication, "prepare",
                                          side_effect=AssertionError("uncertified publication")):
                    result = call(self.wrapper, self.args(out, "--no-identity"))
```

- [ ] In `test_private_staging_paths_in_real_zip_and_receipt_refuse`, use:

```python
                with mock.patch.object(self.wrapper, "build_identity", side_effect=contaminate), \
                        mock.patch.object(Path, "mkdir", mkdir), \
                        mock.patch.object(self.wrapper.CustomerPosixPublication, "prepare",
                                          side_effect=AssertionError("uncertified publication")):
                    result = call(self.wrapper, self.args(out))
```

Keep real-producer/privacy assertions; spy forbids uncertified POSIX publisher entry.
- [ ] Run these exact selectors before/after adaptations:

```text
python -B -m unittest tests.unit.test_value_customer_privacy.CustomerPublication.test_publication_io_failure_never_deletes_or_certifies_partial_targets tests.unit.test_value_customer_privacy.CustomerPublication.test_substituted_destination_ancestors_refuse_at_publication_boundaries tests.unit.test_value_customer_privacy.CustomerPublication.test_last_check_to_file_open_swap_cannot_publish_into_foreign_directory tests.unit.test_value_customer_privacy.CustomerPublication.test_directory_creation_boundary_reparse_is_refused_without_foreign_writes tests.unit.test_value_customer_privacy.CustomerPublication.test_posix_safe_partial_publication_and_cleanup_failure -v
```

RED: empty attack/replaced or unsafe success. GREEN: seven cases fire, exit 2/
no stdout, no foreign writes/deletion; safe partials kept, private failure no root.
- [ ] Run `python -B -m unittest tests.unit.test_value_customer_privacy -v`
  on both runtimes: privacy/finance/C1/C2 and kit/ZIP/repeated bytes pass;
  actual platform skips listed, no Linux capability/permission skip. A missing
  cross-FS fixture is NOT RUN, not permission to declare integrated GREEN.
- [ ] Require actual full-customer positive success, not only the old-API guard:

```text
python -B -m unittest tests.unit.test_value_customer_privacy.CustomerPublication.test_real_seed_and_apply_project_customer_before_derivation_and_repeat tests.unit.test_value_customer_privacy.CustomerPublication.test_explicit_actual_config_palette_brand_are_projected_without_source_mutation -v
```

Expected genuine Linux success with complete safe kit/ZIP and caller filenames/
normalized/report bytes; repeat assertions retained. Windows proof remains separate.
- [ ] After Task 1 actual native RED, all Tasks 2–5 code and portable I/O hooks
  integrated, and all runnable local tests GREEN, make the FIRST paired
  fixed-source verification-candidate commit in the same C2 continuation.
  Linux-only tests/fixture are explicitly PENDING until scoped automatic CI:
  no skipped/not-run native case is an accepted GREEN checkpoint.

```powershell
git add -- plugin\skills\frontier-blueprint\scripts\build_with_identity.py tests\unit\test_value_customer_privacy.py
git commit -m "fix: publish certified POSIX branches atomically" -m "Refs #87, #96" -m "Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"
```

Normal hooks, then ONLY the conditional branch push above. C2 does not own
generated outputs or PR attachments. Parent-owned generation remains governed
by the original plan: use the sanctioned package tool for required installer
inventory synchronisation, never a manual edit or a bump to evade a failure.
This candidate is not accepted implementation GREEN until
required native/Windows tests, complete hooks and actual cross-FS fixture pass.
Known failing required fixed-source tests block acceptance; test-only RED remains
separately qualified. Retain actual output and remediate failures test-first.

## 9. Task 6 — parent review, final-head evidence and documentation

- [ ] SPEC maps P12-01–P12-06 to Tasks 1–5; QUALITY checks identity/write/close/failure; bounded TDD findings.
- [ ] Freeze SHA; retain actual command/exit/runtime/RED/GREEN. Supplied 6/3/31
  Windows passes and old 1,470,913-byte log stay separate/local, not new proof.
- [ ] Final-source Linux Tasks 1–5 required via owner-prepared automatic CI.
  Scoped branch push is authorised only after exact-plan approval and source/
  neutrality checks; no raw reports/customer data/attachments or manual dispatch.
  Retain explicit NOT RUN for absent fixture/runtime, not an inferred CI pass.
- [ ] Parent executes separate preservation/native/raster/docs integration;
  rerun Linux after source changes. Strict L1/L2/receiver/repeated-byte gates remain.
- [ ] Parent updates only current `docs/prd.md` A.12/A.13,
  `docs/solution-design.md` B.9, SPRINT-014, unreleased `CHANGELOG.md` and
  `plugin/skills/frontier-blueprint/SKILL.md` customer-publication guidance.
  Not this writer's scope. Section 12 owns rationale; new decisions need humans.
  [ADR-0018](../adr/0018-quality-gates-and-release-reproduction.md)/[ADR-0019](../adr/0019-versioning-and-releases.md) stay Proposed/history.
- [ ] Verify immutable plan/producer hashes, owned diff, complete Python-block
  syntax and source-context fragments without execution; validate prose.
- [ ] After writing actual evidence into the bounded C2 sprint checkpoint,
  parent may make a normal local documentation checkpoint commit (not empty,
  not invented results; other integration paths remain parent-owned):

```powershell
git add -- docs\sprints\SPRINT-014-cowork-install-compatibility.md
git commit -m "docs: record source-qualified POSIX publication evidence" -m "Refs #87, #96" -m "Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"
```

## 10. Planning handoff and validation record

Read rules/records/PRD/B.9/ADRs, wrapper/tests/skills; no full original-plan read/production edit.
Manual metadata/link/interface review only; this writer's post-correction
docs/AST/digest/commit **NOT RUN** (no executor). Older-snapshot MODEL RED is qualified above.
C2 append/edit ownership is clarified; conditional CI sharing is recorded, not
plan approval. Parent verifies private trust/CI preparation/source neutrality,
reruns corrected MODEL, validates/AST-checks/fingerprints this file and asks
actual human plan approval (including the CI candidate sequence) before C2 resumes.
Supplied #8/`5056`/Active `28252822` baseline is already applied, not a new blocker;
no fresh verification here. Historical guidance/rows untouched. Parent planning commit:

```powershell
git diff --check
Get-FileHash docs\plans\2026-11-30-posix-publication-plan.md -Algorithm SHA256
Get-FileHash docs\plans\2026-11-29-value-customer-privacy-plan.md -Algorithm SHA256
git add -- docs\plans\2026-11-30-posix-publication-plan.md docs\plans\README.md docs\sprints\SPRINT-014-cowork-install-compatibility.md
git commit -m "docs: plan bounded POSIX publication correction" -m "Refs #87, #96" -m "Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"
```

Parent integration below: verify section 1/new SHAs; zero docs errors/docs-only `ALL GATES PASSED`.
Actual product `ALL GATES PASSED`, not offline `NOT PERFORMED`; strict/authorised CI/host/release separate.

```powershell
python tools/dev.py docs --strict
python tools/dev.py check
```
