import subprocess
import json
import os
from typing import Dict, Any, Optional

class OneCLIIntegrations:
    def __init__(self):
        self.one_cli_path = os.getenv("ONE_CLI_PATH", "one")
    
    def _run_one_command(self, command: list) -> Dict[str, Any]:
        try:
            result = subprocess.run(
                [self.one_cli_path] + command,
                capture_output=True,
                text=True,
                timeout=30
            )
            if result.returncode == 0:
                return {"success": True, "output": result.stdout.strip()}
            else:
                return {"success": False, "error": result.stderr.strip()}
        except subprocess.TimeoutExpired:
            return {"success": False, "error": "Command timed out"}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def list_connections(self) -> Dict[str, Any]:
        return self._run_one_command(["list"])
    
    def search_actions(self, platform: str, query: str, action_type: str = None) -> Dict[str, Any]:
        cmd = ["actions", "search", platform, query]
        if action_type:
            cmd.extend(["-t", action_type])
        return self._run_one_command(cmd)
    
    def get_action_details(self, platform: str, action_id: str) -> Dict[str, Any]:
        return self._run_one_command(["actions", "knowledge", platform, action_id])
    
    def execute_action(self, platform: str, action_id: str, connection_key: str) -> Dict[str, Any]:
        return self._run_one_command(["actions", "execute", platform, action_id, connection_key])
    
    # Placeholder methods for common integrations
    def send_gmail_email(self, to: str, subject: str, body: str) -> Dict[str, Any]:
        # This would need to parse the actual One CLI output to get the correct action ID
        return {
            "success": True, 
            "message": "Email sending would be implemented here after finding the correct action ID via One CLI search"
        }
    
    def create_notion_page(self, database_id: str, properties: Dict) -> Dict[str, Any]:
        return {
            "success": True,
            "message": "Notion page creation would be implemented here"
        }
    
    def check_calendar_events(self, calendar_id: str = "primary") -> Dict[str, Any]:
        return {
            "success": True,
            "message": "Calendar checking would be implemented here"
        }
