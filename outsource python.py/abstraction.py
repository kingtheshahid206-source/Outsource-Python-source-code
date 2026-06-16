from abc import ABC,abstractmethod #abc=abstact base class
class ATM(ABC):
    @abstractmethod
    def withdraw(self):
        pass
    @abstractmethod
    def check_balance(self):
        pass
class SBI(ATM):
        def withdraw(self):
             server = "SBI core banking server"
             language = "JAVA B"
             database = "OracleDB"
        print("Withdraw Successful")
        def check_balance(self):
             server = "SBI core banking server"
             language = "JAVA B"
             database = "OracleDB"
        print(f"Current balance: {1000000}")     
             
sbi =  SBI()
sbi.withdraw()
sbi.check_balance()
                