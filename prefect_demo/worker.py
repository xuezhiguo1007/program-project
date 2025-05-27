"""
Worker module for Prefect distributed task scheduling demo.
"""

import os
import logging
import argparse
import subprocess
from typing import List, Optional, Dict, Any

logger = logging.getLogger(__name__)


def create_worker_pool(
    name: str,
    worker_type: str = "process",
    work_queues: Optional[List[str]] = None,
) -> None:
    """
    Create a worker pool using Prefect CLI.
    
    Args:
        name: Name of the worker pool
        worker_type: Type of worker (process, kubernetes, etc.)
        work_queues: List of work queue names to pull from
    """
    logger.info(f"Creating worker pool: {name} of type {worker_type}")
    
    # Default work queues if none provided
    if work_queues is None:
        work_queues = ["default"]
    
    # Create the worker pool using Prefect CLI
    cmd = ["prefect", "worker-pool", "create", name, "--type", worker_type]
    
    logger.info(f"Running command: {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode != 0:
        logger.error(f"Failed to create worker pool: {result.stderr}")
        raise RuntimeError(f"Failed to create worker pool: {result.stderr}")
    
    # Create work queues if needed
    for queue in work_queues:
        queue_cmd = ["prefect", "work-queue", "create", queue, "--pool", name]
        logger.info(f"Running command: {' '.join(queue_cmd)}")
        result = subprocess.run(queue_cmd, capture_output=True, text=True)
        
        if result.returncode != 0:
            logger.error(f"Failed to create work queue: {result.stderr}")
            raise RuntimeError(f"Failed to create work queue: {result.stderr}")


def start_worker(
    pool_name: str,
    work_queues: List[str] = None,
    prefect_api_url: Optional[str] = None,
    worker_config: Optional[Dict[str, Any]] = None,
) -> None:
    """
    Start a worker process using Prefect CLI.
    
    Args:
        pool_name: Name of the worker pool to join
        work_queues: List of work queue names to pull from
        prefect_api_url: URL for the Prefect API
        worker_config: Additional worker configuration
    """
    # Set Prefect API URL if provided
    if prefect_api_url:
        os.environ["PREFECT_API_URL"] = prefect_api_url
    
    # Default work queues if none provided
    if work_queues is None:
        work_queues = ["default"]
    
    logger.info(f"Starting worker for pool '{pool_name}' with queues: {work_queues}")
    
    # Start the worker using Prefect CLI
    cmd = ["prefect", "worker", "start", "--pool", pool_name]
    
    # Add work queues if specified
    for queue in work_queues:
        cmd.extend(["--work-queue", queue])
    
    # Add additional worker config
    if worker_config:
        if "max_concurrent_tasks" in worker_config:
            cmd.extend(["--limit", str(worker_config["max_concurrent_tasks"])])
    
    logger.info(f"Running command: {' '.join(cmd)}")
    
    # Start the worker - this blocks until the worker is stopped
    subprocess.run(cmd)


def run_worker_from_args(args: argparse.Namespace) -> None:
    """
    Run a worker from command line arguments.
    
    Args:
        args: Command line arguments
    """
    # Configure logging
    logging.basicConfig(
        level=logging.INFO if not args.debug else logging.DEBUG,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    )
    
    # Start worker
    start_worker(
        pool_name=args.pool_name,
        work_queues=args.queues,
        prefect_api_url=args.api_url,
        worker_config={
            "max_concurrent_tasks": args.max_tasks,
        },
    )
