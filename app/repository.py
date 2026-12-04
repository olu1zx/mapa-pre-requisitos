import json
from pathlib import Path

from .graph import CourseGraph


DEFAULT_DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "grafo.json"


class GraphStore:
    """Carrega e persiste o grafo em JSON local."""

    def __init__(self, data_path: str | Path | None = None) -> None:
        self.path = Path(data_path) if data_path else DEFAULT_DATA_PATH
        with self.path.open("r", encoding="utf-8") as file:
            self.graph = CourseGraph.from_dict(json.load(file))

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        temporary_path = self.path.with_suffix(self.path.suffix + ".tmp")
        serialized = json.dumps(self.graph.to_dict(), ensure_ascii=False, indent=2)
        temporary_path.write_text(serialized + "\n", encoding="utf-8")
        temporary_path.replace(self.path)
