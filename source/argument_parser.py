import argparse as ap

class ArgumentParser:
    @staticmethod
    def get_parser() -> ap.ArgumentParser:
        parser = ap.ArgumentParser(description="Extract codon usage from a FASTA file.")
        parser.add_argument("--fasta", "-i", type=str, required=True, help="Path to the input FASTA file.")
        parser.add_argument("--output", "-o", type=str, required=True, help="Path to the output file for codon usage.")
        parser.add_argument("--nucleotide_type", "-n", type=str, choices=["DNA", "RNA"], default="DNA", help="Type of nucleotides in the sequences (default: DNA).")
        parser.add_argument("--include_feature", "-f", type=str, nargs="+", default=[], help="Feature IDs to extract codons from.")
        return parser