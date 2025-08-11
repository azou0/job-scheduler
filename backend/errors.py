class JobExecutionError(Exception):
    def __init__(self, job_id: int, message: str = "Job execution failed") -> None:
        self.job_id = job_id
        super().__init__(message)