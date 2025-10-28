echo "# connectFour" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/RidhimaKoninty/connectFour.git
git push -u origin main


import random, math

class connectFour:
    
    def __init__(self, player1, player2):
        self.player1 = player1
        self.player2 = player2
        self.player1Wins = 0
        self.player2Wins = 0
        self.draws = 0
        self.newBoard()

    def newBoard(self):
        self.turn = random.randint(1,2)
        self.board= [['_']*7 for i in range(6)]
    
    def setBoard(self, newBoard):
        self.board = newBoard

    def printBoard(self):
        for r in self.board:
            print(" ".join(r))
        print("\n0 1 2 3 4 5 6\n")
    
    
    def playTurn(self):
        if self.turn ==1:
            player = self.player1
            symbol = "Y"
        else:
            player = self.player2
            symbol = "R"
        
        validMove = False
        
        while validMove == False:
            col = int(input(player + " choose a column(0-6): "))
            if(col >=0 and col<7):
                row = 5
                
                while row>= 0 and validMove == False:
                    if self.board[row][col] == "_":
                        self.board[row][col] = symbol
                        validMove = True
                    else:
                        row-=1
                if validMove == False:
                    print("Invalid move, try again")
            else:
                print("Invalid move, try again")
                
        #switch turn
        if self.turn == 1:
            self.turn = 2
        else:
            self.turn = 1
    
    def checkForWin(self):
    #row win
        for r in range(6):
            for c in range(4):
                if self.board[r][c] != "_" and len(set(self.board[r][c:c+4])) == 1:
                    return self.board[r][c]

    #col win
        for r in range(3):
            for c in range(7):
                if (self.board[r][c] != "_" and
                    self.board[r][c] == self.board[r+1][c] == self.board[r+2][c] == self.board[r+3][c]):
                    return self.board[r][c]

    #down+right
        for r in range(3):
            for c in range(7 - 3):
                if (self.board[r][c] != "_" and
                    self.board[r][c] == self.board[r+1][c+1] == self.board[r+2][c+2] == self.board[r+3][c+3]):
                    return self.board[r][c]

    #down+left
        for r in range(3):
            for c in range(3, 7):
                if (self.board[r][c] != "_" and
                    self.board[r][c] == self.board[r+1][c-1] == self.board[r+2][c-2] == self.board[r+3][c-3]):
                    return self.board[r][c]
        
        return "_"

    def checkDraw(self):
        for r in self.board:
            for c in r:
                if c == "_":
                    return False
        
        return True
    
    def checkEnd(self):
        winner = self.checkForWin()
        if winner == "Y":
            return "Y"
        elif winner == "R":
            return "R"
        elif self.checkDraw():
            return "T"
        else:
            return ""
    
    def runGame(self):
        self.newBoard()
        gameOver = False
        
        while not gameOver:
            self.printBoard()
            self.playTurn()
            
            result = self.checkEnd()
            
            if result == "Y":
                self.printBoard()
                self.player1Wins += 1
                print(self.player1 + " wins!")
                gameOver = True
            elif result == "R":
                self.printBoard()
                self.player2Wins += 1
                print(self.player2 + " wins!")
                gameOver = True
            elif result == "T":
                self.printBoard()
                self.draws += 1
                print("Draw!")
                gameOver = True
        
        print(self.player1 + " wins: ", self.player1Wins)
        print(self.player2 + " wins: ", self.player2Wins)
        print("Draws: ", self.draws)
        
playerOne = input("player 1 name: ")
playerTwo = input("player 2 name: ")
game = connectFour(playerOne, playerTwo)

play = "yes"
while play == "yes":
    game.runGame()
    play = input("enter 'yes' to play again: ")
print("Game Over")
