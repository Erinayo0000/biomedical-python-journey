dna = input("Enter a DNA sequence: ").strip().upper()
def validate_dna(sequence):
    for nucleotide in sequence:
        if nucleotide not in {'A', 'T', 'C', 'G'}:
            return False
    return True
def transcribe_dna(sequence):
    rna = sequence.replace('T', 'U')
    return rna
def translate_rna(rna_sequence):
    codon_table = {
    "AUG": "M",
    "UUU": "F",
    "UUC": "F",
    "UUA": "L",
    "UUG": "L",
    "UAA": "STOP",
    "UAG": "STOP",
    "UGA": "STOP"
}
    protein = ""
    for i in range(0, len(rna_sequence), 3):
        codon = rna_sequence[i:i+3]
        amino_acid = codon_table.get(codon, "")
        if amino_acid == "STOP":
            break
        protein += amino_acid
    return protein 
if len(dna) < 3:
  print("DNA sequence is too short. Please enter a sequence with at least 3 nucleotides.")
elif validate_dna(dna):
    rna = transcribe_dna(dna)
    protein = translate_rna(rna)
    print(f"RNA Sequence: {rna}")
    print(f"Protein Sequence: {protein}")
else:
    print("Invalid DNA sequence. Please enter a sequence containing only A, T, C, and G.")

