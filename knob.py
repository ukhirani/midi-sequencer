
import mido

midi_input_name = "Minilab3 MIDI"

with mido.open_input(midi_input_name) as inport:
    print("Listening for any knob rotations... (Ctrl+C to quit)")
    while True:
        for msg in inport.iter_pending():
            if msg.type == 'control_change':
                print(f"Knob {msg.control} value: {msg.value}")
