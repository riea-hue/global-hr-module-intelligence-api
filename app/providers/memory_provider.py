from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from app.providers.base_provider import BaseProvider
from app.providers.contracts import (
    CollectionRequest,
    CollectionResult,
    DetailRequest,
    DetailResult,
    ProviderConfigurationError,
)


class MemoryProvider(BaseProvider):
    name = "memory"

    def __init__(self, dataset_source_path: str):
        self.dataset_source_path = Path(dataset_source_path)
        self.data = self.load_from_dataset_source()

    def load_from_dataset_source(self) -> dict[str, list[dict[str, Any]]]:
        if not self.dataset_source_path.exists():
            raise ProviderConfigurationError(
                "The configured dataset source is unavailable."
            )

        with self.dataset_source_path.open("r", encoding="utf-8") as file:
            payload = json.load(file)

        tables = payload.get("tables", {})
        data: dict[str, list[dict[str, Any]]] = {}

        for table_name, table_metadata in tables.items():
            sample_records = table_metadata.get("sample_records", [])
            data[table_name] = [dict(record) for record in sample_records]

        return data

    def get_collection(self, request: CollectionRequest) -> CollectionResult:
        records = [dict(row) for row in self.data.get(request.entity_name, [])]
        return CollectionResult(records=records)

    def get_detail(self, request: DetailRequest) -> DetailResult:
        rows = self.get_collection(CollectionRequest(request.entity_name)).records

        for row in rows:
            keys = [request.primary_key]
            if request.primary_key == "id":
                keys.extend(
                    key for key in row if key == "id" or key.endswith("_id")
                )
            if any(str(row.get(key)) == request.entity_id for key in keys):
                return DetailResult(record=dict(row))

        return DetailResult(record=None)
