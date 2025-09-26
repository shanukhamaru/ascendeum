# snake ludo
import random

def snake_board():
    board_size=(int(input("enter the size of  grid")))**2
    players_pos={"player1":0,"player2":0,"player3":0,"player4":0}
    dice_history={player:[] for player in players_pos}
    pos_history={player:[0] for player in players_pos}
    



    def move_player(pos,roll):
        new_pos=pos+roll
        if new_pos> board_size:
            return
        return min(new_pos,board_size)
    while True:
        for player in players_pos:
            input("press enter to roll the dice")
            roll= random.randint(1,6)
            print(f"{player} rolled a {roll}")
            dice_history[player].append(roll)

            players_pos[player]= move_player(players_pos[player],roll)
            print(f"{player} is now at {players_pos[player]}")

            pos_history[player].append(players_pos[player])


            if players_pos[player]==board_size:
                print(f"{player} has won")
                print(f"match summary:  dices history {dice_history} \n and all positions are {pos_history}")

                return
    
            
if __name__=="__main__":
    snake_board()


