Got it! Here’s a **generalized README** version that doesn’t mention specific mutations, just explains how to track any mutations of interest:

---

# README – Pairwise Mutation Detection & Summary

## Overview

This Python script compares a single reference amino acid sequence against multiple query sequences to identify mutations. It produces:

1. A **detailed table** of all mismatches between the reference and each query sequence.
2. A **mutation-centric summary**, showing which query files contain each mutation along with the overall % difference.

---

## Requirements

* Python 3.x
* Biopython library (`pip install biopython`)
* CSV-compatible software (Excel, LibreOffice, etc.)

---

## File Structure

* `reference_folder/` – contains **one reference sequence** in FASTA format.
* `query_folder/` – contains **query sequences** in FASTA format.
* `mutation_analysis.py` – the script.
* `pairwise_summary.csv` – output file containing detailed differences and mutation summary.

---

## How to Run

1. Open the script in your Python IDE (Spyder, VS Code, Jupyter, etc.).
2. Update the folder paths at the top of the script:

```python
ref_folder = r"C:\path\to\reference_folder"
query_folder = r"C:\path\to\query_folder"
output_csv = r"C:\path\to\pairwise_summary.csv"
```

3. Optionally, define the **mutations of interest** in the script:

```python
mutations_of_interest = ["A100T", "G250del", "L56M"]  # Example format
```

4. Run the script.

---

## Outputs

1. **Detailed Differences Table**

   * Columns:

     * `Query File` – name of the query sequence file
     * `Differences` – all mismatches or indels (e.g., `A100T`, `G250del`)
     * `% Difference` – overall difference relative to reference sequence

2. **Mutation Summary Table**

   * Columns:

     * `Mutation` – mutations tracked
     * `Files Containing Mutation (% Difference)` – query files that contain each mutation

---

## Customization

* Track any set of mutations by editing the `mutations_of_interest` list.
* `% difference` is calculated relative to the reference sequence length.
* If you prefer % difference **relative to alignment length**, modify the comparison function in the script.

---

## Notes

* Reference folder must contain **exactly one sequence**.
* Query sequences longer than the reference will include insertions in the difference calculation.
* Script assumes **amino acid sequences** (not nucleotide sequences).

---

## Contact

For questions or further modifications, contact the script author.

