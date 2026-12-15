class DeliveryAddress:
    def __init__(self, city, street, buildingnumber):
        self.city = city
        self.street = street
        self.BuildingNumber = buildingnumber

    def GetFullAddess(self):
        return f"{self.BuildingNumber},{self.street},{self.city}"


addr1 = DeliveryAddress("Cairo", "El Galaa St", 23)
addr2 = addr1
addr2.city = "Mansoura"

print(addr1.GetFullAddess())
print(addr2.GetFullAddess())


class Shipment:
    def __init__(self, trackingcode, description, weight, deliveryfee, destination):
        self.__trackingcode = trackingcode
        self.__description = description
        self.__weight = weight
        self.__deliveryfee = deliveryfee
        self.destination = destination

    def get_TrackingCode(self):
        return self.__trackingcode

    def get_Description(self):
        return self.__description

    def set_Description(self, value):
        if value and len(value.strip()) > 0:
            self.__description = value.strip()
        else:
            print('Description cannot be empty')

    def get_Weight(self):
        return self.__weight

    def set_Weight(self, value):
        if value > 0:
            self.__weight = value
        else:
            print('Weights cannot be negative nor equal zero')

    def get_DeliveryFee(self):  # can see the balance
        return self.__deliveryfee

    def _set_DeliveryFee(self, value):  # no setter
        if value >= 0:
            self.__deliveryfee = value
        else:
            print('Delivery fee must be greater than zero')

    def get_Destination(self):
        return self.destination

    def set_Destination(self, value):
        self.destination = value

    def get_EstimatedCost(self):
        return self.__deliveryfee + (self.__weight * 5)

    def UpdateDeliveryFee(self, newFee):
        if newFee > 0:
            self.__deliveryfee = newFee
        else:
            print("Delivery fee must be greater than zero")

    def PrintShipment(self):
        print(f'TrackingCode:{self.__trackingcode}')
        print(f'Description:{self.__description}')
        print(f'Weight:{self.__weight}KG')
        print(f'DeliveryFee:{self.__deliveryfee}EGP')
        print(f'Destination:{self.destination.GetFullAddess()}')
        print(f'EstimatedCost:{self.get_EstimatedCost()}EGP')
def main():
   center = DeliveryCenter()
   for i in range(3):
      print(f'Enter Shipment {i+1} Data')
      trackingcode=input('Tracking code:')
      description=input('Description:')
      weight=float(input('Weight:'))
      deliveryfee=float(input('Delivery Fee:'))
      city=input('City:')
      street=input('Street:')
      buildingnumber=int(input('Building Number:'))
      address=DeliveryAddress(city,street,buildingnumber)
      shipment=Shipment(trackingcode,description,weight,deliveryfee,address)
      if center.AddShipment(shipment):
        print('Shipment added successfully.')
   print('---All Shipments')
   for i in range(3):
      print(f'Ship{i+1}:')
      center[i].PrintShipment()
      print()

   trackingcode=input('Enter a tracking code to search:')
   found=False
   for i in range(3):
       if center[i] and center[i].get_TrackingCode == trackingcode:
          print(f'Shipment found: {trackingcode}-{center[i].Description}')
          found=True
          break
       else:
        print("Shipment not found.")
print("--- DeliveryAddress Copy Behavior ---")
addr1=DeliveryAddress('Cairo','Hegaz',81)
print('Before:')
print('addr1:',addr1.GetFullAddess())
addr1=addr2
print('addr2:',addr2.GetFullAddess())
addr2.city='Menoufia'
print('After:')
print(f'addr1:{addr1.GetFullAddess()}')
print(f'addr2:{addr2.GetFullAddess()}')



class StandardShipment(Shipment):
    def __init__(self, trackingcode, descrption, weight, deliveryfee, destination):
        super().__init__(trackingcode, descrption, weight, deliveryfee, destination)

    def PrintShipment(self):
        print('================= Standard Shipment ==================')
        super().PrintShipment()


class ExpressShipment(Shipment):
    def __init__(self, trackingcode, descrption, weight, deliveryfee, destination, extraFee):
        super().__init__(trackingcode, descrption, weight, deliveryfee, destination)

        self.__extraFee= extraFee

    def get_ExtraFee(self):
        return self.__extraFee

    def set_ExtraFee(self, value):
        if extraFee >= 0:
            self.__extraFee = value
        else:
            print("Extra Fee cannot be negative.")

    def get_EstimatedCost(self):
        return self.get_DeliveryFee() + (self.get_Weight() * 5) + self.get_ExtraFee()

    def PrintShipment(self):
        print('===================== Express Shipment ======================')
        print(f"Tracking Code  : {self.get_TrackingCode()}")
        print(f"Description    : {self.get_Description()}")
        print(f"Weight         : {self.get_Weight()} KG")
        print(f"Delivery Fee   : {self.get_DeliveryFee()} EGP")
        print(f"Extra Fee      : {self.get_ExtraFee()} EGP")
        print(f"Destination    : {self.get_Destination().GetFullAddess()}")
        print(f"Estimated Cost : {self.get_EstimatedCost()} EGP")


class InternationalShipment(Shipment):
    def __init__(self, trackingcode, descrption, weight, deliveryfee, destination, destinationCountry, customsFee):
        super().__init__(trackingcode, description, weight, deliveryfee, destination)

        self.__destinationCountry= destinationCountry
        self.__customsFee=customsFee

    def get_DestinationCountry(self):
        return self.__destinationCountry

    def set_DestinationCountry(self, value):
        if value and len(value.strip()) > 0:
            self.__destinationCountry = value.strip()
        else:
            print("Destination Country cannot be empty")

    def get_CustomsFee(self):
        return self.__customsFee

    def set_CustomsFee(self, value):
        if value >= 0:
            self.__customsFee = value
        else:
            print("Customs Fee cannot be negative")

    def get_EstimatedCost(self):
        return self.get_DeliveryFee() + (self.get_Weight() * 5) + self.get_CustomsFee()
    def PrintShipment(self):
        print("========== International Shipment ==========")
        print(f"Tracking Code       : {self.get_TrackingCode()}")
        print(f"Description         : {self.get_Description()}")
        print(f"Weight              : {self.get_Weight()} KG")
        print(f"Delivery Fee        : {self.get_DeliveryFee()} EGP")
        print(f"Destination Country : {self.get_DestinationCountry()}")
        print(f"Customs Fee         : {self.get_CustomsFee()} EGP")
        print(f"Destination Address : {self.get_Destination().GetFullAddess()}")
        print(f"Estimated Cost      : {self.get_EstimatedCost()} EGP")


class DeliveryCenter:
    def __init__(self, centerName):
        self.CenterName = centerName
        self.__Shipments = []
        self.__MaxShipments = 20

    def __getitem__(self, index):
        if 0 <= index < len(self.__Shipments):
            return self.__Shipments[index]
        return None

    def __setitem__(self, index, value):
        if 0 <= index < len(self.__Shipments):
           self.__Shipments[index] = value

    def AddShipment(self, shipment):
        if len(self.__Shipments) < self.__MaxShipments:
            self.__Shipments.append(shipment)
            return True
        else:
            print("Delivery Center is full.")
            return False

    def RemoveShipment(self, trackingcode):

        for i in range(len(self.__Shipments)):
            if self.__Shipments[i].get_TrackingCode() == trackingcode:
                self.__Shipments.pop(i)
                return True

        return False



    def PrintAllShipments(self):
       print("================================")
       print(f"Delivery Center: {self.CenterName}")
       print("================================")

       if len(self.__Shipments) == 0:
          print("No shipments available.")
       return
       for shipment in self.__Shipments:
          shipment.PrintShipment()
print("--------------------------------")


def main():
    print("===== Smart Delivery Management System =====")

    centerName = input("Enter Delivery center name: ")
    center = DeliveryCenter(centerName)
    print('Enter Standard Shipment Data')
    trackingcode = input('Tracking Code: ')
    descrption = input('Description: ')
    weight = float(input('Weight: '))
    deliveryfee = float(input('Delivery Fee: '))

    city = input('City: ')
    street = input('Street: ')
    buildingnumber = int(input('Building: '))

    address = DeliveryAddress(city, street, buildingnumber)
    standard = StandardShipment(trackingcode, descrption, weight, deliveryfee, address)

    if center.AddShipment(standard):
        print(' Standard Shipment added successfully')

    print('Enter Express Shipment Data')

    trackingcode = input('Tracking Code: ')
    descrption = input('Description: ')
    weight = float(input('Weight: '))
    deliveryfee = float(input('Delivery Fee: '))

    city = input('City: ')
    street = input('Street: ')
    buildingnumber = int(input('Building Number: '))

    address = DeliveryAddress(city, street, buildingnumber)
    extraFee = float(input('Extra Fee: '))
    express = ExpressShipment(trackingcode, descrption, weight, deliveryfee, address, extraFee)
    if center.AddShipment(express):
        print(' Express Shipment added successfully')

    print('Enter International Shipment Data')

    trackingcode = input('Tracking Code: ')
    descrption = input('Description: ')
    weight = float(input('Weight: '))
    deliveryfee = float(input('Delivery Fee: '))

    city = input('City: ')
    street = input('Street: ')
    buildingnumber = int(input('Building Number: '))

    address = DeliveryAddress(city, street, buildingnumber)
    destinationCountry = input('Destination Country: ')
    customsFee = float(input('CustomsFee: '))

    international = InternationalShipment(trackingcode, descrption, weight, deliveryfee, destinationCountry, customFee)
    if center.AddShipment(international):
        print(' International Shipment added successfully')

    print('========== All Shipments============')
    center.PrintAllShipments()

    print("===== Search for Shipment =====")
    searchCode = input('Enter Tracking code to search for:')
    found = False
    for i in range(20):
        shipment = center[i]
        if shipment is not None:
            if shipment.get_TrackingCode() == searchCode:
                print(' Shipment found successfully')
                print('Shipment found:')
                shipment.PrintShipment()
                found = True
                break
    if not found:
            print(' No Shipment found for: ' + searchCode)



    print("===== Remove Shipment =====")
    removeCode = input('Enter Tracking code to remove from:')
    if center.RemoveShipment(removeCode):
        print(' Shipment removed successfully')
    else:
        print(' No Shipment removed for: ' + removeCode)

    print("===== Remaining Shipments =====")
    print('Remaining Shipments:')
    center.PrintAllShipments()


if __name__ == "__main__":
    main()









































