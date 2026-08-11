from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage
from scavio import ScavioClient


def _as_list(value: Any, cast: Any) -> Any:
    """Dify has no list parameter type, so list fields arrive comma-separated."""
    if not isinstance(value, str):
        return value
    return [cast(part.strip()) for part in value.split(",") if part.strip()]


class YelpSearchTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        credential = self.runtime.credentials.get("scavio_api_key")
        if not credential:
            yield self.create_text_message("Scavio API key is missing.")
            return
        params = {k: v for k, v in tool_parameters.items() if v is not None and v != ""}
        try:
            for field, cast in (("attributes", str), ("price", int)):
                if field in params:
                    params[field] = _as_list(params[field], cast)
        except ValueError:
            yield self.create_text_message(
                "attributes, price: expected a comma-separated list."
            )
            return
        try:
            data = ScavioClient(credential).yelp.search(**params)
        except Exception as exc:  # surface errors to the agent instead of crashing
            yield self.create_text_message(f"Scavio request failed: {exc}")
            return
        yield self.create_json_message(data)
