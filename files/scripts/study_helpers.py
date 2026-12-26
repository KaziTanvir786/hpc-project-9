from __future__ import annotations

import hashlib
import json
import math
from collections.abc import Callable, Iterable, Mapping, MutableSet, Sequence
from pathlib import Path
from typing import TypeVar


T = TypeVar("T")


def notebook_source_sha256(path: str | Path) -> str:
    """Hash ordered notebook cell types and source text, excluding outputs and metadata."""
    notebook = json.loads(Path(path).read_text(encoding="utf-8"))
    cells = notebook.get("cells")
    if not isinstance(cells, list):
        raise ValueError("Notebook JSON must contain a cells list")

    source_cells = []
    for index, cell in enumerate(cells):
        if not isinstance(cell, Mapping):
            raise TypeError(f"Notebook cell {index} must be an object")
        cell_type = cell.get("cell_type")
        source = cell.get("source", "")
        if not isinstance(cell_type, str):
            raise TypeError(f"Notebook cell {index} has no valid cell_type")
        if isinstance(source, list):
            if not all(isinstance(part, str) for part in source):
                raise TypeError(f"Notebook cell {index} source must contain only strings")
            source = "".join(source)
        if not isinstance(source, str):
            raise TypeError(f"Notebook cell {index} source must be a string or list of strings")
        source_cells.append({"cell_type": cell_type, "source": source})

    canonical = json.dumps(
        source_cells, ensure_ascii=False, separators=(",", ":")
    ).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def round_robin_by_group(
    items: Iterable[T],
    group_key: Callable[[T], str],
    limit: int,
) -> list[T]:
    if limit < 0:
        raise ValueError("limit must be non-negative")
    groups: dict[str, list[T]] = {}
    for item in items:
        groups.setdefault(str(group_key(item)), []).append(item)

    selected = []
    group_names = sorted(groups)
    position = 0
    while len(selected) < limit:
        added = False
        for group in group_names:
            if position < len(groups[group]):
                selected.append(groups[group][position])
                added = True
                if len(selected) == limit:
                    break
        if not added:
            break
        position += 1
    return selected


def pick_diverse_rows(
    rows: Sequence[Mapping[str, object]],
    count: int,
    selected_keys: MutableSet[str] | None = None,
    selected_groups: MutableSet[str] | None = None,
    selected_patterns: MutableSet[str] | None = None,
) -> list[Mapping[str, object]]:
    if count < 0:
        raise ValueError("count must be non-negative")
    if count == 0:
        return []
    keys = selected_keys if selected_keys is not None else set()
    groups = selected_groups if selected_groups is not None else set()
    patterns = selected_patterns if selected_patterns is not None else set()
    selected = []

    for prefer_new_group in (True, False):
        for row in rows:
            key = str(row["key"])
            group = str(row["group"])
            pattern = str(row["pattern_sha256"])
            if key in keys or (pattern and pattern in patterns):
                continue
            if prefer_new_group and group in groups:
                continue
            selected.append(row)
            keys.add(key)
            groups.add(group)
            if pattern:
                patterns.add(pattern)
            if len(selected) == count:
                return selected
    return selected


def lane_efficiency_estimates(
    row_lengths: Sequence[int],
    ell_slots: int,
    sell_slots: int | None,
    warp_size: int = 32,
) -> dict[str, float]:
    if warp_size <= 0:
        raise ValueError("warp_size must be positive")
    if ell_slots < 0 or (sell_slots is not None and sell_slots < 0):
        raise ValueError("storage slot counts must be non-negative")
    lengths = [int(value) for value in row_lengths]
    if any(value < 0 for value in lengths):
        raise ValueError("row lengths must be non-negative")

    nnz = sum(lengths)
    scalar_slots = sum(
        warp_size * max(1, max(lengths[start : start + warp_size], default=0))
        for start in range(0, len(lengths), warp_size)
    )
    vector_slots = sum(
        warp_size * max(1, math.ceil(length / warp_size))
        for length in lengths
    )
    merged_items = nnz + len(lengths)
    merge_slots = (
        math.ceil(merged_items / warp_size) * warp_size if merged_items else 0
    )
    return {
        "csr_scalar": nnz / scalar_slots if scalar_slots else 1.0,
        "csr_vector": nnz / vector_slots if vector_slots else 1.0,
        "ell": nnz / ell_slots if ell_slots else 1.0,
        "sell_c_sigma": (
            nnz / sell_slots
            if sell_slots
            else 1.0 if nnz == 0 else float("nan")
        ),
        "merge_path": (
            merged_items / merge_slots if merge_slots else 1.0
        ),
    }
