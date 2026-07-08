from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from app.providers.base_provider import BaseProvider


class MemoryProvider(BaseProvider):
    def __init__(self, dataset_source_path: str):
        self.dataset_source_path = Path(dataset_source_path)
        self.data = self.load_from_dataset_source()

    def load_from_dataset_source(self) -> dict[str, list[dict[str, Any]]]:
        if not self.dataset_source_path.exists():
            return {}

        with self.dataset_source_path.open("r", encoding="utf-8") as file:
            payload = json.load(file)

        tables = payload.get("tables", {})
        data: dict[str, list[dict[str, Any]]] = {}

        for table_name, table_metadata in tables.items():
            sample_records = table_metadata.get("sample_records", [])
            data[table_name] = [dict(record) for record in sample_records]

        return data

    def get_all(self, entity_name: str):
        return [dict(row) for row in self.data.get(entity_name, [])]

    def get_by_id(self, entity_name: str, entity_id: str):
        rows = self.get_all(entity_name)

        for row in rows:
            for key, value in row.items():
                if (key == "id" or key.endswith("_id")) and str(value) == entity_id:
                    return dict(row)

        return None
