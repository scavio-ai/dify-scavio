from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

try:
    from scavio import ScavioClient
except ImportError as exc:  # pragma: no cover
    raise ImportError("`scavio` not installed. Add `scavio` to requirements.") from exc


class ScavioProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        credential = credentials.get("scavio_api_key")
        if not credential:
            raise ToolProviderCredentialValidationError("Scavio API key is required.")
        try:
            # Cheap authenticated call (GET /api/v1/usage, 0 credits) to verify the key.
            ScavioClient(credential).get_usage()
        except Exception as exc:
            raise ToolProviderCredentialValidationError(
                f"Could not validate the Scavio API key: {exc}"
            )
