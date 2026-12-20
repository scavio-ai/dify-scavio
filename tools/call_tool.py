import json
from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage
from scavio import ScavioClient


class CallToolTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        credential = self.runtime.credentials.get("scavio_api_key")
        if not credential:
            yield self.create_text_message("Scavio API key is missing.")
            return
        raw = tool_parameters.get("arguments")
        try:
            arguments = json.loads(raw) if isinstance(raw, str) and raw.strip() else (raw or {})
        except ValueError as exc:
            yield self.create_text_message(f"arguments must be a JSON object: {exc}")
            return
        if not isinstance(arguments, dict):
            yield self.create_text_message("arguments must be a JSON object, e.g. {\"query\": \"mug\"}.")
            return
        args = {"name": tool_parameters.get("name") or "", "arguments": arguments}
        try:
            data = ScavioClient(credential).tools.run_agent_tool("call_tool", args)
        except Exception as exc:  # surface errors to the agent instead of crashing
            yield self.create_text_message(f"Scavio request failed: {exc}")
            return
        yield self.create_json_message(data)
