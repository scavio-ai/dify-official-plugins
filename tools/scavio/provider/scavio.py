from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.entities.tool import ToolInvokeMessage
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

from tools.scavio_search import ScavioSearchTool


class ScavioProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        """
        Validate the credentials by running a minimal Scavio search.
        A non-text (JSON) first result indicates the key is valid.
        """
        if not credentials.get("scavio_api_key"):
            raise ToolProviderCredentialValidationError("Scavio API key is missing.")

        try:
            tool = ScavioSearchTool.from_credentials(credentials)
            result_generator = tool.invoke(tool_parameters={"query": "dify ai"})
            first_result = next(result_generator)

            if first_result.type == ToolInvokeMessage.MessageType.TEXT:
                raise ToolProviderCredentialValidationError(str(first_result.message))

        except StopIteration:
            raise ToolProviderCredentialValidationError(
                "Validation check failed: tool invocation produced no output."
            )
        except Exception as e:
            if isinstance(e, ToolProviderCredentialValidationError):
                raise e
            raise ToolProviderCredentialValidationError(
                f"An unexpected error occurred during validation: {str(e)}"
            )
