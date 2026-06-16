class Father:
    def property(self):
        print("Father's property ")
    def business(self):
        print("Father run business")
class Son(Father):
    def study(self):
        print("Son is studing")
class Daughter(Father):
    def dance(self):
        print("Daughter is dancing")
class GrandChild(Son,Daughter):
    def game(self):
        print("GrandChild is playing game")
gc=GrandChild()
gc.property()
gc.business()
gc.study()
gc.dance()
gc.game()    