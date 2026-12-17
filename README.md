 Data Cleaning and Basic Analysis of Breast Cancer Gene Expression Dataset

 Project Overview: 

  This project focuses on data cleaning, quality assessment, and basic statistical analysis of a publicly available breast cancer gene expression dataset obtained from the NCBI Gene Expression Omnibus (GEO).

  The dataset used is **GSE326778**, which contains gene expression data from patients with HR-positive/HER2-negative breast cancer.

 Dataset Information:

  * Dataset ID: GSE326778
  * Source: NCBI Gene Expression Omnibus (GEO)
  * Organism: Homo sapiens
  * Platform: GPL96 – Affymetrix Human Genome U133A Array
  * Number of samples: 1,152
  * Number of probes: 22,283
  * Data type: Normalized gene expression data

 Objectives:

  1. Assess the structure and quality of the expression matrix.
  2. Identify duplicate probe identifiers.
  3. Check for missing and invalid numerical values.
  4. Calculate basic descriptive statistics for each probe.
  5. Calculate basic descriptive statistics for each sample.
  6. Generate summary reports for further analysis.

 Tools and Technologies:

  * Python
  * Excel
  * Python libraries: pandas, NumPy, and standard Python modules

 Data Cleaning and Analysis Workflow:

  The following steps were performed:

  1. Loaded the normalized gene expression matrix.
  2. Extracted sample identifiers and probe identifiers.
  3. Checked the total number of samples and probes.
  4. Identified duplicate probe identifiers.
  5. Checked expression values for missing and invalid entries.
  6. Calculated mean, minimum, and maximum expression values for each probe.
  7. Calculated mean, minimum, and maximum expression values for each sample.
  8. Generated CSV summary files and a quality assessment report.

 Results :

  Quality Metric                   |           Result 
    Total samples                  |           1,152
    Total probes processed         |          22,283
    Unique probe IDs               |          22,283 
    Duplicate prob                 |               0 
    Valid numeric values           |      25,670,016                             
    Missing values                 |               0  
    Invalid values                 |               0           
    Data completeness              |             100%           
         

The quality assessment showed that all expression values processed were valid numerical values, with no missing or invalid entries detected.

 Output Files:

  * task2_data_cleaning.py – Python source code used for data cleaning and analysis.
  * GSE326778_probe_summary.csv – Probe-wise descriptive statistics.
  * GSE326778_sample_summary.csv – Sample-wise descriptive statistics.
  * GSE326778_task2_quality_report.txt – Summary of dataset quality checks.

 Conclusion:

  The dataset was successfully processed and assessed using Python. The analysis confirmed that the processed expression matrix contained 1,152 samples and 22,283 unique probes, with 100% completeness among the expression values examined.

  Probe-wise and sample-wise descriptive summaries were generated for further exploratory analysis.

 Limitations:

  This task focused on data cleaning, quality assessment, and descriptive statistical summaries. Differential gene expression analysis, statistical significance testing, and biological interpretation were not performed in this stage.

 Data Source:

NCBI Gene Expression Omnibus:

https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326778



**Project:** SWYNEX – Data Cleaning and Basic Analysis  
**Field:** Bioinformatics / Computational Biology
