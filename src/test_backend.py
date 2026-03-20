from board import Board

game = Board()

while True:
    game.print_board()

    move = input("Move (w/a/s/d): ")

    if move == "a":
        game.move("left")
    elif move == "d":
        game.move("right")
    elif move == "w":
        game.move("up")
    elif move == "s":
        game.move("down")
    else:
        print("Invalid move")
        continue

    if game.is_win():
        print("GANASTE!")
        break

    if game.is_game_over():
        print("GAME OVER")
        break