import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import wiki  # noqa: E402


def test_pid_alive_detects_own_process_and_missing_pid():
    assert wiki._pid_alive(os.getpid())
    assert not wiki._pid_alive(2**22 + 12345)


def test_legacy_lancedb_config_maps_to_qdrant(tmp_path):
    cfg = {"workspace": str(tmp_path), "projects": [],
           "lancedb": {"path": "memory/lancedb", "embedding_model": "BAAI/bge-m3"},
           "thresholds": {k: 1 for k in (
               "index_token_budget", "staleness_days", "similarity_merge", "similarity_orphan",
               "synthesis_min_tokens", "synthesis_min_sources", "chunk_size_tokens",
               "chunk_overlap_tokens", "page_chunk_threshold_tokens", "quality_filter_min_score")}}
    path = tmp_path / "wiki.config.json"
    path.write_text(json.dumps(cfg), encoding="utf-8")
    loaded = wiki.load_config(str(path))
    assert loaded["qdrant"] == {"path": "memory/qdrant", "embedding_model": "BAAI/bge-m3"}
