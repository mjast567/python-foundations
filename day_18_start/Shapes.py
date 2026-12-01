class Shapes:
    def draw(self,amount_corners,length,turtle):
        for _ in range(amount_corners):
            turtle.right(360/amount_corners)
            turtle.forward(length)
