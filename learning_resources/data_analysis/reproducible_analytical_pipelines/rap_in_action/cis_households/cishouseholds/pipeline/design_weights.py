from typing import List

from pyspark.sql import DataFrame
from pyspark.sql.window import Window


def calculate_scaled_antibody_design_weights(
    df: DataFrame,
    column_name_to_assign: str,
    scaled_swab_design_weight_column: str,
    cis_area_window: Window,
    new_migration_to_antibody: bool,
):
    """
    Wrapper to calculate raw design weight and scale result to total population
    Parameters
    ----------
    df
    column_name_to_assign
    scaled_swab_design_weight_column
        column containing existing scaled swab design weights
    cis_area_window
        window object partitioned by cis area
    new_migration_to_antibody
        boolean indicator of whether this is the first execution of this data i.e some relevant
        hdfs tables do not yet exist
    """
    design_weight_column = "antibody_design_weight"
    if new_migration_to_antibody:
        print(
            "     Calculating antibody design weights with new migration to antibody group"
        )  # functional
        df = calculate_raw_antibody_design_weights_with_migration(
            df=df,
            column_name_to_assign="raw_antibody_design_weight",
            sample_new_previous_column="sample_new_previous",
            tranche_eligible_column="tranche_eligible_households",
            tranche_number_column="tranche_number_indicator",
            scaled_swab_design_weight_column=scaled_swab_design_weight_column,
            tranche_factor_column="tranche_factor",
            previous_design_weight_column="scaled_design_weight_antibodies_non_adjusted",
        )
        df = calculate_combined_design_weights(
            df=df,
            column_name_to_assign=design_weight_column,
            design_weight_column="raw_antibody_design_weight",
            eligible_household_count_column="number_eligible_household_sample",
            groupby_columns=["cis_area_code_20", "sample_new_previous"],
            cis_window=cis_area_window,
        )

    else:
        print(
            "     Calculating antibody design weights with no new migration to antibody group"
        )  # functional
        df = calculate_antibody_design_weights_without_migration(
            df=df,
            column_name_to_assign=design_weight_column,
            hh_design_weight_antibodies_column="scaled_design_weight_antibodies_non_adjusted",
            sample_new_previous_column="sample_new_previous",
            scaled_swab_design_weight_column=scaled_swab_design_weight_column,
        )

    df = scale_antibody_design_weights(
        df=df,
        column_name_to_assign=column_name_to_assign,
        design_weight_column_to_scale=design_weight_column,
        groupby_column="cis_area_code_20",
        household_population_column="number_of_households_by_cis_area",
    )

    return df


def calculate_raw_antibody_design_weights_with_migration(
    df: DataFrame,
    column_name_to_assign: str,
    sample_new_previous_column: str,
    tranche_eligible_column: str,
    tranche_number_column: str,
    scaled_swab_design_weight_column: str,
    tranche_factor_column: str,
    previous_design_weight_column: str,
) -> DataFrame:
    """
    Function added for example purposes
    """
    ...


def calculate_combined_design_weights(
    df: DataFrame,
    column_name_to_assign: str,
    design_weight_column: str,
    eligible_household_count_column: str,
    groupby_columns: List[str],
    cis_window: Window,
) -> DataFrame:
    """
    Function added for example purposes
    """
    ...


def calculate_antibody_design_weights_without_migration(
    df: DataFrame,
    column_name_to_assign: str,
    hh_design_weight_antibodies_column: str,
    sample_new_previous_column: str,
    scaled_swab_design_weight_column: str,
) -> DataFrame:
    """
    Function added for example purposes
    """
    ...


def scale_antibody_design_weights(
    df: DataFrame,
    column_name_to_assign: str,
    design_weight_column_to_scale: str,
    groupby_column: str,
    household_population_column: str,
):
    """
    Function added for example purposes
    """
    ...
