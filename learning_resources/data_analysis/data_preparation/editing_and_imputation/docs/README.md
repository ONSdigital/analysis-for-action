# **Editing and Imputation** code examples
This folder contains example code to accompany the Analysis for Action Editing and Imputation guidance. The examples demonstrate how selected data editing and imputation methods can be implemented in practice and are intended to support users in applying the concepts introduced in the guidance.

The code has been developed primarily as an introductory learning resource and is aimed at users with a beginner to intermediate level of coding experience.

Please note: This code is provided for demonstration and learning purposes only. Users should adapt and test any code appropriately before applying to their own data.

The code examples are available in both Python and R formats.

## Files and locations
The folder contains the following key components:

```text
├── R/
│   ├── Preparation_and_editing_code.Rmd
│   ├── Imputation_code.Rmd
│   └── R_exercise_solutions.Rmd
│
└── Python/
    ├── Preparation_and_editing_code.ipynb  [To be developed]
    └── Imputation_code.ipynb               [To be developed]
    └── python_exercise_solutions.ipynb     [To be developed]
```

The code examples for this unit can be found in the `python` and `R` folders within this unit's directory. Both folders contain the same set of example files, but in different programming languages. Choose the appropriate folder based on your preferred programming language.

## Contents
- Preparation_and_editing: inspect, standardise, deduplicate and validate the survey data, then apply auditable corrections
[Python](../python/Preparation_and_editing.ipynb), [R](../R/Preparation_and_editing.Rmd)
- Imputation_code: explore mean, deterministic/stochastic regression, random/sequential hot deck and mixed-type Gower KNN imputation, including custom functions and flags.
[Python](../python/Imputation_code.ipynb), [R](../R/Imputation_code.Rmd)
- exercise_solutions: worked solutions and a full comparison of the cleaned data against the supplied reference
[Python](../python/python_exercise_solutions.ipynb), [R](../R/R_exercise_solutions.Rmd)

## Running Python Code examples
To run the Python code examples, follow these steps:
1. Ensure you have followed the setup instructions in the [README.md](../../../README.md) file to configure your Python environment.
2. Navigate to the `learning_resources/data_analysis/data_preparation/editing_and_imputation/python/` directory.
3. Choose and open the desired notebook located in this folder using Jupyter Notebook or JupyterLab.
4. Run the notebook cells sequentially to execute the code examples.
5. Refer to the troubleshooting section below if you encounter any issues.

## Running R Code examples
To run the R code examples, follow these steps:
1. Ensure you have followed the setup instructions in the [README.md](../../../README.md) file to configure your R environment.
2. Navigate to the `learning_resources/data_analysis/data_preparation/editing_and_imputation/R/` directory.
3. Choose and open the desired R Markdown file located in this folder using RStudio.
4. Either:
- Run the code chunks sequentially, or,
- Knit the R Markdown document to execute the code blocks and generate the output.
- The following packages should be installed for the Rmd code:
    * `tidyverse`
    * `editrules`
    * `deducorrect`
    * `VIM`
    * `mice`
    * `lattice`
    * `lme4`
    * `igraph`
    * `here`
5. Refer to the troubleshooting section below if you encounter any issues.

## Troubleshooting
If you encounter any issues running the code examples, consider the following troubleshooting steps:
- Ensure you have followed the setup instructions in the [README.md](../../../README.md) file including `pip install -r requirements.txt`.
- Run code from top to bottom to ensure all dependencies are met.
- Restart the notebook kernel and clear all outputs (at the top of the notebook, select "Kernel" > "Restart & Clear Outputs").
- For more detailed troubleshooting guidance, refer to the [troubleshooting document]([PLACEHOLDER])
