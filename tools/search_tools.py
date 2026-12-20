from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage
from scavio import ScavioClient


class SearchToolsTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        credential = self.runtime.credentials.get("scavio_api_key")
        if not credential:
            yield self.create_text_message("Scavio API key is missing.")
            return
        args: dict[str, Any] = {"query": tool_parameters.get("query") or ""}
        if tool_parameters.get("limit") not in (None, ""):
            args["limit"] = int(tool_parameters["limit"])
        try:
            data = ScavioClient(credential).tools.run_agent_tool("search_tools", args)
        except Exception as exc:  # surface errors to the agent instead of crashing
            yield self.create_text_message(f"Scavio request failed: {exc}")
            return
        yield self.create_json_message(data)
