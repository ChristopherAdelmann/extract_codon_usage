from source.get_codon_usage import NucleotideType, get_codon_usage
from source.get_fasta_sequences import get_fasta_sequences
from source.argument_parser import ArgumentParser


def main():
    parser = ArgumentParser.get_parser()
    args = parser.parse_args()
    
    input_fasta: str = args.fasta
    output_file: str = args.output
    nucleotide_type: NucleotideType = NucleotideType[args.nucleotide_type]
    filter_terms: list[str] = args.include_feature

    filtered_sequences = get_fasta_sequences(input_fasta, filter_terms)
    codon_frequencies = get_codon_usage(filtered_sequences, nucleotide_type)

    header = f"#FASTA: {input_fasta}\n#Nucleotide Type: {nucleotide_type.name}\n#Filter Terms: {', '.join(filter_terms)}\n"

    with open(output_file, "w") as out_file:
        out_file.write(header)
        out_file.write("Codon\tFrequency_per_1000\n")
        for codon, frequency in sorted(codon_frequencies.items()):
            out_file.write(f"{codon}\t{frequency:.2f}\n")