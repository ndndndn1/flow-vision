from __future__ import annotations

import uuid
from typing import Any

SCHEMA_VERSION = "1.0.0"


def op_image_document_analysis(data):
    pixels = [float(value) for row in data.get("pixels", []) for value in row]
    text = str(data.get("text", ""))
    return {"width": max((len(row) for row in data.get("pixels", [])), default=0), "height": len(data.get("pixels", [])), "mean_intensity": sum(pixels)/len(pixels) if pixels else None, "word_count": len(text.split())}


OPERATIONS = {
    "image-document-analysis": op_image_document_analysis
}


def dispatch(envelope: dict[str, Any]) -> dict[str, Any]:
    module = envelope.get("module")
    if module not in OPERATIONS:
        raise ValueError(f"unknown module: {module}")
    run_id = str(envelope.get("run_id") or uuid.uuid4())
    output = OPERATIONS[module](envelope.get("input") or {})
    return {
        "schema_version": SCHEMA_VERSION,
        "run_id": run_id,
        "module": module,
        "output": output,
        "lineage": {"run_id": run_id, "module": module},
    }
