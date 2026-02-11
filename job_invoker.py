# Complete working end-to-end Databricks Job Invoker
# Just copy and paste - ready to use!

from databricks.sdk import WorkspaceClient
from typing import Any, Dict, Optional
import time
import json

class JobInvoker:
    """Generic job invoker - pass parameters like calling an API"""
    
    def __init__(self):
        self.ws = WorkspaceClient()
    
    def invoke(self, job_id: int, parameters: Dict[str, Any], wait: bool = True, timeout: int = 3600) -> Dict[str, Any]:
        """
        Trigger a job with parameters
        
        Args:
            job_id: Databricks job ID
            parameters: Dict of parameters to pass
            wait: Wait for job completion
            timeout: Timeout in seconds
        
        Returns:
            Result dictionary with run_id and status
        """
        try:
            # Submit job run
            run = self.ws.jobs.submit_run(
                job_id=job_id,
                notebook_params=parameters,
                timeout_seconds=timeout
            )
            run_id = run.run_id
            print(f"✓ Job submitted | Run ID: {run_id}")
            
            if not wait:
                return {"run_id": run_id, "status": "SUBMITTED"}
            
            # Wait for completion
            start = time.time()
            while True:
                elapsed = time.time() - start
                if elapsed > timeout:
                    return {"run_id": run_id, "status": "TIMEOUT"}
                
                run_info = self.ws.jobs.get_run(run_id=run_id)
                state = run_info.state
                
                print(f"  Status: {state} ({int(elapsed)}s)")
                
                if state in ["TERMINATED", "SKIPPED", "INTERNAL_ERROR"]:
                    return {
                        "run_id": run_id,
                        "status": state,
                        "message": run_info.state_message,
                        "elapsed": int(elapsed)
                    }
                
                time.sleep(5)
        
        except Exception as e:
            return {"run_id": None, "status": "ERROR", "error": str(e)}


# ============ EXAMPLES ============

# Example 1: Simple LLM invocation
invoker = JobInvoker()

result = invoker.invoke(
    job_id=123,  # Replace with your job ID
    parameters={
        "model": "gpt-4",
        "prompt": "What is machine learning?",
        "temperature": 0.7
    },
    wait=True
)
print(f"Result: {result}\n")


# Example 2: Data processing job
result2 = invoker.invoke(
    job_id=124,
    parameters={
        "input_path": "/data/raw/",
        "output_path": "/data/processed/",
        "date": "2026-02-11"
    },
    wait=True
)
print(f"Result: {result2}\n")


# Example 3: Async (fire and forget)
result3 = invoker.invoke(
    job_id=125,
    parameters={
        "task": "model_training",
        "epochs": 100
    },
    wait=False
)
print(f"Run ID: {result3['run_id']} - Check status later\n")
