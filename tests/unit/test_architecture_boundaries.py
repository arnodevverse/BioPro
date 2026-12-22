"""Architecture fitness tests enforcing Hexagonal layer boundaries."""

import ast
from pathlib import Path

SRC_ROOT = Path(__file__).resolve().parents[2] / "src" / "ai_bio_lab"


def _collect_imports(directory: Path) -> list[tuple[Path, str]]:
    """Return all imported module names inside Python files under directory."""
    imports: list[tuple[Path, str]] = []
    for path in directory.rglob("*.py"):
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append((path, alias.name))
            elif isinstance(node, ast.ImportFrom) and node.module is not None:
                imports.append((path, node.module))
    return imports


def _is_forbidden(module_name: str, forbidden_prefixes: tuple[str, ...]) -> bool:
    return any(
        module_name == prefix or module_name.startswith(f"{prefix}.")
        for prefix in forbidden_prefixes
    )


def test_domain_has_no_framework_or_adapter_imports() -> None:
    """Domain layer must stay pure Python with zero outer-layer dependencies."""
    forbidden = (
        "fastapi",
        "pydantic",
        "sqlalchemy",
        "alembic",
        "ai_bio_lab.infrastructure",
        "ai_bio_lab.api",
        "ai_bio_lab.application",
    )
    violations = [
        f"{path.relative_to(SRC_ROOT)} imports {mod}"
        for path, mod in _collect_imports(SRC_ROOT / "domain")
        if _is_forbidden(mod, forbidden)
    ]
    assert not violations, f"Domain boundary violations: {violations}"


def test_application_has_no_framework_or_adapter_imports() -> None:
    """Application layer may depend on domain and stdlib, never outer adapters."""
    forbidden = (
        "fastapi",
        "sqlalchemy",
        "alembic",
        "ai_bio_lab.infrastructure",
        "ai_bio_lab.api",
    )
    violations = [
        f"{path.relative_to(SRC_ROOT)} imports {mod}"
        for path, mod in _collect_imports(SRC_ROOT / "application")
        if _is_forbidden(mod, forbidden)
    ]
    assert not violations, f"Application boundary violations: {violations}"
