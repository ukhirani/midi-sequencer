
import mido
import time

midi_output_name = "Midi Through Port-0"

with mido.open_output(midi_output_name) as outport:
    print("Sending test notes...")
    outport.send(mido.Message('note_on', note=60, velocity=100))
    time.sleep(0.5)
    outport.send(mido.Message('note_off', note=60, velocity=100))

print("Done")

