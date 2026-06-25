"""
Command-line interface for Prefect distributed task scheduling demo.
"""

import argparse
import logging
import sys
import subprocess
from typing import List, Optional

from prefect_demo.worker import run_worker_from_args
from prefect_demo.flows import (
    data_processing_flow,
    batch_processing_flow,
    create_deployment,
)

logger = logging.getLogger(__name__)


def setup_logging(debug: bool = False) -> None:
    """
    Set up logging configuration.

    Args:
        debug: Whether to enable debug logging
    """
    logging.basicConfig(
        level=logging.DEBUG if debug else logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    )


def parse_args(args: Optional[List[str]] = None) -> argparse.Namespace:
    """
    Parse command-line arguments.

    Args:
        args: Command-line arguments

    Returns:
        Parsed arguments
    """
    parser = argparse.ArgumentParser(
        description="Prefect distributed task scheduling demo"
    )
    subparsers = parser.add_subparsers(dest="command", help="Command to run")

    # Server command
    server_parser = subparsers.add_parser("server", help="Start Prefect server")
    server_parser.add_argument(
        "--host",
        type=str,
        default="0.0.0.0",
        help="Host to bind server to (default: 0.0.0.0)",
    )
    server_parser.add_argument(
        "--port", type=int, default=4200, help="Port to bind server to (default: 4200)"
    )
    server_parser.add_argument(
        "--debug", action="store_true", help="Enable debug logging"
    )

    # Worker command
    worker_parser = subparsers.add_parser("worker", help="Start Prefect worker")
    worker_parser.add_argument(
        "--pool-name",
        type=str,
        default="default-pool",
        help="Worker pool name (default: default-pool)",
    )
    worker_parser.add_argument(
        "--queues",
        type=str,
        nargs="+",
        default=["default"],
        help="Work queues to pull from (default: default)",
    )
    worker_parser.add_argument(
        "--api-url",
        type=str,
        help="Prefect API URL (default: from environment or config)",
    )
    worker_parser.add_argument(
        "--max-tasks",
        type=int,
        default=10,
        help="Maximum concurrent tasks (default: 10)",
    )
    worker_parser.add_argument(
        "--debug", action="store_true", help="Enable debug logging"
    )

    # Deploy command
    deploy_parser = subparsers.add_parser("deploy", help="Create Prefect deployments")
    deploy_parser.add_argument(
        "--flow",
        type=str,
        choices=["data", "batch", "all"],
        default="all",
        help="Flow to deploy (default: all)",
    )
    deploy_parser.add_argument(
        "--pool",
        type=str,
        default="default-pool",
        help="Worker pool to use (default: default-pool)",
    )
    deploy_parser.add_argument(
        "--queue",
        type=str,
        default="default",
        help="Work queue to use (default: default)",
    )
    deploy_parser.add_argument(
        "--cron", type=str, help="Cron schedule for deployment (e.g., '0 * * * *')"
    )
    deploy_parser.add_argument(
        "--debug", action="store_true", help="Enable debug logging"
    )

    # Run command
    run_parser = subparsers.add_parser("run", help="Run a flow directly")
    run_parser.add_argument(
        "--flow", type=str, choices=["data", "batch"], required=True, help="Flow to run"
    )
    run_parser.add_argument(
        "--data-source",
        type=str,
        nargs="+",
        required=True,
        help="Data source(s) to process",
    )
    run_parser.add_argument(
        "--timeout",
        type=int,
        default=30,
        help="Timeout for external data fetching (default: 30)",
    )
    run_parser.add_argument("--debug", action="store_true", help="Enable debug logging")

    return parser.parse_args(args)


def handle_server_command(args: argparse.Namespace) -> int:
    """
    Handle server command.

    Args:
        args: Parsed arguments

    Returns:
        Exit code
    """
    setup_logging(args.debug)
    logger.info(f"Starting Prefect server on {args.host}:{args.port}")

    try:
        # In Prefect 3.x, we use the prefect server CLI command
        cmd = [
            "prefect",
            "server",
            "start",
            "--host",
            args.host,
            "--port",
            str(args.port),
            "--log-level",
            "DEBUG" if args.debug else "INFO",
        ]

        logger.info(f"Running command: {' '.join(cmd)}")
        # This will block until the server is stopped
        process = subprocess.run(cmd)
        return process.returncode
    except Exception as e:
        logger.error(f"Failed to start server: {e}")
        return 1


def handle_deploy_command(args: argparse.Namespace) -> int:
    """
    Handle deploy command.

    Args:
        args: Parsed arguments

    Returns:
        Exit code
    """
    setup_logging(args.debug)

    try:
        tags = ["demo", args.pool]

        if args.flow in ["data", "all"]:
            logger.info("Creating data processing flow deployment")
            deployment = create_deployment(
                flow_func=data_processing_flow,
                name="data-processing",
                cron=args.cron,
                tags=tags,
                parameters={
                    "data_source": "https://example.com/api/data",
                    "timeout": 30,
                },
            )
            deployment_id = deployment.apply()
            logger.info(f"Created data processing deployment: {deployment_id}")

        if args.flow in ["batch", "all"]:
            logger.info("Creating batch processing flow deployment")
            deployment = create_deployment(
                flow_func=batch_processing_flow,
                name="batch-processing",
                cron=args.cron,
                tags=tags,
                parameters={
                    "data_sources": [
                        "https://example.com/api/data1",
                        "https://example.com/api/data2",
                    ],
                    "timeout": 30,
                },
            )
            deployment_id = deployment.apply()
            logger.info(f"Created batch processing deployment: {deployment_id}")

        return 0
    except Exception as e:
        logger.error(f"Failed to create deployment: {e}")
        return 1


def handle_run_command(args: argparse.Namespace) -> int:
    """
    Handle run command.

    Args:
        args: Parsed arguments

    Returns:
        Exit code
    """
    setup_logging(args.debug)

    try:
        if args.flow == "data":
            if len(args.data_source) != 1:
                logger.error("Data processing flow requires exactly one data source")
                return 1

            logger.info(
                f"Running data processing flow with source: {args.data_source[0]}"
            )
            result = data_processing_flow(
                data_source=args.data_source[0],
                timeout=args.timeout,
            )
            logger.info(f"Flow result: {result}")

        elif args.flow == "batch":
            logger.info(
                f"Running batch processing flow with {len(args.data_source)} sources"
            )
            result = batch_processing_flow(
                data_sources=args.data_source,
                timeout=args.timeout,
            )
            logger.info(f"Flow result: {result}")

        return 0
    except Exception as e:
        logger.error(f"Failed to run flow: {e}")
        return 1


def main() -> int:
    """
    Main entry point.

    Returns:
        Exit code
    """
    args = parse_args()

    if args.command == "server":
        return handle_server_command(args)
    elif args.command == "worker":
        try:
            run_worker_from_args(args)
            return 0
        except Exception as e:
            logger.error(f"Worker error: {e}")
            return 1
    elif args.command == "deploy":
        return handle_deploy_command(args)
    elif args.command == "run":
        return handle_run_command(args)
    else:
        print("Command required. Use --help for available commands.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
