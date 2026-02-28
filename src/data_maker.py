import socket
import json
from game_state import GameState
#from bot import fight
import sys
from bot import Bot
def connect(port):
    #For making a connection with the game
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(("127.0.0.1", port))
    server_socket.listen(5)
    (client_socket, _) = server_socket.accept()
    print ("Connected to game!")
    return client_socket

def send(client_socket, command):
    #This function will send your updated command to Bizhawk so that game reacts according to your command.
    command_dict = command.object_to_dict()
    pay_load = json.dumps(command_dict).encode()
    client_socket.sendall(pay_load)

def receive(client_socket):
    #receive the game state and return game state
    pay_load = client_socket.recv(4096)
    input_dict = json.loads(pay_load.decode())
    game_state = GameState(input_dict)

    return game_state

import csv


# this function is written to write the data into the csv files
def past_data(lis1,lis2):
    
    with open('../data/data_1.csv', mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(lis1)
        
        
    with open('../data/data_2.csv', mode='a', newline='') as file1:
        writer = csv.writer(file1)
        writer.writerows(lis2)
    
    
    
    

def main():
    if (sys.argv[1] == '1'):
        client_socket = connect(9999)
    elif (sys.argv[1] == '2'):
        client_socket = connect(10000)
    
    current_game_state = None
    bot = Bot()
    
    main_list_train = []
    main_list_target = []
    while (current_game_state is None) or (not current_game_state.is_round_over):
        current_game_state = receive(client_socket)
        
       # this will get all the key value pairs in the player 1
        p1 = vars(current_game_state.player1)
        
        data_list = []
        
        for key in p1:
            
            # print(key)
            if key == 'player_id':
                continue
                
            if key == 'player_buttons':
                continue
                
            data_list.append(p1[key])
            
                
            
       # this will get the player one buttons dictionary
        p1_buttons = vars(current_game_state.player1.player_buttons)
        
        for key in p1_buttons:
                
            data_list.append(p1_buttons[key])
            
        
        
        

        # # print("Player 2:")
        p2 = vars(current_game_state.player2)
        
        # # print("Player 2 Buttons:")
        p2_buttons = vars(current_game_state.player2.player_buttons)
        
        for key in p2:
            
            if key == 'player_id':
                continue
                
            if key == 'player_buttons':
                continue
                
            data_list.append(p1[key])
            
                
        
        for key in p2_buttons:
                
            data_list.append(p2_buttons[key])
            
      
        
        data_list.append(current_game_state.timer)
        data_list.append(current_game_state.fight_result)
        data_list.append(current_game_state.has_round_started)
        data_list.append(current_game_state.is_round_over)
        
        
        data_list_target = []

    
        bot_command = bot.fight(current_game_state, sys.argv[1])
        
        out = vars(bot_command.player_buttons)
        
        for key in out:
            data_list_target.append(out[key])
        
     
        
        
        
        main_list_train.append(data_list)
        main_list_target.append(data_list_target)
        
        
        send(client_socket, bot_command)
        
    # print('meo')
    
    if not main_list_target and not main_list_train:
        print('empty list not passed')
    else:
        past_data(main_list_train,main_list_target)
        
    print('data loaded to file')



if __name__ == '__main__':
   main()



