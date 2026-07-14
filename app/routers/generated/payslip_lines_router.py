"""Generated transport adapter for ``payslip_lines``.

Do not add provider, repository, query, or authorization logic here.
"""

from app.generators.router_generator import DynamicRouterGenerator


def build_router(registry):
    return DynamicRouterGenerator(
        registry,
        prefix="/api/v1",
        entity_names=["payslip_lines"],
    ).router
