"""Check static dependencies among the example's first-party runtime modules."""

import ast
from pathlib import Path


EXAMPLES = Path(__file__).resolve().parents[1] / "31-examples"
EXAMPLE = EXAMPLES / "document-management-platform"
ALLOWED_IMPORTS = {
    "index_revision": set(),
    "quality_model": set(),
    "qa_stand": set(),
    "run_qa": {"qa_stand"},
}


SAGA_IMPORTS = {
    "order_saga.py": {"enum"},
    "node-lab/node.py": {"contextlib", "hmac", "http", "json", "os", "pathlib", "ssl", "sys", "sqlite3", "order_saga"},
    "node-lab/verify.py": {"http", "json", "os", "ssl", "sys", "time", "delivery_policy"},
    "vm-broker-lab/worker.py": {"contextlib", "os", "pathlib", "socket", "sqlite3", "sys", "order_saga"},
    "vm-broker-lab/relay.py": {"contextlib", "sqlite3", "subprocess", "sys", "order_saga", "worker"},
}


def imported_modules(tree):
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                yield alias.name.split(".")[0]
        elif isinstance(node, ast.ImportFrom) and node.module:
            yield node.module.split(".")[0]


def check():
    local = {path.stem for path in EXAMPLE.glob("*.py") if not path.stem.startswith("test_")}
    if local != ALLOWED_IMPORTS.keys():
        raise SystemExit(f"Runtime modules missing a rule: {local ^ ALLOWED_IMPORTS.keys()}")
    errors = []
    for source, allowed in ALLOWED_IMPORTS.items():
        path = EXAMPLE / f"{source}.py"
        tree = ast.parse(path.read_text(), filename=str(path))
        imports = set(imported_modules(tree)) & local
        for target in sorted(imports - allowed):
            errors.append(f"{source} imports disallowed runtime module {target}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Checked {len(local)} runtime modules.")


def check_saga(root):
    local = {
        path.relative_to(root).as_posix()
        for path in root.rglob("*.py")
        if not path.name.startswith("test_")
    }
    if local != SAGA_IMPORTS.keys():
        raise SystemExit(f"Saga runtime modules missing a rule: {local ^ SAGA_IMPORTS.keys()}")
    errors = []
    for relative_path, allowed in SAGA_IMPORTS.items():
        path = root / relative_path
        tree = ast.parse(path.read_text(), filename=str(path))
        for target in sorted(set(imported_modules(tree)) - allowed):
            errors.append(f"{relative_path} imports disallowed dependency {target}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Checked {len(local)} Saga runtime modules.")


if __name__ == "__main__":
    check()
    check_saga(EXAMPLES / "distributed-system")
