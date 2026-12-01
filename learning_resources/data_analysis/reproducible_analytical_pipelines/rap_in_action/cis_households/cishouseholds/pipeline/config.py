import functools
import os
from typing import Any, List, Union


@functools.lru_cache(maxsize=1)
def get_config() -> dict:
    """Read YAML config file from path specified in PIPELINE_CONFIG_LOCATION environment variable"""
    configs: List[Any] = []
    modified_config = {}

    for conifg_location_name in ["PIPELINE_CONFIG_LOCATION", "MASTER_CONFIG_LOCATION"]:
        config_location = os.environ.get(conifg_location_name)
        if config_location is None:
            configs.append({})
            print(
                f"WARNING: {conifg_location_name} environment variable should be set to "
                "the config file path or passed to `run_from_config`."
                " An empty dictionary will be used by default for this run."
            )  # functional
        else:
            configs.append(get_secondary_config(config_location))

    modified_config = {k: v for k, v in configs[1].items()}
    for section_name, section_config in configs[0].items():
        if type(section_config) == dict and section_name != "run":  # noqa: E721
            for key, val in section_config.items():
                if (
                    key in modified_config[section_name]
                    and type(modified_config[section_name][key]) == dict  # noqa: E721
                ):
                    modified_config[section_name][key].update(val)
                else:
                    modified_config[section_name][key] = val

        else:
            modified_config[section_name] = section_config

    return modified_config


def get_secondary_config(location) -> Union[dict, None]:  # type: ignore
    """
    Function added for example purposes
    """
    ...
