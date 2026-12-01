This repository showcases legacy statistical code into a Reproducible Analytical Pipeline (RAP). It was originally used as the data engineering pipeline for the Office for National Statistics' (ONS) COVID-19 and Respiratory Infections Survey (CRIS).

Although this version is no longer in use, it remains a valuable example of how to modernise existing codebases using RAP principles.

This repository is intended as a learning resource and should be used in conjunction with the Analysis for Action: CIS Households RAP learning resource.

> An edited version of the original README is included below. It has been simplified and shortened to focus on key concepts.
**Please note: This codebase is not functional and is provided for demonstration purposes only.**

The Original README follows below.

---

<img src="https://github.com/datasciencecampus/awesome-campus/blob/master/ons_logo.png">

![Python Version](https://img.shields.io/badge/Python-3.6.8-blue.svg)
[![PySpark version](https://img.shields.io/badge/PySpark-2.4-blue)](https://spark.apache.org/docs/latest/api/python/)
[![black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/ambv/black)
[![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit&logoColor=white)](https://github.com/pre-commit/pre-commit)
[![status: active](https://github.com/GIScience/badges/raw/master/status/active.svg)](https://github.com/GIScience/badges#active)

# CIS Households

This repository contains the data engineering pipeline for the Office for National Statistics' [COVID-19 and Respiratory Infections Survey (CRIS)](https://www.ons.gov.uk/surveys/informationforhouseholdsandindividuals/householdandindividualsurveys/covid19andrespiratoryinfectionssurveycris/aboutthestudy).

This pipeline was developed and used in production for the predecessor survey to CRIS, the [Coronavirus (COVID-19) Infection Survey (CIS)](https://www.ons.gov.uk/peoplepopulationandcommunity/healthandsocialcare/conditionsanddiseases/bulletins/coronaviruscovid19infectionsurveypilot/previousReleases), and is in the process of being updated for CRIS.

**A note around terminology:** 'PMH' and 'CRIS' are used interchangeably throughout this repository, but both refer to the successor to CIS.

**Please note that this project is open for external reuse and review but closed for contribution.**

# Workflow

The overall pipeline takes the raw responses data from survey participants, combines these with the historical data from previous CIS and CRIS participant responses, applies any necessary transformations and generates an output data file for passing to a separate analysis pipeline.

The pipeline is designed to be executed on a Spark cluster within a secure ONS infrastructure (DAP). All input and output data is strictly contained within that secure environment.

The pipeline is structured by a series of defined "stages" which group functional chunks of code together. The sequential ordering of stages is controlled by configuration YAML files - allowing the execution of a particular stage to be adjusted and toggled on and off as desired. These configuration files are stored within the secure environment and are necessary to successfully execute this code.

The following diagram provides a high level overview of these pipeline stages for CRIS.

```mermaid
flowchart TD
    data_1[(Raw\nParticipant\nData)] --> SP_1[Copy Table]
    data_2[(CIS/CRIS\nHistorical\nData)] --> SP_3
    SP_1--> SP_2[Lookup CSVs to Tables]
    SP_2 --> IOP_1(CRIS ETL)
    IOP_1 --> IOP_2(Participant ETL)
    IOP_2 --> SP_3[Union Historical Visits]
    SP_3 --> SP_4[Join Participant ID]
    SP_4 --> TA_1{{Visit Transforms}}
    TA_1 --> TA_2{{Job Transforms}}
    TA_2 --> TA_3{{Demographic Transforms}}
    TA_3 --> TA_4{{Filter Dataframe}}
    TA_4 --> SP_5[Validate Survey Responses]
    SP_5 --> IOP_3(Output Report)
    IOP_3 --> IOP_4(Export Report)
    SP_5 --> IOP_5(Export Data to Analysis)
    subgraph Legend
          direction LR
        start1[ ] --> SP[Supporting Process] --> stop1[ ]
        start2[ ] --> IOP(Input/Output Process) --> stop2[ ]
        start3[ ] --> TA{{Transform Actions}} --> stop3[ ]
        DAT[(Input Data)] --> stop4[ ]
    end
classDef green fill:#2FAD43,stroke:#333,stroke-width:4px,color:#fff;
classDef red fill:#CA3434,stroke:#333,stroke-width:4px,color:#fff;
classDef blue fill:#2F6AAD,stroke:#333,stroke-width:4px,color:#fff;
classDef data fill:#E9E074,stroke:#333,stroke-width:4px;
classDef empty height:0px;
class SP,SP_1,SP_2,SP_3,SP_4,SP_5 green
class IOP,IOP_1,IOP_2,IOP_3,IOP_4,IOP_5 red
class TA,TA_1,TA_2,TA_3,TA_4 blue
class start1,start2,start3,stop1,stop2,stop3,stop4 empty
class data_1,data_2,DAT data
```
