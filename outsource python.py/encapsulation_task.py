class Mobile_Phone:
    __battary = 90
    def charge(self):
        self.__battary += 10
        print("new battary status: ",{self.__battary})
    def use_phone(self):
        self.__battary -= 10
        print("Battary is discharging new battary status: ",{self.__battary})
    def check_battary(self):
        self.__battary = self.check_battary()
        print("current battary",{self.__battary})
charge = Mobile_Phone()
charge.charge()
charge.use_phone()
charge.check_battary()



