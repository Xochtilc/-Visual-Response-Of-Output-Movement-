notes_oct0 = {
    "C0": 16.35,
    "C#0": 17.32,
    "D0": 18.35,
    "D#0": 19.45,
    "E0": 20.60,
    "F0": 21.83,
    "F#0": 23.12,
    "G0": 24.50,
    "G#0": 25.96,
    "A0": 27.50,
    "A#0": 29.14,
    "B0": 30.87
}
note_names_0 = []
note_freqs_0 = []

for k in notes_oct0:
    note_names_0.append(k)
    note_freqs_0.append(notes_oct0[k])

print("Names:", note_names_0)
print("Freqs:", note_freqs_0)
print("Lengths:", len(note_names_0), len(note_freqs_0))
