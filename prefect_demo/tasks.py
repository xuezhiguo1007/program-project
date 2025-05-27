"""
Tasks module for Prefect distributed task scheduling demo.
"""

import time
import random
from typing import Dict, Any, Optional
import logging

from prefect import task

logger = logging.getLogger(__name__)


@task(retries=3, retry_delay_seconds=5)
def process_data(data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Process the provided data.
    
    Args:
        data: Input data dictionary
        
    Returns:
        Processed data dictionary
    """
    logger.info(f"Processing data: {data}")
    # Simulate processing time
    time.sleep(random.uniform(1, 3))
    
    # Add processed timestamp and other metadata
    result = data.copy()
    result["processed"] = True
    result["processing_time"] = time.time()
    
    return result


@task
def validate_data(data: Dict[str, Any]) -> bool:
    """
    Validate the input data.
    
    Args:
        data: Data to validate
        
    Returns:
        True if data is valid, False otherwise
    """
    logger.info(f"Validating data: {data}")
    # Simulate validation work
    time.sleep(random.uniform(0.5, 1.5))
    
    # Simple validation logic
    required_fields = ["id", "value"]
    return all(field in data for field in required_fields)


@task(retries=2)
def fetch_external_data(url: str, timeout: Optional[int] = 10) -> Dict[str, Any]:
    """
    Fetch data from an external API.
    
    Args:
        url: URL to fetch data from
        timeout: Request timeout in seconds
        
    Returns:
        Fetched data
    """
    logger.info(f"Fetching data from: {url}")
    # Simulate some random failures to demonstrate retries
    if random.random() < 0.2:
        raise Exception("Random failure in external API call")
    
    # Simulate API call
    time.sleep(random.uniform(0.5, 2))
    
    # For demo purposes, return dummy data
    return {
        "id": random.randint(1000, 9999),
        "value": random.random() * 100,
        "timestamp": time.time(),
        "source": url
    }


@task
def store_results(data: Dict[str, Any]) -> str:
    """
    Store processed results.
    
    Args:
        data: Data to store
        
    Returns:
        Storage reference ID
    """
    logger.info(f"Storing results: {data}")
    # Simulate storage operation
    time.sleep(random.uniform(0.5, 1.5))
    
    # Generate a reference ID
    reference_id = f"ref-{random.randint(10000, 99999)}"
    
    return reference_id
