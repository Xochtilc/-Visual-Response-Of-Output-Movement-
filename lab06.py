dict_music_notes_C = {
"C0": 16.35, "C1": 32.70, "C2": 65.41, "C3": 130.81,
"C4": 261.63, "C5": 523.25, "C6": 1046.50, "C7": 2093.00, "C8": 4186.00
}

dict_music_notes_C_hash = {
"C#0": 17.32, "C#1": 34.65, "C#2": 69.30, "C#3": 138.59,
"C#4": 277.18, "C#5": 554.37, "C#6": 1108.73, "C#7": 2217.46, "C#8": 4434.92
}

dict_music_notes_D = {
"D0": 18.35, "D1": 36.71, "D2": 73.42, "D3": 146.83,
"D4": 293.66, "D5": 587.33, "D6": 1174.66, "D7": 2349.32, "D8": 4698.63
}

dict_music_notes_D_hash = {
"D#0": 19.45, "D#1": 38.89, "D#2": 77.78, "D#3": 155.56,
"D#4": 311.13, "D#5": 622.25, "D#6": 1244.51, "D#7": 2489.02, "D#8": 4978.03
}

dict_music_notes_E = {
"E0": 20.60, "E1": 41.20, "E2": 82.41, "E3": 164.81,
"E4": 329.63, "E5": 659.25, "E6": 1318.51, "E7": 2637.02, "E8": 5274.04
}

dict_music_notes_F = {
"F0": 21.83, "F1": 43.65, "F2": 87.31, "F3": 174.61,
"F4": 349.23, "F5": 698.46, "F6": 1396.91, "F7": 2793.83, "F8": 5587.65
}

dict_music_notes_F_hash = {
"F#0": 23.12, "F#1": 46.25, "F#2": 92.50, "F#3": 185.00,
"F#4": 369.99, "F#5": 739.99, "F#6": 1479.98, "F#7": 2959.96, "F#8": 5919.91
}

dict_music_notes_G = {
"G0": 24.50, "G1": 49.00, "G2": 98.00, "G3": 196.00,
"G4": 392.00, "G5": 783.99, "G6": 1567.98, "G7": 3135.96, "G8": 6271.93
}

dict_music_notes_G_hash = {
"G#0": 25.96, "G#1": 51.91, "G#2": 103.83, "G#3": 207.65,
"G#4": 415.30, "G#5": 830.61, "G#6": 1661.22, "G#7": 3322.44, "G#8": 6644.88
}

dict_music_notes_A = {
"A0": 27.50, "A1": 55.00, "A2": 110.00, "A3": 220.00,
"A4": 440.00, "A5": 880.00, "A6": 1760.00, "A7": 3520.00, "A8": 7040.00
}

dict_music_notes_A_hash = {
"A#0": 29.14, "A#1": 58.27, "A#2": 116.54, "A#3": 233.08,
"A#4": 466.16, "A#5": 932.33, "A#6": 1864.66, "A#7": 3729.31, "A#8": 7458.62
}

dict_music_notes_B = {
"B0": 30.87, "B1": 61.74, "B2": 123.47, "B3": 246.94,
"B4": 493.88, "B5": 987.77, "B6": 1975.53, "B7": 3951.07, "B8": 7902.13
}

dicts = [
dict_music_notes_C, dict_music_notes_C_hash, dict_music_notes_D, dict_music_notes_D_hash,
dict_music_notes_E, dict_music_notes_F, dict_music_notes_F_hash, dict_music_notes_G,
dict_music_notes_G_hash, dict_music_notes_A, dict_music_notes_A_hash, dict_music_notes_B
]
lengths = []
for d in dicts:
    lengths.append(len(d))

if all(l == 9 for l in lengths):
    print("All dictionary lengths are the same and equal to 9")
else:
    print("Error")

total = 0
for l in lengths:
    total = total + l
print("The total number of frequencies in all my dictionaries are", total)

print("Enter notes separated by spaces:")
user_freq = input()
print("Enter weights separated by spaces:")
user_weights = input()
list_notes = user_freq.split()
list_weights = user_weights.split()
for i in range(len(list_weights)):
    list_weights[i] = float(list_weights[i])
print("Notes:", list_notes)
print("Weights:", list_weights)
if len(list_notes) != len(list_weights):
    print("Lengths not the same")
    exit()

all_notes = {}
for d in dicts:
    all_notes.update(d)

freq_values = []
for note in list_notes:
    if note in all_notes:
        freq_values.append(all_notes[note])
    else:
        print("Note not found:", note)
        exit()
print("Frequencies:", freq_values)
weighted_freq = []
for i in range(len(freq_values)):
    w = freq_values[i] * list_weights[i]
    weighted_freq.append(w)
print("Weighted:", weighted_freq)
for f in weighted_freq:
    if f < 50 or f > 12000:
        print("Unsafe frequencies")
        exit()
import time
try:
    import winsound
    for f in weighted_freq:
        winsound.Beep(int(f), 1000)
        time.sleep(0.5)
except:
    print("Cannot play sound")
