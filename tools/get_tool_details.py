from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage
from scavio import ScavioClient


class GetToolDetailsTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        credential = self.runtime.credentials.get("scavio_api_key")
        if not credential:
            yield self.create_text_message("Scavio API key is missing.")
            return
        args = {"name": tool_parameters.get("name") or ""}
        try:
            data = ScavioClient(credential).tools.run_agent_tool("get_tool_details", args)
        except Exception as exc:  # surface errors to the agent instead of crashing
            yield self.create_text_message(f"Scavio request failed: {exc}")
            return
        yield self.create_json_message(data)
