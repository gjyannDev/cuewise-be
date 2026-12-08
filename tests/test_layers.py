"""The layer rules of app/modules (CLAUDE.md, "Architecture"): route -> controller -> service -> repository.

`check_layers` reads source as text and never imports it, so a bad import is reported, not executed.
"""

import ast
from collections.abc import Iterable, Mapping
from pathlib import Path

import pytest

# Modules already in layer folders; each joins once it is migrated (see docs/features/layered-modules/plan.md).
MIGRATED: tuple[str, ...] = ("auth", "users", "interviews", "profile")


def check_layers(files: Mapping[str, str], modules: Iterable[str] | None = None) -> list[str]:
    """Every layer-rule violation in `files` (repo-relative path -> source), as "<path>: <what>" lines.
    `modules` limits the check to those features; None checks every file given."""
    wanted = None if modules is None else set(modules)
    violations: list[str] = []
    for path, source in sorted(files.items()):
        parts = path.removesuffix(".py").split("/")
        if parts[:2] != ["app", "modules"] or len(parts) < 4:
            continue
        feature = parts[2]
        if wanted is not None and feature not in wanted:
            continue
        if len(parts) == 4 and parts[3] != "__init__":
            violations.append(f"{path}: file at the module root; move it into a layer folder")
            continue
        layer = parts[3] if len(parts) > 4 else None
        package = parts[:-1]
        for module, names in _imports(source, package):
            message = _violation(feature, layer, module, names)
            if message:
                violations.append(f"{path}: {message}")
    return violations


def _imports_of(files: Mapping[str, str], package: list[str], label: str, forbidden: tuple[str, ...]) -> list[str]:
    """"<path>: <label> imports <module>" for each import under `package` of a module in or below `forbidden`."""
    violations: list[str] = []
    for path, source in sorted(files.items()):
        parts = path.removesuffix(".py").split("/")
        if parts[: len(package)] != package:
            continue
        for module, _ in _imports(source, parts[:-1]):
            if any(module == root or module.startswith(f"{root}.") for root in forbidden):
                violations.append(f"{path}: {label} imports {module}")
    return violations


def check_core(files: Mapping[str, str]) -> list[str]:
    """Every `app/core` import of a feature module (`app.modules...`) or of `app.ai...`: core is shared by every feature
    and sits below the AI package, so it must never depend on either (CLAUDE.md, "Architecture")."""
    return _imports_of(files, ["app", "core"], "core", ("app.modules", "app.ai"))


def check_ai(files: Mapping[str, str]) -> list[str]:
    """Every `app/ai` import of a feature module (`app.modules...`): the AI package is shared by every feature, so it
    must never depend on one."""
    return _imports_of(files, ["app", "ai"], "ai", ("app.modules",))


def _imports(source: str, package: list[str]) -> list[tuple[str, list[str]]]:
    """(absolute module, imported names) per import statement; relative imports resolved against `package`."""
    found: list[tuple[str, list[str]]] = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            found.extend((alias.name, []) for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            base = package[: len(package) - node.level + 1] if node.level else []
            module = ".".join([*base, *([node.module] if node.module else [])])
            found.append((module, [alias.name for alias in node.names]))
    return found


_FORBIDDEN = {
    "routes": {"services", "repositories"},
    "controllers": {"repositories"},
    "services": {"controllers", "routes"},
    "repositories": {"services", "controllers", "routes"},
    # Pure helpers sit below the feature's ai/ functions (which may use them), never above.
    "utils": {"ai"},
    # The worker reaches the DB through services and the builders in dependencies/, never a repository.
    "agent": {"repositories"},
}

# LangChain and the vendor SDKs belong in app/ai and the feature ai/ folders only (CLAUDE.md, "Provider
# abstraction"): everything else reaches a model through the feature's ai/ functions and the core `ChatModel` alias.
_VENDOR_SDKS = ("google.api_core", "google.ai", "google.genai", "google.generativeai", "livekit")


def _is_llm_library(module: str) -> bool:
    return module.split(".")[0].startswith("langchain") or module.startswith(_VENDOR_SDKS)


def _may_import_llm_libraries(parts: list[str]) -> bool:
    """app/ai/** and app/modules/<feature>/ai/**."""
    return parts[:2] == ["app", "ai"] or (parts[:2] == ["app", "modules"] and len(parts) > 4 and parts[3] == "ai")


# A feature's `agent/` folder is the LiveKit worker, so it may import the Agents framework and the realtime types, and
# nothing else from a vendor: the Deepgram plugins (`livekit.plugins`) come from a factory in app/ai/speech.
_AGENT_FRAMEWORK = ("livekit.agents", "livekit.rtc")


def _is_agent_folder(parts: list[str]) -> bool:
    return parts[:2] == ["app", "modules"] and len(parts) > 4 and parts[3] == "agent"


def check_sdks(files: Mapping[str, str]) -> list[str]:
    """Every import of LangChain or a vendor SDK in an `app/` file outside `app/ai/` and a feature's `ai/` folder
    (an `agent/` folder may also import `livekit.agents` and `livekit.rtc`)."""
    violations: list[str] = []
    for path, source in sorted(files.items()):
        parts = path.removesuffix(".py").split("/")
        if parts[0] != "app" or _may_import_llm_libraries(parts):
            continue
        agent = _is_agent_folder(parts)
        violations.extend(
            f"{path}: imports {module} (LangChain or a vendor SDK is allowed only in app/ai and a feature's ai/)"
            for module, names in _imports(source, parts[:-1])
            if _is_llm_library(module) and not (agent and _is_allowed_in_agent(module, names))
        )
    return violations


def _is_allowed_in_agent(module: str, names: list[str]) -> bool:
    """`from livekit import rtc` is the framework; `from livekit import api` or `plugins` is not."""
    if module == "livekit":
        return bool(names) and all(f"livekit.{n}" in _AGENT_FRAMEWORK for n in names)
    return module in _AGENT_FRAMEWORK or module.startswith(tuple(f"{m}." for m in _AGENT_FRAMEWORK))


def _violation(feature: str, layer: str | None, module: str, names: list[str]) -> str | None:
    kind = {
        "routes": "route",
        "controllers": "controller",
        "services": "service",
        "repositories": "repository",
        "utils": "utils",
        "agent": "agent",
    }
    target = module.split(".")
    target_feature = target[2] if target[:2] == ["app", "modules"] and len(target) > 3 else None
    target_folder = target[3] if target_feature else None
    if layer in _FORBIDDEN and target_folder in _FORBIDDEN[layer]:
        return f"{kind[layer]} imports {module}"
    if layer == "controllers" and module.startswith(("app.ai", "app.db.session")):
        return f"controller imports {module}"
    if layer == "services" and target_folder == "schemas":
        responses = [name for name in names if name.endswith("Out")]
        if responses:
            return f"service imports response schema {', '.join(responses)}"
    if target_feature and target_feature != feature and target_folder == "tooling":
        return f"{feature} imports another feature's tooling {module}"
    if target_feature and target_feature != feature and target_folder == "repositories":
        return f"{feature} imports another feature's repository {module}"
    return None


# --- synthetic sources: one rule each ---

AUTH = "app/modules/auth"


def _one(path: str, source: str) -> list[str]:
    return check_layers({path: source})


def test_clean_layer_imports_have_no_violations():
    files = {
        f"{AUTH}/routes/auth_route.py": "from ..controllers.auth_controller import AuthControllerDep\n"
        "from app.modules.auth.dependencies.auth_dependencies import require_permissions\n",
        f"{AUTH}/controllers/auth_controller.py": "from ..services.auth_service import AuthService\n"
        "from ..schemas.auth_schema import MeOut\n",
        f"{AUTH}/services/auth_service.py": "from ..repositories.auth_repository import AuthRepository\n"
        "from ..schemas.auth_schema import LoginIn\n",
        f"{AUTH}/repositories/auth_repository.py": "from ..models.auth_model import User\n",
        f"{AUTH}/__init__.py": "",
    }
    assert check_layers(files) == []


def test_route_importing_a_service_or_repository_is_reported():
    path = f"{AUTH}/routes/auth_route.py"
    assert _one(path, "from ..services.auth_service import AuthService\n") == [
        f"{path}: route imports app.modules.auth.services.auth_service"
    ]
    assert _one(path, "import app.modules.auth.repositories.auth_repository\n") == [
        f"{path}: route imports app.modules.auth.repositories.auth_repository"
    ]


def test_controller_importing_a_repository_the_llm_or_the_db_session_is_reported():
    path = f"{AUTH}/controllers/auth_controller.py"
    assert _one(path, "from ..repositories.auth_repository import AuthRepository\n") == [
        f"{path}: controller imports app.modules.auth.repositories.auth_repository"
    ]
    assert _one(path, "from app.ai.llm.llm_contract import LLMResult\n") == [
        f"{path}: controller imports app.ai.llm.llm_contract"
    ]
    assert _one(path, "from app.db.session import get_db\n") == [f"{path}: controller imports app.db.session"]


def test_service_importing_a_controller_or_route_is_reported():
    path = f"{AUTH}/services/auth_service.py"
    assert _one(path, "from ..controllers.auth_controller import AuthController\n") == [
        f"{path}: service imports app.modules.auth.controllers.auth_controller"
    ]
    assert _one(path, "from app.modules.auth.routes import auth_route\n") == [
        f"{path}: service imports app.modules.auth.routes"
    ]


def test_service_importing_a_response_schema_is_reported():
    path = f"{AUTH}/services/auth_service.py"
    assert _one(path, "from ..schemas.auth_schema import LoginIn, MeOut\n") == [
        f"{path}: service imports response schema MeOut"
    ]


def test_repository_importing_a_service_controller_or_route_is_reported():
    path = f"{AUTH}/repositories/auth_repository.py"
    assert _one(path, "from ..services.auth_service import AuthService\n") == [
        f"{path}: repository imports app.modules.auth.services.auth_service"
    ]
    assert _one(path, "from ..controllers.auth_controller import AuthController\n") == [
        f"{path}: repository imports app.modules.auth.controllers.auth_controller"
    ]
    assert _one(path, "from ..routes.auth_route import router\n") == [
        f"{path}: repository imports app.modules.auth.routes.auth_route"
    ]


def test_a_feature_importing_another_features_repository_is_reported():
    path = "app/modules/interviews/dependencies/interviews_start_dependencies.py"
    assert _one(path, "from app.modules.auth.repositories.auth_repository import AuthRepository\n") == [
        f"{path}: interviews imports another feature's repository app.modules.auth.repositories.auth_repository"
    ]


def test_a_feature_importing_another_features_tooling_is_reported():  # AI restructure EC15
    path = "app/modules/profile/tooling/profile_evals.py"
    assert _one(path, "from app.modules.interviews.tooling.interviews_eval_runs import Score\n") == [
        f"{path}: profile imports another feature's tooling app.modules.interviews.tooling.interviews_eval_runs"
    ]
    assert _one(path, "from app.modules.profile.tooling.profile_other import x\n") == []
    assert _one(path, "from app.ai.evals.evals_runs import Score\n") == []


def test_a_layer_file_left_at_a_module_root_is_reported():
    assert _one(f"{AUTH}/auth_controller.py", "") == [
        f"{AUTH}/auth_controller.py: file at the module root; move it into a layer folder"
    ]


@pytest.mark.parametrize(
    "folder",
    ["routes", "controllers", "services", "repositories", "dependencies", "utils", "tooling", "schemas", "constants"],
)
@pytest.mark.parametrize(
    "statement",
    [
        "from langchain_core.prompts import ChatPromptTemplate\n",
        "import langchain_google_genai\n",
        "from langchain.chat_models import init_chat_model\n",
        "from google.api_core import exceptions\n",
        "from google.ai import generativelanguage\n",
        "from livekit.api import AccessToken\n",
    ],
)
def test_a_feature_folder_importing_langchain_or_a_vendor_sdk_is_reported(folder, statement):  # U3c AC11
    path = f"{AUTH}/{folder}/auth_{folder}.py"
    [violation] = check_sdks({path: statement})
    assert violation.startswith(f"{path}: imports ") and "LangChain or a vendor SDK" in violation


@pytest.mark.parametrize("path", ["app/core/config.py", "app/db/session.py", "app/main.py", "app/scripts/interview_report.py"])
def test_app_outside_ai_may_not_import_langchain_either(path):  # U3c AC11
    assert len(check_sdks({path: "from langchain_core.messages import AIMessage\n"})) == 1


@pytest.mark.parametrize(
    "path",
    [
        "app/ai/llm/llm_chat.py",
        "app/ai/llm/llm_factory.py",
        "app/ai/speech/stt/stt_deepgram.py",
        "app/ai/realtime/realtime_livekit.py",
        "app/modules/interviews/ai/interviews_at_the_root.py",
        "app/modules/interviews/ai/calls/interviews_summary.py",
    ],
)
def test_app_ai_and_a_feature_ai_folder_at_any_depth_may_import_langchain_and_vendor_sdks(path):  # U3c AC11, EC9
    assert check_sdks({path: "from langchain_core.prompts import ChatPromptTemplate\nfrom google.api_core import exceptions\n"}) == []


def test_a_service_may_use_the_core_chat_model_alias():  # the alias keeps services free of langchain imports
    path = f"{AUTH}/services/auth_service.py"
    assert check_sdks({path: "from app.ai.llm.llm_chat import ChatModel\n"}) == []
    assert _one(path, "from app.ai.llm.llm_chat import ChatModel\n") == []


def test_utils_importing_an_ai_folder_is_reported():  # U3c R3: pure helpers sit below the ai/ functions
    path = "app/modules/interviews/utils/interviews_knowledge_utils.py"
    assert _one(path, "from ..ai.retrieval.interviews_split import split_sections\n") == [
        f"{path}: utils imports app.modules.interviews.ai.retrieval.interviews_split"
    ]
    assert _one(path, "from app.modules.interviews.constants.interviews_constants import JobRole\n") == []


def test_a_core_file_importing_only_core_and_libraries_is_clean():
    files = {"app/core/middleware.py": "import logging\nfrom app.core.errors import AppError\nfrom .config import Settings\n"}
    assert check_core(files) == []


def test_a_core_file_importing_a_feature_module_is_reported():
    path = "app/core/middleware.py"
    assert check_core({path: "from app.modules.interviews.constants.interviews_constants import JobRole\n"}) == [
        f"{path}: core imports app.modules.interviews.constants.interviews_constants"
    ]
    assert check_core({path: "import app.modules.auth\n"}) == [f"{path}: core imports app.modules.auth"]


def test_a_core_file_importing_the_ai_package_is_reported():  # AI restructure EC7: core never depends on app/ai
    path = "app/core/middleware.py"
    assert check_core({path: "from app.ai.llm.llm_chat import ChatModel\n"}) == [
        f"{path}: core imports app.ai.llm.llm_chat"
    ]
    assert check_core({path: "import app.ai\n"}) == [f"{path}: core imports app.ai"]
    assert check_core({path: "from ..ai import provider\n"}) == [f"{path}: core imports app.ai"]


def test_an_ai_file_importing_only_core_and_its_own_package_is_clean():
    files = {
        "app/ai/speech/speech_gateway.py": "import logging\nfrom app.core.errors import AppError\nfrom ..llm.llm_errors import LLMError\n"
    }
    assert check_ai(files) == []


def test_an_ai_file_importing_a_feature_module_is_reported():  # AI restructure EC8: app/ai never depends on a feature
    path = "app/ai/speech/speech_gateway.py"
    assert check_ai({path: "from app.modules.interviews.constants.interviews_constants import JobRole\n"}) == [
        f"{path}: ai imports app.modules.interviews.constants.interviews_constants"
    ]
    assert check_ai({path: "import app.modules.auth\n"}) == [f"{path}: ai imports app.modules.auth"]
    assert check_ai({path: "from ...modules.auth import x\n"}) == [f"{path}: ai imports app.modules.auth"]
    assert check_ai({"app/core/config.py": "import app.modules.auth\n"}) == []


def test_the_real_core_imports_no_feature_module():
    root = Path(__file__).resolve().parents[1]
    files = {p.relative_to(root).as_posix(): p.read_text(encoding="utf-8") for p in (root / "app" / "core").rglob("*.py")}
    assert check_core(files) == []


def test_the_real_ai_package_imports_no_feature_module():
    root = Path(__file__).resolve().parents[1]
    files = {p.relative_to(root).as_posix(): p.read_text(encoding="utf-8") for p in (root / "app" / "ai").rglob("*.py")}
    assert files and check_ai(files) == []


def test_the_real_tree_follows_the_layer_rules():
    root = Path(__file__).resolve().parents[1]
    files = {
        p.relative_to(root).as_posix(): p.read_text(encoding="utf-8")
        for m in MIGRATED
        for p in (root / "app" / "modules" / m).rglob("*.py")
    }
    assert check_layers(files, MIGRATED) == []


def test_the_real_tree_imports_langchain_and_vendor_sdks_only_in_app_ai_and_feature_ai_folders():  # U3c AC11
    root = Path(__file__).resolve().parents[1]
    files = {p.relative_to(root).as_posix(): p.read_text(encoding="utf-8") for p in (root / "app").rglob("*.py")}
    assert check_sdks(files) == []


# --- the live agent worker (U8b2a): app/modules/<feature>/agent/ ---

AGENT = "app/modules/interviews/agent/interviews_agent_main.py"


def test_an_agent_file_importing_a_repository_is_reported():  # U8b2a AC15
    assert _one(AGENT, "from ..repositories.interviews_repository import InterviewsRepository\n") == [
        f"{AGENT}: agent imports app.modules.interviews.repositories.interviews_repository"
    ]
    assert _one(AGENT, "from app.modules.auth.repositories.auth_repository import AuthRepository\n") == [
        f"{AGENT}: agent imports app.modules.auth.repositories.auth_repository",
    ]


def test_an_agent_file_importing_a_service_the_livekit_framework_or_core_is_clean():  # U8b2a AC15
    source = (
        "from ..services.interviews_live_turn_service import LiveTurnService\n"
        "from ..dependencies.interviews_live_turn_dependencies import build_live_turn_service\n"
        "from ..constants.interviews_constants import LIVE_OPENING_LINE\n"
        "from app.core.logging import get_logger\n"
        "from app.ai.speech.speech_live import build_live_stt\n"
    )
    assert _one(AGENT, source) == []
    assert check_sdks({AGENT: "from livekit.agents import Agent\nfrom livekit import rtc\nimport livekit.rtc\n"}) == []


@pytest.mark.parametrize(
    "statement",
    [
        "from livekit.plugins import deepgram\n",
        "from livekit.api import LiveKitAPI\n",
        "from langchain_core.messages import AIMessage\n",
        "from google.genai import Client\n",
    ],
)
def test_an_agent_file_importing_a_plugin_langchain_or_another_vendor_sdk_is_reported(statement):  # U8b2a AC15
    [violation] = check_sdks({AGENT: statement})
    assert violation.startswith(f"{AGENT}: imports ")


def test_the_agent_exception_covers_only_the_agent_folder():  # U8b2a AC15
    path = "app/modules/interviews/services/interviews_live_turn_service.py"
    assert len(check_sdks({path: "from livekit.agents import Agent\n"})) == 1
