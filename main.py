import mido
import threading
import time
midi_input_name = "Minilab3 MIDI 3"
midiportame = 'ProjectPort 6'


noteknobs = [74,71,76,77,93,18,19,16,82]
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
        for i in range(0,8):
            
            midisignal = lastknobvalues[noteknobs[i]]
            print(i+1," : ",midisignal)
            
            with mido.open_output(midiportame) as port:
                port.send(mido.Message('note_on', note=int(midisignal), velocity=100))
                
            time.sleep(1/(lastknobvalues[82]+1))
            
            with mido.open_output(midiportame) as port:
                port.send(mido.Message('note_off', note=int(midisignal), velocity=100))
    
midireaderthread = threading.Thread(target=midireader) 
midiprinterthread = threading.Thread(target=midiprinter) 
 
midireaderthread.start()
midiprinterthread.start()
