"""Scoped, read-only MACULA structural export. Entry points stay export.py/publish.py.

Pilot authority: 1 Juan 2:1–2. No translation, alignment, or human approval is
created here. Syntax is comparative evidence, not an author's saved observation.
"""
from __future__ import annotations

from collections import Counter
from copy import deepcopy
import hashlib
import importlib
import json
from pathlib import Path
import re
import subprocess
import sys

PILOT = ("1juan", 2, 1, 2)
PAYLOAD_NAME = "{book}.macula-advisory.json"
MANIFEST_NAME = "{book}.macula-advisory.manifest.json"
DESTINATION = "advisories/macula/"
GENERATOR_FILES = ("tools/export.py", "tools/publish.py", "tools/macula_advisory_export.py", "DATA_CONTRACT.md", "agents.md")
GROUP_KEYS = {"candidateNodeId", "kind", "status", "children", "category", "rule", "function", "clauseType", "head", "predication"}
WORD_KEYS = {"kind", "status", "trTokenId", "maculaTerminalId"}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()


def dump(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def scope_tuple(book, scope):
    match = re.fullmatch(r"(\d+):(\d+)-(\d+)", scope or "")
    if not match:
        raise ValueError("Use an explicit chapter:verse-verse advisory scope.")
    selected = (book, *map(int, match.groups()))
    if selected != PILOT:
        raise ValueError("Only the explicitly authorized 1juan 2:1-2 pilot may be exported.")
    return selected


def require_committed(root, paths):
    for relative in sorted(set(paths)):
        path = root / relative
        if not path.is_file():
            raise ValueError(f"Missing bound input: {relative}")
        result = subprocess.run(["git", "-C", str(root), "show", f"HEAD:{relative}"], capture_output=True)
        if result.returncode or result.stdout != path.read_bytes():
            raise ValueError(f"Bound input is not committed: {relative}. Review and commit the exact source changes before export.")


def leaves(node):
    if node.get("kind") == "word":
        return [node["trTokenId"]]
    return [t for child in node.get("children", []) for t in leaves(child)]


def finite(tag):
    return bool(re.fullmatch(r"V-(?:2)?[A-Z]+-\d[SP]", tag or ""))


def checked_tree(node):
    allowed = WORD_KEYS if node.get("kind") == "word" else GROUP_KEYS
    extra = set(node) - allowed
    if extra or node.get("status") not in {"mapped-anchor", "exact-candidate"}:
        raise ValueError(f"Pilot contains unsupported/unresolved syntax: {node.get('candidateNodeId') or node.get('trTokenId')}; fields={sorted(extra)}")
    if node.get("kind") not in {"word", "group"}:
        raise ValueError("Pilot requires exact mapped terminals and structural groups.")
    for child in node.get("children", []):
        checked_tree(child)
    return deepcopy(node)


def select_sentences(candidate, chapter, start, end):
    prefix = tuple(f"1JN.{chapter}.{v}." for v in range(start, end + 1))
    selected = []
    for sentence in candidate["sentences"]:
        ids = [t for node in sentence["roots"] for t in leaves(node)]
        if any(t.startswith(prefix) for t in ids):
            if not all(t.startswith(prefix) for t in ids):
                raise ValueError("Selected scope cuts a structural sentence; extend or review scope.")
            selected.append({"candidateSentenceId": sentence["candidateSentenceId"],
                             "roots": [checked_tree(n) for n in sentence["roots"]]})
    return selected


def clause_hints(sentences, tokens):
    """Expose finite hints while keeping the full tree as the evidence.

    Exercise spans are the contiguous run containing the verb after embedded
    finite clauses are excluded. They never replace the wider constituent.
    Frame subtype and implicit participants are left to the authoring stage.
    """
    finite_ids = {t["tokenId"] for t in tokens if finite(t["morphology"])}
    groups, parents = [], {}

    def walk(node, parent=None):
        parents[id(node)] = parent
        if node.get("kind") == "group":
            groups.append(node)
        for child in node.get("children", []):
            walk(child, node)
    for sentence in sentences:
        for root in sentence["roots"]:
            walk(root)

    def fs(node):
        return set(leaves(node)) & finite_ids

    def own(node, verb, initial=True):
        if not initial and node.get("category") == "cl" and verb not in fs(node) and fs(node):
            return []
        if node.get("kind") == "word":
            return [node["trTokenId"]]
        return [t for child in node.get("children", []) for t in own(child, verb, False)]

    by_tr = {t["tokenId"]: t for t in tokens}
    result = {}
    for verb in sorted(finite_ids, key=lambda key: by_tr[key]["sequence"]):
        containing = [g for g in groups if g.get("category") == "cl" and verb in leaves(g)]
        if not containing:
            raise ValueError(f"No clause evidence for finite: {verb}")
        group = min(containing, key=lambda g: len(leaves(g)))
        parent = parents[id(group)]
        while parent is not None and parent.get("category") == "cl" and fs(parent) == fs(group):
            group, parent = parent, parents[id(parent)]
        ancestor = parent
        parent_verb = None
        while ancestor is not None:
            candidates = {t for t in own(ancestor, verb) if t in finite_ids and t != verb}
            if len(candidates) == 1:
                parent_verb = next(iter(candidates))
                break
            ancestor = parents[id(ancestor)]
        sequence = sorted(set(own(group, verb)), key=lambda key: by_tr[key]["sequence"])
        runs = []
        for key in sequence:
            if runs and by_tr[key]["sequence"] == by_tr[runs[-1][-1]]["sequence"] + 1:
                runs[-1].append(key)
            else:
                runs.append([key])
        run = next((r for r in runs if verb in r), None)
        if not run:
            raise ValueError("Finite is absent from its own clause run.")
        constituent = sorted(leaves(group), key=lambda key: by_tr[key]["sequence"])
        ids = lambda keys: {"startTokenId": by_tr[keys[0]]["readerTokenId"], "endTokenId": by_tr[keys[-1]]["readerTokenId"]}
        hint = {"finiteVerbId": by_tr[verb]["readerTokenId"], "exerciseSpan": ids(run),
                "constituentSpan": ids(constituent), "standing": "dependent" if parent_verb else "independent",
                "attachmentStatus": "exact", "rule": group.get("rule", "exact-structural-clause"),
                "evidenceNodeId": group["candidateNodeId"]}
        if group.get("function") in {"adv", "o", "s", "p", "io", "v", "vc"}:
            hint["role"] = group["function"]
        if parent_verb:
            hint["parentFiniteVerbId"] = by_tr[parent_verb]["readerTokenId"]
        result[hint["finiteVerbId"]] = hint
    return result


def prepare(root: Path, data_repo: Path, book: str, scope: str):
    """Validate and construct an in-memory package; no writes or approval changes."""
    _, chapter, start, end = scope_tuple(book, scope)
    sys.path.insert(0, str(root / "tools/pipeline"))
    sys.path.insert(0, str(root / "tools"))
    owner_export = importlib.import_module("export")
    books = importlib.import_module("books")
    nt_source = importlib.import_module("nt_source")
    macula = importlib.import_module("nt_macula")
    selected_book = books.get_book(book)
    row = owner_export.parse_status_row(book)
    if row["translation"] != "done" or row["alignment"] != "done" or not row["translation_by"] or not row["alignment_by"]:
        raise ValueError("Advisory export requires the existing signed, finished LPF book.")
    problem = owner_export.committed_source_problem(book, row) or owner_export.committed_reader_bridge_problem(row)
    if problem:
        raise ValueError(problem)
    macula.verify_checkout()
    source_commit = git(root, "rev-parse", "HEAD")
    data_commit = git(data_repo, "rev-parse", "HEAD")
    if "cgv-data" not in git(data_repo, "remote", "get-url", "origin"):
        raise ValueError("Destination is not the declared cgv-data repository.")
    for path in ("bibles/LBF/1juan.lbf.md", "bibles/LBF/alignments/1juan.alignment.json", "interlinears/NT/1juan.tokens.jsonl"):
        require_committed(data_repo, [path])
    text_path = data_repo / f"bibles/LBF/{book}.lbf.md"
    alignment_path = data_repo / f"bibles/LBF/alignments/{book}.alignment.json"
    spine_path = data_repo / f"interlinears/NT/{book}.tokens.jsonl"
    alignment = json.loads(alignment_path.read_text())
    if alignment.get("sourceRepository") != "La-Palabra-Fiel/Biblia-LPF" or alignment.get("generator") != "tools/export.py":
        raise ValueError("Published book does not identify the canonical exporter.")
    if alignment.get("sourceSha256") != sha(root / alignment["sourceFile"]):
        raise ValueError("Published alignment no longer matches its approved owner input.")
    text = text_path.read_text()
    if not re.search(r"translation:\s*done\b", text) or not re.search(r"alignment:\s*done\b", text):
        raise ValueError("Published book is not a finished, signed source package.")
    if f"sourceCommit: {alignment['sourceCommit']}" not in text:
        raise ValueError("Published text and alignment have different provenance.")
    translation_rel = f"translation/{row['testament']}/{book}.md"
    owner_text = owner_export.build_consumer(book, book, row,
        owner_export.parse_verses(root / translation_rel), alignment["sourceCommit"])
    if text != owner_text:
        raise ValueError("Published LPF text no longer matches its approved owner input.")
    bridge_path = root / "source/greek/TR1894/reader-token-bridge.json"
    if alignment.get("readerTokenBridge", {}).get("bridgeSha256") != sha(bridge_path):
        raise ValueError("Published token bridge does not match its owner.")
    bridge = json.loads(bridge_path.read_text())["books"][book]["verses"]
    manifest_path = root / "source/greek/TR1894/MACULA_GREEK_MANIFEST.json"
    manifest = json.loads(manifest_path.read_text())
    mapping_path = root / manifest["mapping"]["path"]
    if manifest["revision"] != macula.MACULA_COMMIT or macula.mapping_sha256(mapping_path) != manifest["mapping"]["sha256"]:
        raise ValueError("MACULA manifest or mapping is stale.")
    candidate_rel = f"nt-syntax/candidates/{selected_book.utr_stem}.{chapter}.macula.json"
    candidate = json.loads((root / candidate_rel).read_text())
    macula.validate_candidate(candidate)
    if candidate.get("provenance", {}).get("referenceRevision") != macula.MACULA_COMMIT:
        raise ValueError("Candidate names a different MACULA revision.")
    raw_path = macula.lowfat_path(selected_book)
    raw_row = next(r for r in manifest["files"] if r["path"] == raw_path.relative_to(root).as_posix())
    if sha(raw_path) != raw_row["sha256"]:
        raise ValueError("Pinned MACULA XML checksum mismatch.")
    sentences = select_sentences(candidate, chapter, start, end)
    # Reconstruct in memory from pinned XML + committed mapping/decisions. A
    # cached candidate's label alone never establishes a valid attachment.
    mapping = json.loads(mapping_path.read_text())
    macula.validate_mapping_ledger(mapping)
    adjudications = json.loads((root / "source/greek/TR1894/MACULA_STRUCTURE_ADJUDICATIONS.json").read_text())
    fresh = macula.project_chapter_candidate(selected_book, chapter, mapping)
    fresh = macula.apply_tr_authority_adaptations(fresh, mapping, adjudications)
    fresh = macula.apply_structure_adjudications(fresh, adjudications)
    fresh = macula.apply_tr_authority_fallbacks(fresh, mapping)
    if sentences != select_sentences(fresh, chapter, start, end):
        raise ValueError("Cached structural candidate does not reproduce from its pinned inputs.")
    spine = {(r["ch"], r["vs"], r["tok"]): r for r in (json.loads(line) for line in spine_path.read_text().splitlines() if line.strip())}
    tokens = []
    for verse in range(start, end + 1):
        canonical = nt_source.load_reconciled_verse(selected_book, chapter, verse)
        if canonical["status"] != "exact":
            raise ValueError("Pilot has unresolved textual/morphological reconciliation.")
        seen = set()
        for token in canonical["trTokens"]:
            ordinal = token["ordinal"]
            reader_ordinal = bridge[f"{chapter}:{verse}"][ordinal-1]
            if type(reader_ordinal) is not int or reader_ordinal in seen:
                raise ValueError("Pilot requires one-to-one explicitly published Reader correspondence.")
            seen.add(reader_ordinal)
            reader = spine.get((chapter, verse, reader_ordinal))
            if not reader or macula.normalized_greek(reader["surface"]) != macula.normalized_greek(token["surfaceGreek"]):
                raise ValueError("Reader/TR normalized surfaces disagree.")
            tokens.append({"tokenId": token["tokenId"], "sequence": len(tokens), "readerTokenId": f"{chapter}:{verse}:{reader_ordinal}",
                           "canonicalSourceTokenId": f"n{selected_book.book_code:02d}{chapter:03d}{verse:03d}{ordinal:03d}",
                           "surface": token["surfaceGreek"], "morphology": token["morphology"]["rawTag"]})
    actual = [t for s in sentences for root_node in s["roots"] for t in leaves(root_node)]
    expected = [t["tokenId"] for t in tokens]
    if Counter(actual) != Counter(expected) or len(actual) != len(set(actual)):
        raise ValueError("Incomplete or duplicate canonical terminal coverage.")
    inputs = [translation_rel, alignment["sourceFile"], candidate_rel, "source/greek/TR1894/MACULA_GREEK_MANIFEST.json", "source/greek/TR1894/macula-structure-mapping.json",
              "source/greek/TR1894/reader-token-bridge.json", "source/greek/TR1894/READER_TOKEN_BRIDGE_ADJUDICATIONS.json",
              "source/greek/TR1894/ADJUDICATIONS.json", "source/greek/TR1894/MACULA_STRUCTURE_ADJUDICATIONS.json",
              "source/greek/TR1894/robinson-parsed/1JO.UTR", "source/greek/TR1894/scrivener-textonly/1JO.SCV",
              "tools/pipeline/nt_source.py", "tools/pipeline/nt_macula.py", "tools/pipeline/books.py"]
    require_committed(root, inputs)
    advisory = {"schema": "cgv.macula-advisory", "schemaVersion": 2, "datasetId": "cgv-macula-tr1894-structure", "datasetVersion": "0.1.0",
        "bookId": book, "source": {"repository": "Clear-Bible/macula-greek", "commit": macula.MACULA_COMMIT,
        "edition": "Nestle1904 lowfat comparative structure on Scrivener TR1894", "license": macula.MACULA_LICENSE, "attribution": macula.MACULA_ATTRIBUTION},
        "tokenSpine": {"datasetId": "cgv-data", "sha256": sha(spine_path)}, "targetText": {"datasetId": "cgv-data", "sha256": sha(text_path)},
        "scope": {"chapter": chapter, "verseStart": start, "verseEnd": end, "wholeBook": False},
        "clauses": clause_hints(sentences, tokens),
        "structuralEvidence": {"schema": "cgv.tr1894-structural-evidence", "schemaVersion": 1,
            "textAuthority": "Scrivener TR1894", "morphologyProvider": "Robinson", "canonicalOrder": expected,
            "tokens": tokens, "sentences": sentences, "tokenCount": len(expected),
            "treeChildOrderIsNotTextOrder": True},
        "provenance": {"sourceRepository": "La-Palabra-Fiel/Biblia-LPF", "sourceCommit": source_commit,
            "publishedLpfSourceCommit": alignment["sourceCommit"], "distributionBaseCommit": data_commit,
            "alignmentSha256": sha(alignment_path), "approvedBook": row,
            "inputs": [{"path": p, "sha256": sha(root / p)} for p in inputs],
            "maculaFile": {"path": raw_row["path"], "sha256": raw_row["sha256"]}},
        "notice": "Scoped linguistic evidence, not human approval or an interpretation. Canonical order governs all Scripture presentation."}
    return advisory


def package_manifest(root, book, advisory, payload_sha):
    return {"schema": "cgv.macula-advisory-manifest", "schemaVersion": 1, "bookId": book,
        "sourceRepository": "La-Palabra-Fiel/Biblia-LPF", "sourceCommit": advisory["provenance"]["sourceCommit"],
        "scope": advisory["scope"], "generator": {"path": "tools/export.py", "mode": "macula-advisory-only",
            "files": [{"path": p, "sha256": sha(root / p)} for p in GENERATOR_FILES]},
        "files": [{"path": DESTINATION + PAYLOAD_NAME.format(book=book), "sha256": payload_sha}]}


def export_package(root, data_repo, book, scope, output):
    require_committed(root, GENERATOR_FILES)
    advisory = prepare(root, data_repo, book, scope)
    output.mkdir(parents=True, exist_ok=True)
    payload_path = output / PAYLOAD_NAME.format(book=book)
    payload_path.write_text(dump(advisory), encoding="utf-8")
    manifest = package_manifest(root, book, advisory, sha(payload_path))
    manifest_path = output / MANIFEST_NAME.format(book=book)
    manifest_path.write_text(dump(manifest), encoding="utf-8")
    return payload_path, manifest_path


def publish_package(root, data_repo, package, book, scope, *, remote, base, branch, fetch):
    # Only the canonical publisher entry point calls this routine.
    from publish import require_data_repo, start_point
    import tempfile
    require_committed(root, GENERATOR_FILES)
    require_data_repo(data_repo)
    payload_path = package / PAYLOAD_NAME.format(book=book)
    manifest_path = package / MANIFEST_NAME.format(book=book)
    advisory = json.loads(payload_path.read_text())
    manifest = json.loads(manifest_path.read_text())
    expected = prepare(root, data_repo, book, scope)
    if advisory != expected or manifest.get("sourceCommit") != git(root, "rev-parse", "HEAD"):
        raise ValueError("Advisory inputs changed after export; re-export the exact package.")
    if manifest != package_manifest(root, book, advisory, sha(payload_path)):
        raise ValueError("Advisory manifest provenance or checksum mismatch.")
    base_ref = start_point(data_repo, remote, base, fetch)
    if git(data_repo, "rev-parse", base_ref) != advisory["provenance"]["distributionBaseCommit"]:
        raise ValueError("Distribution base changed. Revalidate and export against that base before publishing.")
    if subprocess.run(["git", "-C", str(data_repo), "rev-parse", "--verify", branch], capture_output=True).returncode == 0:
        raise ValueError("Publisher branch already exists; do not overwrite it.")
    with tempfile.TemporaryDirectory(prefix="lpf-macula-publish-") as temp:
        work = Path(temp) / "cgv-data"
        subprocess.run(["git", "-C", str(data_repo), "worktree", "add", "--quiet", "-b", branch, str(work), base_ref], check=True)
        try:
            for source in (payload_path, manifest_path):
                target = work / DESTINATION / source.name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(source.read_bytes())
            paths = [DESTINATION + p.name for p in (payload_path, manifest_path)]
            subprocess.run(["git", "-C", str(work), "add", "--", *paths], check=True)
            changed = set(git(work, "diff", "--cached", "--name-only").splitlines())
            if changed != set(paths):
                raise ValueError("Unexpected advisory publication file set.")
            for protected in (f"bibles/LBF/{book}.lbf.md", f"bibles/LBF/alignments/{book}.alignment.json", f"interlinears/NT/{book}.tokens.jsonl"):
                if sha(work / protected) != sha(data_repo / protected):
                    raise ValueError("Advisory publication changed a protected source input.")
            subprocess.run(["git", "-C", str(work), "commit", "--quiet", "-m", f"Publish scoped MACULA structural evidence for {book} {scope}"], check=True)
            return git(work, "rev-parse", "HEAD")
        finally:
            subprocess.run(["git", "-C", str(data_repo), "worktree", "remove", "--force", str(work)], check=True)
