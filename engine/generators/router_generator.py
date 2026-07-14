from pathlib import Path

from engine.generators.metadata_loader import MetadataLoader


PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUTPUT_DIR = PROJECT_ROOT / "app" / "routers" / "generated"


def generate_router(source_table: str) -> Path:
    """Generate a transport-only router factory for one metadata entity."""
    MetadataLoader().build_entity_definition(source_table)
    output_file = OUTPUT_DIR / f"{source_table}_router.py"
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    content = f'''"""Generated transport adapter for ``{source_table}``.

Do not add provider, repository, query, or authorization logic here.
"""

from app.generators.router_generator import DynamicRouterGenerator


def build_router(registry):
    return DynamicRouterGenerator(
        registry,
        prefix="/api/v1",
        entity_names=["{source_table}"],
    ).router
'''
    output_file.write_text(content, encoding="utf-8")
    return output_file


if __name__ == "__main__":
    generated_file = generate_router("applications")
    print(f"Generated router: {generated_file}")
