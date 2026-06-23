from typing import Any, Generator

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from .utils import format_results, get_client


class ScavioAmazonSearchTool(Tool):
    """Amazon product search via the Scavio API."""

    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        api_key = self.runtime.credentials.get("scavio_api_key")
        if not api_key:
            yield self.create_text_message(
                "Scavio API key is missing. Please set it in the credentials."
            )
            return

        query = tool_parameters.get("query", "")
        if not query:
            yield self.create_text_message("Please input a query.")
            return

        client = get_client(self.runtime.credentials)
        kwargs: dict[str, Any] = {}
        if tool_parameters.get("domain"):
            kwargs["domain"] = tool_parameters["domain"]

        try:
            result = client.amazon.search(query, **kwargs)
        except Exception as e:
            yield self.create_text_message(f"Error occurred while searching: {str(e)}")
            return

        yield self.create_json_message(result)
        yield self.create_text_message(format_results(result))
