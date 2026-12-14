class Instrument: # Instrument class. A Rough class Diagram that takes in the name and type of instrument.

    def __init__(self, name, type, sound): #initializing the name and type of instrument.

        self.name = name

        self.type = type

        self.sound = sound

    def play(self): # Functiontion to play the instrument.

        print(f"{self.name} is playing.") # print statement to show that the instrument is playing.

    def type_of_instrument(self, type, brass, string, woodwind): # Function to determine the type of instrument.

        if type == "brass":

            return brass
        
        elif type == "string":

            return string
        
        elif type == "woodwind":

            return woodwind
        
    def brass_instrument(self, brass, Trumpet): # Function to determine if the instrument is a brass instrument.

        if user_input == "Trumpet":

            return "This is a brass instrument."
        
