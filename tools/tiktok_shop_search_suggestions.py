from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage
from scavio import ScavioClient


class TiktokShopSearchSuggestionsTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        api_key = self.runtime.credentials.get("scavio_api_key")
        if not api_key:
            yield self.create_text_message("Scavio API key is missing.")
            return
        params = {k: v for k, v in tool_parameters.items() if v is not None and v != ""}
        try:
            data = ScavioClient(api_key=api_key).tiktok_shop.search_suggestions(**params)
        except Exception as exc:  # surface errors to the agent instead of crashing
            yield self.create_text_message(f"Scavio request failed: {exc}")
            return
        yield self.create_json_message(data)
