from datetime import datetime


class PipelineService:

    def __init__(self):
        self.is_running = False
        self.last_run = None
        self.last_status = "Not started"

    def get_status(self):
        return {
            "is_running": self.is_running,
            "last_run": self.last_run,
            "last_status": self.last_status
        }