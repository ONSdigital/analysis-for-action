import os
import traceback
from contextlib import contextmanager
from datetime import datetime
from typing import List

import cishouseholds.pipeline.pipeline_stages  # noqa: F401
from cishouseholds.hdfs_utils import cleanup_checkpoint_dir
from cishouseholds.log import SplunkLogger
from cishouseholds.pipeline.config import get_config
from cishouseholds.pipeline.load import add_run_log_entry, add_run_status
from cishouseholds.pipeline.logging import check_survey_table_lengths
from cishouseholds.pipeline.pipeline_stages import pipeline_stages
from cishouseholds.pyspark_utils import (
    get_or_create_spark_session,
    get_spark_application_id,
    get_spark_ui_url,
)
from cishouseholds.validate import validate_config_stages


def run_from_config():
    """
    Run ordered pipeline stages, from pipeline configuration. Config file location must be
    specified in the environment variable ``PIPELINE_CONFIG_LOCATION``.
    ``function`` and ``run`` are essential keys for each stage. All other key value pairs
    are passed to the function. An example stage is configured:
    stages:
    - function: process_csv
      run: True
      resource_path: "path_to.csv"
    """
    os.environ["deployment"] = "hdfs"

    spark = get_or_create_spark_session()
    config = get_config()
    stages_to_run = config["run"]

    spark.sparkContext.setCheckpointDir(config["storage"]["checkpoint_directory"])

    check_dependencies(stages_to_run, config["stages"])

    validate_config_stages(
        pipeline_stage_functions=pipeline_stages,
        stages_to_run=stages_to_run,
        stages_config=config["stages"],
    )

    pipeline_version = cishouseholds.__version__

    run_datetime = datetime.now()
    splunk_logger = SplunkLogger(config.get("splunk_log_directory"))

    with spark_description_set("adding run log entry"):
        run_id = add_run_log_entry(run_datetime)
    print(f"Run ID: {run_id}")  # functional
    with spark_description_set("adding run status"):
        add_run_status(run_id, "started")
    pipeline_error_count = None

    try:
        print(f"Spark UI: {get_spark_ui_url()}")  # functional
        print(f"Spark application ID: {get_spark_application_id()}")  # functional
        print(f"cishouseholds version number: {pipeline_version}")  # functional
        splunk_logger.log(status="start")

        pipeline_error_count = run_pipeline_stages(
            stages_to_run,
            config["stages"],
            run_id,
            splunk_logger,
            config.get("retry_times_on_fail", 0),
            config.get("retry_wait_time_seconds", 0),
        )
    except Exception as e:
        exception_text = traceback.format_exc()
        with spark_description_set("adding run status"):
            add_run_status(run_id, "errored", "run_from_config", exception_text)
        splunk_logger.log(
            status="error",
            error_stage="run_from_config",
            error_message=repr(e),
        )
        raise e
    finally:
        # clean up check-pointed files
        cleanup_checkpoint_dir(spark)

    run_time = (datetime.now() - run_datetime).total_seconds()

    try:
        check_survey_table_lengths()
    except ValueError as e:
        add_run_status(run_id, "Error in cleanup", "cleanup", e)
        pipeline_error_count += 1

    print(
        f"\nPipeline run completed in: {run_time//60:.0f} minute(s) and "
        f"{run_time % 60:.1f} second(s)"
    )  # functional
    if pipeline_error_count != 0:
        with spark_description_set("adding run status"):
            add_run_status(run_id, "finished with errors")
        splunk_logger.log(status="failure", stage_error_count=pipeline_error_count)
        raise ValueError(f"Pipeline finished with {pipeline_error_count} stage(s) erroring.")
    with spark_description_set("adding run status"):
        add_run_status(run_id, "finished")

    cleanup_checkpoint_dir(spark)
    splunk_logger.log(status="success")


def check_dependencies(stages_to_run, stages_config):
    """
    Function added for example purposes
    """
    ...


@contextmanager
def spark_description_set(description):
    """
    Function added for example purposes
    """
    ...


def run_pipeline_stages(
    pipeline_stage_list: List[str],
    stage_configs: dict,
    run_id: int,
    splunk_logger: SplunkLogger,
    retry_count: int = 1,
    retry_wait_time: int = 1,
):
    """
    Function added for example purposes
    """
    ...


if __name__ == "__main__":
    run_from_config()
