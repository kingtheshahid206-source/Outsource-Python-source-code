class Intagram:
    __password ="shahid029"
    __follower =100
    def change_password(self,old,new):
        if old ==self.__password:
            self.__password = new
        else:
            print("Wrong password")
    def add_follower(self):
        self.__follower == 1
        print(f"New follower: total: {self.__follower}")
    def get_follower(self):
        print(f"followers: {self.__follower}")
acc = Intagram()
acc.change_password("rahul123","newpass12")
acc.add_follower()
acc.get_follower()
                       