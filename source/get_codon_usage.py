from enum import Enum
from itertools import product

from .get_fasta_sequences import FastaRecord

class NucleotideType(str, Enum):
    DNA = "ATCG"
    RNA = "AUCG"

def combinations(characters: str, length: int):
     yield from product(*([characters] * length))

def create_codon_count_dict(length: int, nucleotide_type: NucleotideType) -> dict[str, float]:
    codon_dict = {}
    codons = combinations(nucleotide_type.value, length)
    
    # Initialize dictionary with all possible codons set to 0
    for codon in codons:
        codon_str = ''.join(codon)
        codon_dict[codon_str] = 0
        
    return codon_dict

def get_codon_usage(sequences: list[FastaRecord], nucleotide_type: NucleotideType) -> dict[str, float]:
    codon_count = create_codon_count_dict(3, nucleotide_type)

    for record in sequences:
        sequence = record.sequence
        # Ensure the sequence length is a multiple of 3
        is_valid_length = len(sequence) % 3 == 0
        if not is_valid_length:
            print(f"Warning: Sequence length {len(sequence)} is not a multiple of 3. Truncating excess nucleotides.")
            
        for i in range(0, len(sequence) - len(sequence) % 3, 3):
            codon = sequence[i:i+3]
            if codon in codon_count:
                codon_count[codon] += 1
            else:
                print(f"Warning: Found invalid codon '{codon}' in sequence. Skipping.")

    # Normalize counts to frequencies per 1000 codons
    total_codons = sum(codon_count.values())
    if total_codons > 0:
        for codon in codon_count:
            codon_count[codon] = (codon_count[codon] / total_codons) * 1000
            
    return codon_count

