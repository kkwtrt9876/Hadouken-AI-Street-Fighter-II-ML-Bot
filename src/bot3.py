import numpy as np
from tensorflow.keras.models import load_model

from command import Command

from buttons import Buttons



from sklearn.preprocessing import StandardScaler

import pandas as pd

import joblib

import warnings 

import warnings
warnings.ignorewarnings = True


df = pd.read_csv('../data/data_1.csv')
input_features = [
    'p1_health', 'p1_x_coord', 'p1_y_coord', 'p1_is_jumping', 'p1_is_crouching', 'p1_is_player_in_move',
    'p2_health', 'p2_x_coord', 'p2_y_coord', 'p2_is_jumping', 'p2_is_crouching', 'p2_is_player_in_move', 
    'p2_timer'
]

df = df[input_features]

scaled_features = ['p1_health',
 'p1_x_coord',
 'p1_y_coord',
 
 'p2_health',
 'p2_x_coord',
 'p2_y_coord',

 'p2_timer']

scaler_p1_health = StandardScaler()
scaler_p1_health.fit(df[['p1_health']])

scaler_p1_x_coord = StandardScaler()
scaler_p1_x_coord.fit(df[['p1_x_coord']])

scaler_p1_y_coord = StandardScaler()
scaler_p1_y_coord.fit(df[['p1_y_coord']])

scaler_p2_health = StandardScaler()
scaler_p2_health.fit(df[['p2_health']])

scaler_p2_x_coord = StandardScaler()
scaler_p2_x_coord.fit(df[['p2_x_coord']])

scaler_p2_y_coord = StandardScaler()
scaler_p2_y_coord.fit(df[['p2_y_coord']])

scaler_p2_timer = StandardScaler()
scaler_p2_timer.fit(df[['p2_timer']])


convert_features = [
   'p1_is_jumping', 'p1_is_crouching', 'p1_is_player_in_move',
    'p2_is_jumping', 'p2_is_crouching', 'p2_is_player_in_move', 
    
]




    

model_up = load_model('../models/model_p2_up.h5', compile=False)



    
class Bot:

    def __init__(self):
        #< - v + < - v - v + > - > + Y
        self.fire_code=["<","!<","v+<","!v+!<","v","!v","v+>","!v+!>",">+Y","!>+!Y"]
        self.exe_code = 0
        self.start_fire=True
        self.remaining_code=[]
        self.my_command = Command()
        self.buttn= Buttons()
        
        self.buttons_dict = {
    
            "A": False,
            "B": self.buttn.B,
            "down": self.buttn.down,
            "L": False,
            "left": self.buttn.left,
            "R": self.buttn.R,
            "right": self.buttn.right,
            "select": False,
            "start": False,
            "up": self.buttn.up,
            "X": False,
            "Y": self.buttn.Y
    
        }

    def fight(self,current_game_state,player):
        #python Videos\gamebot-competition-master\PythonAPI\controller.py 1
        if player=="1":
            
            print('meo')
            
            p1 = vars(current_game_state.player1)
        
            import numpy as np

            data_list = []

            # Get data from player 1
            p1 = vars(current_game_state.player1)
            data_list.append(scaler_p1_health.transform([[p1['health']]])[0][0])
            data_list.append(scaler_p1_x_coord.transform([[p1['x_coord']]])[0][0])
            data_list.append(scaler_p1_y_coord.transform([[p1['y_coord']]])[0][0])
            data_list.append(int(p1['is_jumping']))
            data_list.append(int(p1['is_crouching']))
            data_list.append(int(p1['is_player_in_move']))

            # Get data from player 2
            p2 = vars(current_game_state.player2)
            data_list.append(scaler_p2_health.transform([[p2['health']]])[0][0])
            data_list.append(scaler_p2_x_coord.transform([[p2['x_coord']]])[0][0])
            data_list.append(scaler_p2_y_coord.transform([[p2['y_coord']]])[0][0])
            data_list.append(int(p2['is_jumping']))
            data_list.append(int(p2['is_crouching']))
            data_list.append(int(p2['is_player_in_move']))

            # Add timer
            data_list.append(scaler_p2_timer.transform([[current_game_state.timer]])[0][0])

            print(data_list)

            # Convert to numpy array
            input_array = np.array(data_list).reshape(1, -1)

            prediction = model_up.predict(input_array)  # Returns a numpy array of shape (1, N)

            output = [float(p) > 0.5 for p in prediction[0]]
            print(output)  # Example: [True, False, True]

            
            
            self.buttn.B = output[5]
            self.buttn.down = output[1]
            
            self.buttn.left = output[3]
            self.buttn.R = output[6]
            self.buttn.right = output[2]
            
            self.buttn.up = output[0]
            
            self.buttn.Y= output[4]


                
            print(vars(self.buttn))
            
            self.my_command.player_buttons=self.buttn
            return self.my_command
            
           
            
            
        
            
        
   
