from collections import namedtuple

import biotite.sequence as seq
import biotite.sequence.io.fasta as fasta

FastaRecord = namedtuple("FastaRecord", ["header", "sequence"])

def get_fasta_sequences(fasta_path: str, filter_terms: list[str]) -> list[FastaRecord]:
    """
    Reads sequences from a FASTA file.

    Args:
        fasta_path (str): Path to the FASTA file.

    Returns:
        list[FastaRecord]: A list of FastaRecord namedtuples containing headers and sequences.
    """

    found_records_by_filter: dict[str, FastaRecord] = {}

    with open(fasta_path, "r") as file:
        fasta_file = fasta.FastaFile.read(file)
        for header, record in fasta_file.items():
            for term in filter_terms:
                if f"[gene={term}]" in header:
                    if term in found_records_by_filter:
                        raise ValueError(
                            f"Duplicate record found for filter term '{term}' in header '{header}'. "
                            "Check that your filter terms are unique."
                        )
                    found_records_by_filter[term] = FastaRecord(header, record)
                    break

    if filter_terms and len(found_records_by_filter) != len(filter_terms):
        missing_terms = set(filter_terms) - set(found_records_by_filter.keys())
        raise ValueError(f"Could not find sequences for the following filter terms: {', '.join(missing_terms)}")

    return list(found_records_by_filter.values())