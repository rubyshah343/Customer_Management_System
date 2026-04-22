import pickle
import json

try:
    class Customer:
        cust_list = []

        def __init__(self):
            self.id = 0
            self.name = 0
            self.age = 0
            self.gender = 0
            self.contact = 0
            self.email = 0

        # method for add customer
        def add_customer(self):
            Customer.cust_list.append(self)

        # method for search customer
        def search_customer(self):
            for i in Customer.cust_list:
                if i.id == self.id:
                    self.name = i.name
                    self.age = i.age
                    self.gender = i.gender
                    self.contact = i.contact
                    self.email = i.email
                    return 1

        # method for delete customer
        def delete_customer(self):
            for i in Customer.cust_list:
                if i.id == self.id:
                    Customer.cust_list.remove(i)

        # method to modify customer
        def modify_customer(self):
            for i in Customer.cust_list:
                if i.id == self.id:
                    i.id = self.id
                    i.name = self.name
                    i.age = self.age
                    i.gender = self.gender
                    i.contact = self.contact
                    i.email = self.email
                    return 1

                # method to check duplicate id to add customer

        def check_id(self):
            while (1):
                flag = 0
                self.id = int(input("Enter customer id: "))
                for i in Customer.cust_list:
                    if i.id == self.id:
                        print("Entered id already in the list")
                        flag = 1
                else:
                    if flag == 0:
                        return self.id

        @staticmethod
        def savetopickle():
            f = open("D://pickle/file1.txt", "wb")
            pickle.dump(Customer.cust_list, f)
            print("Data is saved in pickle formate successfully")
            f.close()

        @staticmethod
        def loadfromPickle():
            f = open("D://pickle/file1.txt", "rb")
            Customer.cust_list = pickle.load(f)
            print("Data Retrieved in pickle formate Successfully")
            f.close()

        @staticmethod
        def sortCriteria(ob):
            return ob.id

        @staticmethod
        def sortbyId():
            Customer.cust_list.sort(key=Customer.sortCriteria)

        @staticmethod
        def convtoDict(ob):
            return ob.__dict__

        @staticmethod
        def savetoJson():
            f = open("D://json/file1.txt", "w")
            json.dump(Customer.cust_list, f, default=Customer.convtoDict)

            print("Data is saved in json formate successfully")
            f.close()

        @staticmethod
        def convtoObj(d):
            cus = Customer()
            cus.id = d["id"]
            cus.name = d["name"]
            cus.age = d["age"]
            cus.gender = d["gender"]
            cus.contact = d["contact"]
            cus.email = d["email"]

        @staticmethod
        def loadfromJson():
            f = open("D://json/file1.txt", "r")

            Customer.cust_list = json.load(f, object_hook=Customer.convtoObj)
            print("Data Retrieved in json formate Successfully")
            f.close()

except Exception as e:
    print("Error", e)
