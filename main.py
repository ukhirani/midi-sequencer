import mido
import threading
import time
midi_input_name = "Minilab3 MIDI"
midiportame = "Midi Through Port-0"

max_notes = 8 # the maximum amount of knobs that can be entered
max_params = 1 #for speed control and stuff

input_size = max_notes + max_params

noteknobs = set()

with mido.open_input(midi_input_name) as inport:
    print("Listening for any knob rotations... (Ctrl+C to quit)")
    while len(noteknobs) < input_size:
        for msg in inport.iter_pending():
            if msg.type == 'control_change':
                print(f"Knob {msg.control} value: {msg.value}")
                noteknobs.add(msg.control)


noteknobs = list(noteknobs)
noteknobs.sort()
lastknobvalues = {}
# controlknobs are remaining we have 1 2 3 4 press black button and shift button and modwheel

for i in noteknobs:
    lastknobvalues[i] = 0
    


def midireader():
    input_port = mido.open_input(midi_input_name)

    global lastknobvalues

    while True:
        for message in input_port.iter_pending():
            if message.type == 'control_change':
                knob_number = message.control
                knob_value = message.value

                if knob_number in lastknobvalues and lastknobvalues[knob_number] != knob_value:
                   # print(lastknobvalues)   
                   # print(f"Knob {knob_number}: {knob_value}")
                   # print(knob_number)
                    lastknobvalues[knob_number] = knob_value


def midiprinter():
    while(True):
        for i in range(1,9):
            
            midisignal = lastknobvalues[noteknobs[i]]
            print(i+1," : ",midisignal)
            
            with mido.open_output(midiportame) as port:
                port.send(mido.Message('note_on', note=int(midisignal), velocity=100))
                
            time.sleep(1/(lastknobvalues[noteknobs[0]]+1))
            
            with mido.open_output(midiportame) as port:
                port.send(mido.Message('note_off', note=int(midisignal), velocity=100))
    
midireaderthread = threading.Thread(target=midireader) 
midiprinterthread = threading.Thread(target=midiprinter) 
 
midireaderthread.start()
midiprinterthread.start()
