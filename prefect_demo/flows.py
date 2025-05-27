"""
Flows module for Prefect distributed task scheduling demo.
"""

import logging
from typing import Dict, Any, List, Optional

from prefect import flow, get_run_logger
import subprocess
import json

from prefect_demo.tasks import (
    process_data,
    validate_data,
    fetch_external_data,
    store_results,
)

logger = logging.getLogger(__name__)


@flow(name="data_processing_flow", log_prints=True)
def data_processing_flow(
    data_source: str,
    timeout: int = 30,
    extra_params: Optional[Dict[str, Any]] = None
) -> Dict[str, Any]:
    """
    Main data processing flow.
    
    Args:
        data_source: URL or identifier for data source
        timeout: Timeout for external data fetching
        extra_params: Additional parameters for processing
        
    Returns:
        Dictionary with processing results
    """
    print(f"data_processing_flow data_source is :{data_source}, param is :{extra_params}")
    flow_logger = get_run_logger()
    flow_logger.info(f"Starting data processing flow with source: {data_source}")
    
    # Fetch data from external source
    raw_data = fetch_external_data(data_source, timeout)
    
    # Add any extra parameters to the data
    if extra_params:
        raw_data.update(extra_params)
    
    # Validate the data
    is_valid = validate_data(raw_data)
    
    results = {
        "source": data_source,
        "valid": is_valid,
        "raw_data": raw_data,
    }
    
    # Only process if data is valid
    if is_valid:
        # Process the data
        processed_data = process_data(raw_data)
        
        # Store the results
        reference_id = store_results(processed_data)
        
        # Update results
        results["processed_data"] = processed_data
        results["reference_id"] = reference_id
        results["status"] = "success"
    else:
        results["status"] = "invalid_data"
        flow_logger.warning(f"Invalid data received from {data_source}")
    
    flow_logger.info(f"Data processing flow completed with status: {results['status']}")
    return results


@flow(name="batch_processing_flow")
def batch_processing_flow(
    data_sources: List[str],
    timeout: int = 30
) -> List[Dict[str, Any]]:
    """
    Process multiple data sources in batch.
    
    Args:
        data_sources: List of data source URLs or identifiers
        timeout: Timeout for external data fetching
        
    Returns:
        List of results for each data source
    """
    flow_logger = get_run_logger()
    flow_logger.info(f"Starting batch processing for {len(data_sources)} sources")
    
    results = []
    for source in data_sources:
        # Process each source
        result = data_processing_flow(
            data_source=source,
            timeout=timeout,
            extra_params={"batch_mode": True}
        )
        results.append(result)
    
    flow_logger.info(f"Batch processing completed for {len(results)} sources")
    return results


def create_deployment(flow_func, name, cron=None, tags=None, parameters=None):
    """
    Helper function to create deployments using Prefect CLI.
    
    Args:
        flow_func: Flow function to deploy
        name: Deployment name
        cron: Optional cron schedule
        tags: Optional tags
        parameters: Optional parameters
        
    Returns:
        Deployment ID
    """
    logger.info(f"Creating deployment for flow '{flow_func.__name__}' with name '{name}'")
    
    # Build the command
    cmd = ["prefect", "deployment", "build"]
    
    # Specify the entrypoint (module:function)
    entrypoint = f"prefect_demo.flows:{flow_func.__name__}"
    cmd.extend(["--name", name, entrypoint])
    
    # Add cron schedule if provided
    if cron:
        cmd.extend(["--cron", cron])
    
    # Add tags if provided
    if tags:
        for tag in tags:
            cmd.extend(["--tag", tag])
    
    # Add parameters if provided (convert to JSON string)
    if parameters:
        params_json = json.dumps(parameters)
        cmd.extend(["--params", params_json])
    
    # Apply the deployment
    cmd.append("--apply")
    
    logger.info(f"Running command: {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode != 0:
        logger.error(f"Failed to create deployment: {result.stderr}")
        raise RuntimeError(f"Failed to create deployment: {result.stderr}")
    
    # Parse the deployment ID from the output
    # This is a simplified approach - in a real system, you'd want to parse this more robustly
    deployment_id = "unknown"
    for line in result.stdout.splitlines():
        if "Deployment ID:" in line:
            deployment_id = line.split("Deployment ID:")[-1].strip()
    
    return deployment_id
