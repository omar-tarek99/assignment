# ---------- Part 1: Shipment (reused from Assignment 01) ----------
class delivery_address:
    def __init__(self, city, street, building_no):
        self.city = city
        self.street = street
        self.building_no = building_no

    def getfulladdress(self):
        return f'{self.city}, {self.street}, {self.building_no}'


class shipment:
    def __init__(self, trackingcode, description, weight, deliveryfee, destination, address):
        self.__trackingcode = trackingcode
        self.__description = ""
        self.set_description(description)
        self.__weight = 0
        self.set_weight(weight)
        self.__deliveryfee = 0
        self.updatedeliveryfee(deliveryfee)
        self.__destination = "Unknown"
        self.set_destination(destination)
        self.address = address

    def get_trackingcode(self):
        return self.__trackingcode

    def get_description(self):
        return self.__description

    def set_description(self, value):
        if value.strip() != "":
            self.__description = value

    def get_weight(self):
        return self.__weight

    def set_weight(self, value):
        if value > 0:
            self.__weight = value

    def get_deliveryfee(self):
        return self.__deliveryfee

    def updatedeliveryfee(self, newfee):
        if newfee > 0:
            self.__deliveryfee = newfee

    def get_destination(self):
        return self.__destination

    def set_destination(self, value):
        if value.strip() != "":
            self.__destination = value

    def estimatedcost(self):
        return self.__deliveryfee + (self.__weight * 5)

    def get_type(self):
        return "Shipment"

    def printextra(self):
        pass

    def printshipment(self):
        print(self.get_type())
        print()
        print("Tracking Code :", self.__trackingcode)
        print("Description   :", self.__description)
        print("Weight        :", self.__weight, "KG")
        print("Delivery Fee  :", self.__deliveryfee, "EGP")
        print("Destination   :", self.__destination)
        print("Address       :", self.address.getfulladdress())
        self.printextra()
        print("Estimated Cost:", self.estimatedcost(), "EGP")


# ---------- Part 2: the three shipment types ----------
class StandardShipment(shipment):
    def get_type(self):
        return "Standard Shipment"


class ExpressShipment(shipment):
    def __init__(self, trackingcode, description, weight, deliveryfee,
                 destination, address, extrafee):
        shipment.__init__(self, trackingcode, description, weight,
                          deliveryfee, destination, address)
        self.__extrafee = 0
        self.set_extrafee(extrafee)

    def get_extrafee(self):
        return self.__extrafee

    def set_extrafee(self, value):
        if value >= 0:
            self.__extrafee = value

    def estimatedcost(self):
        return shipment.estimatedcost(self) + self.__extrafee

    def get_type(self):
        return "Express Shipment"

    def printextra(self):
        print("Extra Fee     :", self.__extrafee, "EGP")


class InternationalShipment(shipment):
    def __init__(self, trackingcode, description, weight, deliveryfee,
                 destination, address, country, customsfee):
        shipment.__init__(self, trackingcode, description, weight,
                          deliveryfee, destination, address)
        self.__country = "Unknown"
        self.set_country(country)
        self.__customsfee = 0
        self.set_customsfee(customsfee)

    def get_country(self):
        return self.__country

    def set_country(self, value):
        if value.strip() != "":
            self.__country = value

    def get_customsfee(self):
        return self.__customsfee

    def set_customsfee(self, value):
        if value >= 0:
            self.__customsfee = value

    def estimatedcost(self):
        return shipment.estimatedcost(self) + self.__customsfee

    def get_type(self):
        return "International Shipment"

    def printextra(self):
        print("Destination Country:", self.__country)
        print("Customs Fee   :", self.__customsfee, "EGP")


# ---------- Part 3: DeliveryCenter ----------
class delivery_center:
    def __init__(self, center_name):
        self.center_name = center_name
        self.__list = [None] * 20

    def indexer(self, position, new_shipment=None):
        if position < 0 or position >= 20:
            return None
        if new_shipment is not None:
            self.__list[position] = new_shipment
        return self.__list[position]

    def addshipment(self, new_shipment):
        for i in range(20):
            if self.__list[i] is None:
                self.__list[i] = new_shipment
                return True
        return False

    def removeshipment(self, code):
        for i in range(20):
            s = self.__list[i]
            if s is not None and s.get_trackingcode() == code:
                self.__list[i] = None
                return True
        return False

    def printallshipments(self):
        print("=" * 40)
        print("Delivery Center :", self.center_name)
        print("=" * 40)
        for i in range(20):
            s = self.__list[i]
            if s is not None:
                s.printshipment()
                print("-" * 40)


# ---------- Part 4: Main ----------
def read_common_data():
    code = input("Tracking Code: ")
    description = input("Description: ")
    weight = float(input("Weight: "))
    fee = float(input("Delivery Fee: "))
    destination = input("Destination: ")
    city = input("City: ")
    street = input("Street: ")
    number = int(input("Building Number: "))
    address = delivery_address(city, street, number)
    return code, description, weight, fee, destination, address


def add_to_center(s):
    if center.addshipment(s):
        print("Shipment Added Successfully.")
    else:
        print("Delivery center is full.")


name = input("Enter Delivery Center Name: ")
center = delivery_center(name)

print("\n--- Standard Shipment ---")
code, description, weight, fee, destination, address = read_common_data()
add_to_center(StandardShipment(code, description, weight, fee, destination, address))

print("\n--- Express Shipment ---")
code, description, weight, fee, destination, address = read_common_data()
extra = float(input("Extra Fee: "))
add_to_center(ExpressShipment(code, description, weight, fee, destination, address, extra))

print("\n--- International Shipment ---")
code, description, weight, fee, destination, address = read_common_data()
country = input("Destination Country: ")
customs = float(input("Customs Fee: "))
add_to_center(InternationalShipment(code, description, weight, fee, destination, address,
                                    country, customs))

print()
center.printallshipments()

search = input("Enter tracking code to search: ")
found = False
for i in range(20):
    s = center.indexer(i)
    if s is not None and s.get_trackingcode() == search:
        s.printshipment()
        found = True
        break
if not found:
    print("Shipment not found")

remove = input("Enter tracking code to remove: ")
if center.removeshipment(remove):
    print("Shipment removed.")
else:
    print("Shipment not found")

center.printallshipments()