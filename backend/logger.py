import logging
import json
import os
from datetime import datetime
from typing import Any, Dict, Optional

class EventLogger:
    """
    Centralized logger for NEXUS IDE events.
    Supports file logging and console output with structured formatting.
    """
    def __init__(self, log_dir: str = "logs"):
        self.log_dir = log_dir
        os.makedirs(self.log_dir, exist_ok=True)
        
        # Setup standard logging
        self.logger = logging.getLogger("NexusEventLogger")
        self.logger.setLevel(logging.INFO)
        
        # Prevent duplicate handlers if re-initialized
        if not self.logger.handlers:
            # Console Handler
            console_handler = logging.StreamHandler()
            console_formatter = logging.Formatter(
                '%(asctime)s | %(levelname)s | %(message)s'
            )
            console_handler.setFormatter(console_formatter)
            self.logger.addHandler(console_handler)
            
            # File Handler (Main Log)
            file_handler = logging.FileHandler(
                os.path.join(self.log_dir, "nexus_events.log"),
                encoding="utf-8"
            )
            file_formatter = logging.Formatter(
                '%(asctime)s | %(levelname)s | %(message)s'
            )
            file_handler.setFormatter(file_formatter)
            self.logger.addHandler(file_handler)

    def _format_event(self, category: str, action: str, details: Optional[Dict[str, Any]] = None) -> str:
        event_data = {
            "timestamp": datetime.now().isoformat(),
            "category": category,
            "action": action,
            "details": details or {}
        }
        return json.dumps(event_data, ensure_ascii=False)

    def log_event(self, category: str, action: str, details: Optional[Dict[str, Any]] = None, level: int = logging.INFO):
        """Generic event logger"""
        message = self._format_event(category, action, details)
        self.logger.log(level, message)

    def log_fs_event(self, action: str, path: str, success: bool = True, error: Optional[str] = None):
        """Helper for File System events"""
        details = {"path": path, "success": success}
        if error:
            details["error"] = error
        self.log_event("FS", action, details, logging.INFO if success else logging.ERROR)

    def log_api_event(self, method: str, endpoint: str, status_code: int, details: Optional[Dict[str, Any]] = None):
        """Helper for API Request events"""
        details = details or {}
        details.update({"method": method, "endpoint": endpoint, "status_code": status_code})
        self.log_event("API", f"{method} {endpoint}", details)

    def log_workflow_event(self, action: str, job_id: Optional[str] = None, details: Optional[Dict[str, Any]] = None):
        """Helper for Workflow execution events"""
        details = details or {}
        if job_id:
            details["job_id"] = job_id
        self.log_event("WORKFLOW", action, details)

    def log_error(self, context: str, error: Exception, details: Optional[Dict[str, Any]] = None):
        """Helper for general error logging"""
        details = details or {}
        details.update({"error_type": type(error).__name__, "error_msg": str(error)})
        self.log_event("ERROR", context, details, logging.ERROR)

# Global instance
nexus_logger = EventLogger()
